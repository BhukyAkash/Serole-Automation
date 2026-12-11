import os
from datetime import datetime
from .vehicle_info import info, get_vehicle_info
from .travel_info import air_aisa
from playwright.sync_api import expect
from dotenv import load_dotenv

def url(page):
    page.goto("https://tus4appuat.tuneprotect.com:44303/sap/bc/ui2/flp#ZPM_SEM_OBJ-display")

def login(page):
    #  ------ Credentials -------
    load_dotenv()
    user = os.getenv("santhosh")
    password = os.getenv("san_pass")    # apa_uat   san_pass

    page.get_by_role("textbox", name="User").click()
    page.get_by_role("textbox", name="User").fill(user)
    page.get_by_role("textbox", name="Password").click()
    page.get_by_role("textbox", name="Password").fill(password)
    page.get_by_role("button", name="Log On").click()

    page.get_by_label("User").fill(user)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Log On").click()
    # page.wait_for_load_state("networkidle")

    return user

def system_date():
    return datetime.now().strftime("%d.%m.%y")

def policy_dates(frame, page):
    # today = system_date()
    today = info["date"]

    frame.get_by_role("textbox", name="Policy Start Required").click()
    frame.get_by_role("textbox", name="Policy Start Required").fill(today)

    frame.get_by_role("textbox", name="Submission To PP Date Required").click()
    frame.get_by_role("textbox", name="Submission To PP Date Required").fill(today)

    frame.get_by_role("textbox", name="Received Date Required").click()
    frame.get_by_role("textbox", name="Received Date Required").fill(today)

def mc_product(frame, page):
    frame.get_by_role("textbox", name="Sales Prod.Templ.ID Required").click()
    frame.get_by_role("textbox", name="Sales Prod.Templ.ID Required").fill(info["MC"]["pm_id"])

    page.wait_for_timeout(1000)
    page.keyboard.press("Enter")

    frame.get_by_role("textbox", name="Acquisition Type Required").click()
    frame.get_by_role("option", name="New Business").click()

    page.keyboard.press("F8")

def pc_product(frame, page):
    frame.get_by_role("textbox", name="Sales Prod.Templ.ID Required").click()
    frame.get_by_role("textbox", name="Sales Prod.Templ.ID Required").fill(info["PC"]["pm_id"])

    page.wait_for_timeout(1000)
    page.keyboard.press("Enter")

    frame.get_by_role("textbox", name="Acquisition Type Required").click()
    frame.get_by_role("option", name="New Business").click()

    page.keyboard.press("F8")

def cv_product(frame, page):
    frame.get_by_role("textbox", name="Sales Prod.Templ.ID Required").click()
    frame.get_by_role("textbox", name="Sales Prod.Templ.ID Required").fill(info["CV"]["pm_id"])

    page.wait_for_timeout(1000)
    page.keyboard.press("Enter")
    page.wait_for_timeout(1000)

    # frame.get_by_role("textbox", name="Acquisition Type Required").click()
    # frame.get_by_role("option", name="New Business").click()

    page.keyboard.press("F8")
    page.wait_for_timeout(5000)
    frame.get_by_role("textbox", name="Policy Title Required").click()
    
    print("Vehicle Use Code:", info["cv_risk"]["veh_use"])

    if info["cv_risk"]["veh_use"] == "023":
        frame.get_by_text("Commercial Vehicle (C Permit)", exact=True).click()
        print("Commercial Vehicle - C Permit")

    elif info["cv_risk"]["veh_use"] == "021":
        frame.get_by_text("Commercial Vehicle (A Permit)", exact=True).click()
        print("Commercial Vehicle - A Permit")

def bp(frame, page, bp_number):
    # ---------- Business Partner --------
    frame.get_by_role("button", name="Detail").click()
    frame.get_by_role("textbox", name="Business Partner Required").click()
    frame.get_by_role("textbox", name="Business Partner Required").fill(str(bp_number))
    page.keyboard.press("F8")

    # --------- Commission Contract -------
    frame.get_by_role("tab", name="Commission").click()
    page.wait_for_timeout(1000)
    frame.get_by_role("button", name="Add").click()
    frame.get_by_role("textbox", name="Comm. Contract No.").click()
    frame.get_by_role("textbox", name="Comm. Contract No.").fill(info["CC"])
    page.keyboard.press("F8")

    frame.get_by_role("button", name="Complete Business Transaction").click()

