import datetime as dt
import os, shutil, requests, json
import xlwings as xw

# ---------------------------------------------------------------------------
# 1. CONFIG — fill these in
# ---------------------------------------------------------------------------

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ORIGINAL_EXCEL_PATH = os.path.join(SCRIPT_DIR, "PC_Admin_Motor_Calculator_PC_v19 1 3.xlsx")
WORKING_COPY_PATH = os.path.join(SCRIPT_DIR, "PC_Admin_Motor_Calculator_PC_v19 1 3_working.xlsx")

API_URL = "https://agent-uat.tuneinsurance.com/dx-external-motor-api/v1/quotes/service/quick-quote"

API_HEADERS = {
    "Client_Id": "b2b_test",
    "Content-Type": "application/json",
    "Client_Secret": (
        "YXBpS2V5X0NvbmZpZ19TYWx0QDEyMzRbLTEwNiwgNzgsIC0xMjQsIDYwLCA2NiwgLTY5"
        "LCAtNCwgMjEsIC0zOCwgNjQsIDM3LCAtMzMsIC01NSwgLTgwLCA1MywgODJd"
    ),
    "Cookie": "visid_incap_3203354=j0CD9yCNSKm7kDWBXkgqWJ35gmoAAAAAQUIPAAAAAACuXMwqflfOFIwRlghFZhHU",
}
API_PAYLOAD = {
    "productCode": "",
    "idNo": "741102-01-7451",
    "vehicleNumber": "JEK136",
    "postcode": "48000",
    "idType": "ZMYKAD",
    "gender": "M",
    "dob": "1982-04-23",
    "businessRegNo": "",
    "ssmNo": "",
    "companyName": "",
}

CELL_POLICY_STATUS          = "C12"
CELL_TRANSACTION_SYSTEM     = "C13"
CURRENT_YEAR                = 2026 
CELL_MAKE                   = "C38"
CELL_MODEL                  = "C39"
CELL_CC                     = "C35"
CELL_VEHAGE                 = "C34"
CELL_SI                     = "C37"
CELL_COVER                  = "C26"
CELL_NCD                    = "C18"
CELL_TOTAL_PREMIUM          = "L34"
POLICY_STATUS_DEFAULT       = "New Business"
TRANSACTION_SYSTEM_DEFAULT  = "TAOS/B2C"


# ---------------------------------------------------------------------------
# 2. Call the API
# ---------------------------------------------------------------------------

def call_quote_api() -> dict:
    resp = requests.post(API_URL, headers=API_HEADERS, json=API_PAYLOAD, timeout=30)
    print("Response status code:", resp.status_code)

    response_path = os.path.join(SCRIPT_DIR, "api_response.json")
    try:
        body = resp.json()
        with open(response_path, "w", encoding="utf-8") as f:
            json.dump(body, f, indent=2)
        print("Response body:", json.dumps(body, indent=2))
    except ValueError:
        with open(response_path, "w", encoding="utf-8") as f:
            f.write(resp.text)
        resp.raise_for_status()

    resp.raise_for_status()
    return body


# ---------------------------------------------------------------------------
# 3. Extract the plans we care about
# ---------------------------------------------------------------------------

def get_target_plans(response_json: dict) -> list[dict]:
    return [
        plan for plan in response_json.get("plans", [])
        if plan.get("sumInsuredCd") == "ASI" and plan.get("planType") != "Bundle"
    ]


def build_row_inputs(response_json: dict, plan: dict) -> dict:
    """Combine vehicleDetails + one plan into the values the Excel sheet needs."""
    params = response_json["vehicleDetails"]["parameters"]
    year_make = int(params["yearMake"])
    return {
        "make": params["make"],
        "model": params["model"],
        "cc": int(params["engineCapacity"]),
        "vehicle_age": CURRENT_YEAR - year_make,
        "sum_insured": float(plan["computedSumInsured"]),
        "cover": plan["planType"],  # "Comprehensive" / "TPFT" / "Third Party"
        "ncd": float(plan["ncdPercent"]) / 100.0,
        "quoted_amount": float(plan["quotedAmount"]),
        "plan_code": plan["planCode"],
        "quick_quote_id": response_json.get("quickQuoteId"),
    }


# ---------------------------------------------------------------------------
# 4. Drive Excel via xlwings, recalc, read back Total Premium
# ---------------------------------------------------------------------------

def run_calculator(app: "xw.App", wb: "xw.Book", row: dict) -> float:
    main = wb.sheets["Main"]
    main.range(CELL_POLICY_STATUS).value = POLICY_STATUS_DEFAULT
    main.range(CELL_TRANSACTION_SYSTEM).value = TRANSACTION_SYSTEM_DEFAULT
    main.range(CELL_MAKE).value = row["make"]
    main.range(CELL_MODEL).value = row["model"]
    main.range(CELL_CC).value = row["cc"]
    main.range(CELL_VEHAGE).value = row["vehicle_age"]
    main.range(CELL_SI).value = row["sum_insured"]
    main.range(CELL_COVER).value = row["cover"]
    main.range(CELL_NCD).value = row["ncd"]

    app.calculate()  # force full recalculation

    return main.range(CELL_TOTAL_PREMIUM).value


# ---------------------------------------------------------------------------
# 5. Log the comparison to a "Results" sheet
# ---------------------------------------------------------------------------

def get_or_create_results_sheet(wb: "xw.Book"):
    names = [s.name for s in wb.sheets]
    if "Results" in names:
        return wb.sheets["Results"]

    sheet = wb.sheets.add("Results", after=wb.sheets[-1])
    headers = [
        "Timestamp", "Quick Quote ID", "Plan Code", "Make", "Model", "CC", "Vehicle Age",
        "Sum Insured", "Cover", "NCD", "Excel Total Premium (L34)",
        "API quotedAmount", "Difference", "Match?",
    ]
    sheet.range("A1").value = headers
    return sheet

def append_result_row(sheet, row: dict, excel_premium: float):
    next_row = sheet.range("A" + str(sheet.cells.last_cell.row)).end("up").row + 1
    diff = round(excel_premium - row["quoted_amount"], 2)
    match = "MATCH" if abs(diff) < 0.01 else "MISMATCH"
    sheet.range(f"A{next_row}").value = [
        dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        row["quick_quote_id"], row["plan_code"], row["make"], row["model"], row["cc"],
        row["vehicle_age"], row["sum_insured"], row["cover"], row["ncd"],
        excel_premium, row["quoted_amount"], diff, match,
    ]


# ---------------------------------------------------------------------------
# 6. Main
# ---------------------------------------------------------------------------

def main():
    try:
        response_json = call_quote_api()
    except requests.exceptions.HTTPError:
        print("API call failed — see 'Response body' above for the reason. Stopping.")
        return
    target_plans = get_target_plans(response_json)

    if not target_plans:
        print("No BSI, non-Bundle plans found in the response.")
        return

    shutil.copyfile(ORIGINAL_EXCEL_PATH, WORKING_COPY_PATH)

    app = xw.App(visible=False)
    try:
        wb = app.books.open(WORKING_COPY_PATH)
        results_sheet = get_or_create_results_sheet(wb)

        for plan in target_plans:
            row = build_row_inputs(response_json, plan)
            excel_premium = run_calculator(app, wb, row)
            append_result_row(results_sheet, row, excel_premium)
            print(
                f"QuickQuoteId = {row['quick_quote_id']} "
                f"{row['plan_code']} ({row['cover']}): "
                f"Excel = {excel_premium}  API = {row['quoted_amount']}"
            )

        wb.save()
    finally:
        wb.close()
        app.quit()


if __name__ == "__main__":
    main()