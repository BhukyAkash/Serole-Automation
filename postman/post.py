import requests, os, json
from openpyxl import load_workbook

# python post.py

# =========================
# Excel
# =========================
excel_file = "policy.xlsx"

# =========================
# API
# =========================
url = "https://agent-uat.tuneinsurance.com/dx-qms-sap-motor-api/v1/policy-data"

# =========================
# Headers
# =========================
headers = {
    "Content-Type": "application/json",
    "client_id": "ism-integration",
    "client_secret": "YXBpS2V5X0NvbmZpZ19TYWx0QDEyMzRbMTA2LCAtNDYsIDkwLCA5OCwgLTEwMiwgNCwgMjYsIC04NSwgNTQsIDIwLCAtMTI2LCAtNSwgLTE1LCAtNTgsIC01NiwgNDFd",
    "Cookie": "incap_ses_935_3203344=MdcZHRLTOV9hrstzz8n5DL/6UGoAAAAAsQoHb6x7EERQjDkko2A7FQ==; visid_incap_3203344=jdksxqmQT6qbN5Nx7/A84br6UGoAAAAAQUIPAAAAAABHiOqwIGk1FwSA8kMNUj60; visid_incap_3203354=8w8MNmCzQwaALP4yCx0pu+DtH2oAAAAAQUIPAAAAAAAu0g1L1pt7ZrJsFBuIzfmH"
}

# =========================
# Read Excel
# =========================
wb = load_workbook(excel_file)
ws = wb.active

row = 4
policy_number = ws.cell(row=row, column=2).value
cpbp = ws.cell(row=row, column=3).value


# =========================
# Request Body
# =========================
payload = {
    "policyNrTT": str(policy_number),
    "comParticipantId": int(cpbp)
}

# =========================
# Hit API
# =========================
response = requests.post(
    url,
    json=payload,
    headers=headers
)

# =========================
# Read Response JSON
# =========================
response_json = response.json()

if response.ok:
    quote_nr = response_json.get("quoteNrVl")
    renewal_policy_no = response_json.get("renewalPolicyNo")

    # =========================
    # Write Success to Excel
    # =========================
    ws.cell(row=row, column=4).value = quote_nr

    print("\n============ API Testing ============")
    print(f"Policy          : {policy_number}")
    print(f"CPBP            : {cpbp}")
    print(f"Status          : {response.status_code}")
    print(f"quoteNrVl       : {quote_nr}")
    print(f"renewalPolicyNo : {renewal_policy_no}")


else:
    # =========================
    # Get Only Error Message
    # =========================
    error_message = response_json[0].get("message", "Unknown error")

    # =========================
    # Write Error to Excel
    # =========================
    ws.cell(row=row, column=4).value = error_message

    # =========================
    # Print Error
    # =========================
    print("\n============ API Testing ============")
    print(f"Policy          : {policy_number}")
    print(f"CPBP            : {cpbp}")
    print(f"Status          : {response.status_code}")
    print(f"Error           : {error_message}")

# =========================
# Save Excel
# =========================
wb.save(excel_file)

# =========================
# Save Response to JSON
# =========================
response_folder = "response"
os.makedirs(response_folder, exist_ok=True)

response_file = os.path.join(
    response_folder,
    f"response_{policy_number}.json"
)

with open(response_file, "w", encoding="utf-8") as file:
    json.dump(response_json, file, indent=4)

print(f"Response saved to {response_file}")