# ======= MC ========
def mc_contract(frame, page):
    info = get_vehicle_info("MC")
    # ----------- CONTRACT LEVEL ------------
    page.wait_for_timeout(3000)
    frame.get_by_text("Motorcycle", exact=True).nth(1).dblclick()
    frame.get_by_label("Level 2 Expanded").get_by_text("Motorcycle").click()
    frame.get_by_label("Level 2 Expanded").get_by_text("Motorcycle").dblclick()

    # --------- Contract Data ---------
    frame.get_by_role("textbox", name="Coverage Type Required").click()
    frame.get_by_role("option", name=info["coverage_type"]).click()

    end_date = frame.locator("input[title='End date']").input_value()
    contract_start = frame.locator("input[title='Technical Contract Start']").input_value()
    print(f"Contract Start Date: {contract_start} | End Date: {end_date}")

    # ======== RISK Insured Object ========
    frame.get_by_role("tab", name="Risk").click()
    frame.get_by_role("button", name="Detail").click()
    frame.get_by_role("button", name="Create").click()
    frame.get_by_role("textbox", name="Vehicle reg. no.").click()
    frame.get_by_role("textbox", name="Vehicle reg. no.").fill(info["vehicle_no"])
    frame.get_by_role("textbox", name="Vehicle reg. no.").press("Enter")
    page.wait_for_timeout(3000)

    frame.get_by_role("textbox", name="Vehicle Usage").click()
    frame.get_by_role("textbox", name="Vehicle Usage").fill("011")

    # --------- Year of Manufacturer ----------
    year = frame.locator("input[title*='Construction Year of Vehicle']")
    if year.input_value().strip() == "":
        year.fill("2018")
        print("Year of Manufacturer Provided")

    # --------- Year of Manufacturer ----------
    coverage_type = info["coverage_type"]
    if coverage_type == "Comprehensive":
        manufacturer = frame.locator("input[title*='Construction Year of Vehicle']")
        expect(manufacturer).not_to_have_value("", timeout=30000)
        manufacture_year = int(manufacturer.input_value())
        age = datetime.now().year - manufacture_year
        if age >= 15:
            manufacturer.fill("2020")
        else:
            pass
    else:
        pass

    # ----- Vehicle Details ------
    veh_use = frame.get_by_role("textbox", name="Vehicle Usage")
    if veh_use.input_value().strip() == "":
        veh_use.fill("011")
        print("Vehicle Use number filled")

    chasis = frame.get_by_role("textbox", name="Chassis No")
    if chasis.input_value().strip() == "":
        chasis.fill("GN5-1492469")
        print("Engine number filled")

    veh_cls = frame.get_by_role("textbox", name="Vehicle Class")
    if veh_cls.input_value().strip() == "":
        veh_cls.fill("001")
        print("Vehicle Class number filled")

    make = frame.get_by_role("textbox", name="Make")
    if make.input_value().strip() == "":
        make.fill("011")
        print("Make Provided")

    model = frame.get_by_role("textbox", name="Model")
    if model.input_value().strip() == "":
        model.fill("026")
        print("Model Provided")

    page.wait_for_timeout(2000)
    page.keyboard.press("Control+S")
    try:
        frame.get_by_role("button", name="Yes").click(timeout=3000)
    except:
        pass
    frame.get_by_role("button", name="Complete").click()
    page.wait_for_timeout(2000)
    try:
        frame.get_by_role("button", name="Yes").click(timeout=3000)
    except:
        pass

    # -------- Vehicle Info Review -----------
    # ------- Seating and Engine Capacity ---------
    engine_no = frame.get_by_role("textbox", name="Engine No Required")
    if not engine_no.input_value():
        engine_no.fill("ENGINEMC007")
        print("Engine number filled")

    engine_capacity = frame.get_by_role("textbox", name="Engine capacity Required")
    if not engine_capacity.input_value():
        engine_capacity.fill("150")
        print("Engine Capacity filled")

    seat = frame.locator("input[title*='Seating Capacity']")
    seat.fill("2")
    page.wait_for_timeout(1000)
    sc = seat.input_value()
    engine_capacity = frame.locator("input[title*='ENGINE capacity']").input_value()
    print(f"Engine Capacity: {engine_capacity} | Seating Capacity: {sc}" )
    frame.get_by_role("textbox", name="Unit Type Required").click()
    frame.get_by_role("option", name="CC CC").click()

    # -------- Complete Business Transaction --------
    page.wait_for_timeout(1000)
    page.keyboard.press("F8")
    page.wait_for_timeout(1000)
    frame.get_by_role("button", name="Complete Business Transaction").click()
    return contract_start

def mc_coverage(frame, page):
    info = get_vehicle_info("MC")
    # ------------ Coverage -------------
    covpac = info["coverage_type"]
    print("Coverage: ", covpac)
    page.wait_for_timeout(3000)
    frame.get_by_text(covpac).dblclick()
    frame.get_by_text(covpac, exact=True).click()
    page.wait_for_timeout(2000)
    frame.get_by_text(covpac, exact=True).dblclick()

    # -------- Limit / Deductible --------
    if covpac != "Third Party Liability":
        frame.get_by_role("tab", name="Limit/Deductible").click()

        field = frame.locator("span[id$='#1,2#if']")
        sum_insured = field.inner_text().strip()

        if float(sum_insured.replace(",", "")) == 0:
            page.wait_for_timeout(1000)
            field.dblclick()
            frame.locator("input[data-hint*='ABCALIMIT-LIMIT_AM']").fill(info["si"])
            page.wait_for_timeout(1000)
            page.keyboard.press("F8")
    else:
        pass

    # -------- Complete Business Transaction --------
    page.wait_for_timeout(1000)
    frame.get_by_role("button", name="Complete Business Transaction").click()

# ======= PC ========
def pc_contract(frame, page):
    info = get_vehicle_info("PC")
    # ----------- CONTRACT LEVEL ------------
    product = "Private Motor Car Contract"
    page.wait_for_timeout(3000)
    frame.get_by_text(product, exact=True).dblclick()
    frame.get_by_label("Level 2 Expanded").get_by_text(product).click()
    frame.get_by_label("Level 2 Expanded").get_by_text(product).dblclick()

    # --------- Contract Data - Coverage ---------
    frame.get_by_role("textbox", name="Coverage Type Required").click()
    frame.get_by_role("option", name=info["coverage_type"]).click()

    end_date = frame.locator("input[title='End date']").input_value()
    contract_start = frame.locator("input[title='Technical Contract Start']").input_value()
    print(f"Contract Start Date: {contract_start} | End Date: {end_date}")

    # ======== RISK Insured Object =========
    frame.get_by_role("tab", name="Risk").click()

    frame.get_by_role("button", name="Detail").click()
    frame.get_by_role("button", name="Create").click()
    frame.get_by_role("textbox", name="Vehicle reg. no.").click()
    frame.get_by_role("textbox", name="Vehicle reg. no.").fill(info["vehicle_no"])
    frame.get_by_role("textbox", name="Vehicle reg. no.").press("Enter")
    page.wait_for_timeout(5000)

    # --------- Year of Manufacturer ----------
    year = frame.locator("input[title*='Construction Year of Vehicle']")
    if year.input_value().strip() == "":
        year.fill("2021")
        print("Year of Manufacturer Provided")

    coverage_type = info["coverage_type"]
    if coverage_type == "Comprehensive":
        manufacturer = frame.locator("input[title*='Construction Year of Vehicle']")
        expect(manufacturer).not_to_have_value("", timeout=30000)
        manufacture_year = int(manufacturer.input_value())
        age = datetime.now().year - manufacture_year
        if age >= 20:
            manufacturer.fill("2020")
        else:
            pass
    else:
        pass

    # ----- Vehicle Details ------
    veh_use = frame.get_by_role("textbox", name="Vehicle Usage")
    if veh_use.input_value().strip() == "":
        veh_use.fill("001")
        print("Vehicle Use number filled")

    chasis = frame.get_by_role("textbox", name="Chassis No")
    if chasis.input_value().strip() == "":
        chasis.fill("PM2L251S002145751")
        print("Chasis number filled")

    veh_cls = frame.get_by_role("textbox", name="Vehicle Class")
    if veh_cls.input_value().strip() == "":
        veh_cls.fill("002")
        print("Vehicle Class number filled")

    make = frame.get_by_role("textbox", name="Make")
    if make.input_value().strip() == "":
        make.fill("011")
        print("Make Provided")

    model = frame.get_by_role("textbox", name="Model")
    if model.input_value().strip() == "":
        model.fill("028")
        print("Model Provided")

    page.wait_for_timeout(2000)
    page.keyboard.press("Control+S")
    try:
        frame.get_by_role("button", name="Yes").click(timeout=3000)
    except:
        pass
    frame.get_by_role("button", name="Complete").click()
    page.wait_for_timeout(2000)
    try:
        frame.get_by_role("button", name="Yes").click(timeout=3000)
    except:
        pass

    # -------- Vehicle Info Review -----------
    frame.get_by_role("textbox", name="Safety Features Required").click()
    frame.get_by_role("option", name="ABS (No Airbags)").click()
    page.wait_for_timeout(1000)
    frame.get_by_role("textbox", name="Anti-Theft Required").click()
    frame.get_by_role("option", name="002 Alarm w Immobilizer").click()
    page.wait_for_timeout(1000)
    frame.get_by_role("textbox", name="Garaged Required").click()
    frame.get_by_role("option", name="003 Locked Compound").click()

    # ------- Seating and Engine Capacity ---------
    engine_no = frame.get_by_role("textbox", name="Engine No Required")
    if not engine_no.input_value():
        engine_no.fill("ANANTHA12345")
        print("Engine number filled")

    engine_capacity = frame.get_by_role("textbox", name="Engine capacity Required")
    if not engine_capacity.input_value():
        engine_capacity.fill("1497")
        print("Engine Capacity filled")

    seat = frame.locator("input[title*='Seating Capacity']")
    if not seat.input_value():
        seat.fill("5")
        print("Seat number filled")

    page.wait_for_timeout(1000)
    sc = seat.input_value()
    engine_capacity = frame.locator("input[title*='ENGINE capacity']").input_value()
    print(f"Engine Capacity: {engine_capacity} | Seating Capacity: {sc}" )
    frame.get_by_role("textbox", name="Unit Type Required").click()
    frame.get_by_role("option", name="CC").click()
    page.wait_for_timeout(1000)
    page.keyboard.press("F8")
    page.wait_for_timeout(1000)
    frame.get_by_role("button", name="Complete Business Transaction").click()
    return contract_start

def pc_coverage(frame, page):
    info = get_vehicle_info("PC")
    # ------------ Coverage -------------
    covpac = info["coverage_type"]
    print("Coverage: ", covpac)
    page.wait_for_timeout(3000)
    frame.get_by_text(covpac).dblclick()
    frame.get_by_text(covpac, exact=True).click()
    page.wait_for_timeout(2000)
    frame.get_by_text(covpac, exact=True).dblclick()

    # -------- Limit / Deductible --------
    if covpac != "Third Party Liability":
        frame.get_by_role("tab", name="Limit/Deductible").click()

        field = frame.locator("span[id$='#1,2#if']")
        sum_insured = field.inner_text().strip()

        if float(sum_insured.replace(",", "")) == 0:
            page.wait_for_timeout(1000)
            field.dblclick()
            frame.locator("input[data-hint*='ABCALIMIT-LIMIT_AM']").fill(info["si"])
            page.wait_for_timeout(1000)
            page.keyboard.press("F8")
    else:
        pass

    # ---------- Clause - Named Driver ----------
    if covpac == "Comprehensive":
        frame.get_by_role("tab", name="Clause").click()
        page.wait_for_timeout(1000)
        frame.locator("div[lsdata*='btnCMD_F_CLAUSE_ADD']").click()
        frame.get_by_role("textbox", name="Clause").click()
        page.wait_for_timeout(1000)
        frame.get_by_role("option", name="Named Driver").click()
        frame.get_by_role("button", name="Create").click()
        page.wait_for_timeout(1000)
        cell = frame.locator("span[id$='#1,2#if']")
        cell.click()
        page.keyboard.type("NAMED DRIVER")
        page.keyboard.press("Enter")
    else:
        pass

    # -------- Complete Business Transaction --------
    page.wait_for_timeout(1000)
    frame.get_by_role("button", name="Complete Business Transaction").click()

# ======= CV ========
def cv_contract(frame, page):
    info = get_vehicle_info("CV")
    risk = get_vehicle_info("cv_risk")
    # ----------- CONTRACT LEVEL ------------
    product = "Commercial Vehicle"
    page.wait_for_timeout(3000)
    frame.locator("[id=\"tree#C210-mrss-cont-none-Row-2\"]").get_by_text(product).click()
    frame.locator("[id=\"tree#C210-mrss-cont-none-Row-2\"]").get_by_text(product).dblclick()
    frame.get_by_label("Level 2 Expanded").get_by_text(product).dblclick()

    # --------- Contract Data ---------
    frame.get_by_role("textbox", name="Coverage Type Required").click()
    frame.get_by_role("option", name=info["coverage_type"]).click()

    if info["mpa"] == True:
        frame.get_by_role("textbox", name="Package for Ext. Cover").click()
        frame.get_by_role("option", name="Motorist PA").click()
        print("Motorist PA selected")

    end_date = frame.locator("input[title='End date']").input_value()
    contract_start = frame.locator("input[title='Technical Contract Start']").input_value()
    print(f"Contract Start Date: {contract_start} | End Date: {end_date}")

    # ======== RISK Insured Object ========
    frame.get_by_role("tab", name="Risk").click()
    frame.get_by_role("button", name="Detail").click()
    frame.get_by_role("button", name="Create").click()
    frame.get_by_role("textbox", name="Vehicle reg. no.").click()
    frame.get_by_role("textbox", name="Vehicle reg. no.").fill(info["vehicle_no"])
    frame.get_by_role("textbox", name="Vehicle reg. no.").press("Enter")
    page.wait_for_timeout(3000)

    frame.get_by_role("textbox", name="Vehicle Usage").click()
    frame.get_by_role("textbox", name="Vehicle Usage").fill(risk["veh_use"])

    # --------- Year of Manufacturer ----------
    year = frame.locator("input[title*='Construction Year of Vehicle']")
    if year.input_value().strip() == "":
        year.fill(risk["year"])
        print("Year of Manufacturer Provided")

    # --------- Year of Manufacturer ----------
    coverage_type = info["coverage_type"]
    if coverage_type == "Comprehensive":
        manufacturer = frame.locator("input[title*='Construction Year of Vehicle']")
        expect(manufacturer).not_to_have_value("", timeout=30000)
        manufacture_year = int(manufacturer.input_value())
        age = datetime.now().year - manufacture_year
        if age >= 15:
            manufacturer.fill("2020")
        else:
            pass
    else:
        pass

    # ----- Vehicle Details ------
    veh_use = frame.get_by_role("textbox", name="Vehicle Usage")
    if veh_use.input_value().strip() == "":
        veh_use.fill(risk["veh_use"])
        print("Vehicle Use number filled")

    chasis = frame.get_by_role("textbox", name="Chassis No")
    if chasis.input_value().strip() == "":
        chasis.fill(risk["chasis"])
        print("Engine number filled")

    veh_cls = frame.get_by_role("textbox", name="Vehicle Class")
    if veh_cls.input_value().strip() == "":
        veh_cls.fill(risk["veh_class"])
        print("Vehicle Class number filled")

    make = frame.get_by_role("textbox", name="Make")
    if make.input_value().strip() == "":
        make.fill(risk["make"])
        print("Make Provided")

    model = frame.get_by_role("textbox", name="Model")
    if model.input_value().strip() == "":
        model.fill(risk["model"])
        print("Model Provided")

    page.keyboard.press("Enter")
    page.wait_for_timeout(2000)
    page.keyboard.press("Control+S")

    try:
        frame.get_by_role("button", name="Yes").click(timeout=3000)
    except:
        pass
    frame.get_by_role("button", name="Complete").click()
    page.wait_for_timeout(2000)
    try:
        frame.get_by_role("button", name="Yes").click(timeout=3000)
    except:
        pass

    # -------- Vehicle Info Review -----------
    engine_no = frame.get_by_role("textbox", name="Engine No Required")
    if not engine_no.input_value():
        engine_no.fill(risk["engine"])
        print("Engine number filled")

    seat = frame.locator("input[title*='Seating Capacity']")
    seat.fill("3")
    page.wait_for_timeout(1000)
    sc = seat.input_value()
    print(f"Seating Capacity: {sc}" )
    frame.get_by_role("textbox", name="Unit Type").click()
    frame.get_by_role("option", name="CC CC").click()

    frame.get_by_role("textbox", name="Load Carrying(Kilogram)").fill(risk["load_capacity"])
    frame.get_by_role("textbox", name="Carriage Goods").click()
    frame.get_by_text(risk["carriage_goods"], exact=True).click()

    # -------- Complete Business Transaction --------
    page.wait_for_timeout(1000)
    page.keyboard.press("F8")
    page.wait_for_timeout(1000)
    frame.get_by_role("button", name="Complete Business Transaction").click()
    page.wait_for_timeout(3000)

    if info["mpa"] == True:
        frame.get_by_text("Motorist Personal Accident", exact=True).dblclick()

    return contract_start

def cv_coverage(frame, page):
    info = get_vehicle_info("CV")
    # ------------ Coverage -------------
    covpac = info["coverage_type"]
    print("Coverage: ", covpac)
    page.wait_for_timeout(3000)
    frame.get_by_text(covpac).dblclick()
    frame.get_by_text(covpac, exact=True).click()
    page.wait_for_timeout(2000)
    frame.get_by_text(covpac, exact=True).dblclick()

    # -------- Limit / Deductible --------
    if covpac != "Third Party Liability":
        frame.get_by_role("tab", name="Limit/Deductible").click()

        field = frame.locator("span[id$='#1,2#if']")
        sum_insured = field.inner_text().strip()

        if float(sum_insured.replace(",", "")) == 0:
            page.wait_for_timeout(1000)
            field.dblclick()
            frame.locator("input[data-hint*='ABCALIMIT-LIMIT_AM']").fill(info["si"])
            page.wait_for_timeout(1000)
            page.keyboard.press("F8")
    else:
        pass

    page.wait_for_timeout(5000)
    page.keyboard.press("F8")

# ======= Release ======
def release(frame, page, product, contract_start, user):
    # -------- Policy Number --------
    page.wait_for_timeout(1000)
    app = frame.get_by_role("textbox", name="Application Number").input_value()
    print("Application Number -", app)
    policy_number = frame.locator("input[title*='Policy Number']").input_value()
    print(f"Policy Number - {policy_number}")

    # -------- Save / Check / Calculate / Release --------
    page.wait_for_timeout(1000)
    frame.get_by_role("button", name="Save  Emphasized").click()

    page.wait_for_timeout(1000)
    frame.get_by_role("button", name="Check").click()

    page.wait_for_timeout(3000)
    frame.get_by_role("button", name="Calculate Application").click()

    page.wait_for_timeout(3000)
    frame.get_by_role("button", name="Release Application").click()

    page.wait_for_timeout(1000)
    frame.get_by_role("button", name="Continue Release").click()

    page.wait_for_timeout(3000)
    frame.get_by_role("button", name="Continue Release").click()

    page.wait_for_timeout(13000)
    # -------- Check BadJPJ Request --------
    bad_jpj = frame.get_by_text("BadJPJ Request")

    if bad_jpj.is_visible():
        print("BadJPJ Request found - Policy NOT saved")
    else:
        # -------- Store Policy Number --------
        today = datetime.now().strftime("%d.%m.%y")

        with open(r"SAP\policy_numbers.txt", "a") as file:
            file.write(f"{product} - {policy_number} - {contract_start} - {today} - {user}\n")

        print("Policy stored in text file")
        page.wait_for_timeout(5000)
        frame.get_by_role("button", name="Message Log").click()
        page.wait_for_timeout(5000)
        path = os.path.join("SAP", "ISM", f"message_log_{policy_number}.png")
        page.screenshot(path=path, full_page=True)

def service(frame, page):
    page.wait_for_timeout(5000)
    frame.get_by_role("button", name="Message Log").click()
    page.wait_for_timeout(5000)

    # List of expected messages
    messages = [
        "ISMNCD-OK for successful",
        "JPJ-Successfully fetched data",
        "MESTARI- Policy imported."
    ]

    print("\n----- Service Validation -----")

    for msg in messages:
        if frame.get_by_text(msg, exact=False).is_visible(timeout=5000):
            print(f"✅ {msg} - Found")
        else:
            print(f"❌ {msg} - Not Found")
            raise AssertionError(f"Service message not found: {msg}")

    print("All service messages are displayed.")

# ==== Travel - Campaign ==========
def travel(frame, page):
    frame.get_by_role("textbox", name="Sales Prod.Templ.ID Required").click()
    frame.get_by_role("textbox", name="Sales Prod.Templ.ID Required").fill(air_aisa["travel"]["pm_id"])
    page.keyboard.press("Enter")

    page.wait_for_timeout(1000)

    frame.get_by_role("textbox", name="Master Policy Number").fill(air_aisa["travel"]["master"])
    page.keyboard.press("Enter")
    page.wait_for_timeout(3000)
    
    page.keyboard.press("F8")

def travel_title(frame, page):
    frame.get_by_role("textbox", name="Policy Title Required").click()
    policy_title = air_aisa["travel"]["policy_title"]
    frame.get_by_text(policy_title, exact=True).click()

    # policy_title = frame.get_by_role("textbox", name="Policy Title Required")
    # policy_title.click()
    # page.wait_for_timeout(1000)
    # values = frame.locator('[role="option"]:visible').all_text_contents()
    # print("Policy Title Dropdown Values:")
    # for value in values:
    #     print(value.strip())

    frame.get_by_role("textbox", name="External Reference").fill(air_aisa["travel"]["ex_ref"])

def travel_bp(frame, page):
        # ---------- Business Partner --------
        frame.get_by_role("button", name="Detail").click()
        frame.get_by_role("textbox", name="Business Partner Required").click()
        frame.get_by_role("textbox", name="Business Partner Required").fill(air_aisa["BP"])
        page.keyboard.press("F8")

        # --------- Commission Contract -------
        frame.get_by_role("tab", name="Commission").click()
        page.wait_for_timeout(1000)
        frame.get_by_role("button", name="Add").click()
        frame.get_by_role("textbox", name="Comm. Contract No.").click()
        frame.get_by_role("textbox", name="Comm. Contract No.").fill(air_aisa["CC"])
        page.keyboard.press("F8")

        frame.get_by_role("button", name="Complete Business Transaction").click()

def scroll_and_click_nav_cell(frame, page, cell_name, dblclick=True, max_scrolls=10, scroll_amount=-300, label=None):
    tree_area = frame.get_by_text("FS-PM Navigation Tree")
    box = tree_area.bounding_box()
    if box:
        page.mouse.move(box["x"] + 50, box["y"] + 100)

    for _ in range(max_scrolls):
        cell = frame.get_by_label(label).get_by_text(cell_name, exact=False) if label else frame.get_by_text(cell_name, exact=True)
        if cell.count() > 0 and cell.first.is_visible():
            cell.first.click()
            if dblclick:
                cell.first.dblclick()
            return
        page.mouse.wheel(0, scroll_amount)
        page.wait_for_timeout(300)

    raise Exception(f"Could not find '{cell_name}' in nav tree after scrolling")

def scroll_and_click_tree_cell(page, frame, cell_name, dblclick=True, max_scrolls=10, scroll_amount=300, role="cell", exact=False, label=None, to_top=False):
    tree_area = frame.get_by_text("FS-PM Navigation Tree")
    box = tree_area.bounding_box()

    if box:
        page.mouse.move(box["x"] + 50, box["y"] + 100)

    if to_top:
        for _ in range(5):
            page.mouse.wheel(0, -10000)
            page.wait_for_timeout(300)

    scope = frame.get_by_label(label) if label else frame

    for i in range(max_scrolls):
        cell = scope.get_by_role(role, name=cell_name, exact=exact)

        if cell.count() > 0:
            try:
                if cell.first.is_visible():
                    if dblclick:
                        cell.first.dblclick()
                    else:
                        cell.first.click()
                    return
            except:
                pass

        # Alternate scrolling down and up inside the navigation tree
        if i % 2 == 0:
            page.mouse.wheel(0, scroll_amount)
        else:
            page.mouse.wheel(0, -scroll_amount)

        page.wait_for_timeout(300)

    raise Exception(f"Could not find '{cell_name}'")

def travel_contract(frame, page):
    page.wait_for_timeout(3000)
    product = air_aisa["travel"]["contract"]

    frame.get_by_text(product, exact=True).dblclick()
    scroll_and_click_nav_cell(frame, page, product, label="Level 2 Expanded")

    # --------- Contract Duration---------
    end_date = frame.locator("input[title='End date']").input_value()
    contract_start = frame.locator("input[title='Technical Contract Start']").input_value()
    print(f"Contract Start Date : {contract_start} | End Date: {end_date}")
    page.wait_for_timeout(3000)

    # ----- Route Type -----
    frame.get_by_role("textbox", name="Travel Destination").click()
    frame.get_by_text("DInternational", exact=True).click()
    # ---- Trip Type ----
    frame.get_by_role("textbox", name="Trip").click()
    frame.get_by_text("One Way", exact=True).click()
    # ---- Fee Code ----
    frame.get_by_role("textbox", name="Fee Code").click()

    # ---- Premium Tab -----
    frame.get_by_role("tab", name="Premium").click()
    frame.get_by_role("textbox", name="Premium Type").click()
    frame.get_by_text("OneTime Premium", exact=True).click()
    frame.get_by_role("button", name="Create").click()
    frame.get_by_role("button", name="Complete Business Transaction").click()


    # ===== Risk - IO Level ========
    '''page.wait_for_timeout(3000)
    frame.get_by_role("tab", name="Risk").click()
    frame.get_by_role("button", name="Detail").click()
    frame.get_by_role("textbox", name="Business Partner").fill("1000025326")
    frame.get_by_role("button", name="Copy  Emphasized").click()
    frame.get_by_role("tab", name="Premium").click()
    page.wait_for_timeout(3000)
    frame.get_by_role("textbox", name="Premium Type").click()
    frame.get_by_text("OneTime Premium", exact=True).click()
    frame.get_by_role("button", name="Create").click()
    page.wait_for_timeout(3000)
    page.keyboard.press("F8")'''

    return product, contract_start

def travel_coverage(frame, page):
    coverages = air_aisa["travel"]["coverage"]
    print("Coverages:", coverages)
    for coverage in coverages:
        page.wait_for_timeout(3000)
        frame.get_by_text(coverage, exact=True).dblclick()
        page.wait_for_timeout(2000)
        scroll_and_click_nav_cell(frame, page, coverage)

        # # ========= Limit/Deductible =========
        manual_premium = air_aisa["travel"]["manual_prem"].get(coverage)

        if manual_premium:
            frame.get_by_role("tab", name="Premium").click()
            frame.get_by_role("checkbox", name="Manual Rating").click()
            frame.get_by_role("textbox", name="Prem. Bef. Tax Man.").click()
            frame.get_by_role("textbox", name="Prem. Bef. Tax Man.").fill(manual_premium)

        else:
            frame.get_by_role("tab", name="Limit/Deductible").click()
            frame.locator('span[id$="#1,2#if"]').dblclick()
            frame.get_by_role("textbox", name="Limit Amount(SI)").click()
            frame.get_by_role("textbox", name="Limit Amount(SI)").fill(air_aisa["travel"]["si"])
            frame.get_by_role("button", name="Copy  Emphasized").click()

        frame.get_by_role("button", name="Complete Business Transaction").click()
        frame.get_by_role("button", name="Save  Emphasized").click()