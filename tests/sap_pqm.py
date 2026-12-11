import os, random
from dotenv import load_dotenv
from playwright.sync_api import expect, TimeoutError as PlaywrightTimeout
from campaign_info import campaign, individual, ROUTES_BY_TITLE

# dev_url = "https://tupqmdbdev.tuneprotect.com:10002/sap/bc/ui2/flp#Shell-home&/Submissions(16440003L)/GeneralInfo"
uat_url = "https://tus4appuat.tuneprotect.com:44303/sap/bc/ui2/flp#Shell-home"

# =========== Campaign - PQM New Business ============
class SAP:

    def _get_creds(self):
        load_dotenv()
        return os.getenv("santhosh"), os.getenv("san_pass")

    def first_login(self, page):
        user, password = self._get_creds()

        page.goto(uat_url)
        page.get_by_role("textbox", name="User").fill(user)
        page.get_by_role("textbox", name="Password").fill(password)
        page.get_by_role("button", name="Log On").click()

    def second_login(self, page):
        user, password = self._get_creds()

        page.get_by_label("User").fill(user)
        page.get_by_label("Password").fill(password)
        page.get_by_role("button", name="Log On").click()
        page.wait_for_load_state("networkidle")

    def navigate_to_quote(self, page):
        page.wait_for_timeout(5000)
        page.get_by_label("More groups").click()
        page.get_by_role("option", name="Quotation Management").click()
        # page.get_by_label("Group Navigation").get_by_text("Quotation Management").click()
        with page.expect_popup() as page1_info:
            page.get_by_role("link", name="Create Insurance Quote Extn").click()
        page1 = page1_info.value
        page.wait_for_timeout(30000)
        return page1

    def bp_screen(self, page1):

        # ------ CPBP ------
        page1.get_by_role("form", name="Commission Participant").get_by_label("Show Value Help").click()
        cpbp = page1.get_by_role("searchbox", name="Search")
        cpbp.fill(campaign["CPBP"])
        cpbp.press("Enter")
        com = page1.get_by_role("option").first
        com.click()

        # ------- Product Selection --------
        page1.get_by_role("form", name="Sales Product Information").get_by_label("Show Value Help").click()
        page1.get_by_text("AirAsia Travel", exact=True).click()

        # ------ BP selection ---------
        page1.get_by_label("Select Options").click()
        page1.get_by_role("option", name="Organization").click()
        page1.get_by_role("form", name="Policyholder Information").get_by_label("Show Value Help").click()

        bp = page1.get_by_role("searchbox", name="Search")
        bp.fill(campaign["BP"])
        bp.press("Enter")
        first_bp = page1.get_by_role("option").first
        first_bp.click()

        submission_no = page1.locator("#__xmlview2--inputTextForQuoteId").inner_text()
        print("Submission Number    :", submission_no)

        page1.get_by_role("button", name="Save").click()
        page1.get_by_role("button", name="Next").click()
        page1.get_by_role("button", name="Continue").click()

        return submission_no

    # --- Campaign Contract ----
    def airasia(self, page1, submission_no):
        # ---- Policy Title -----
        page1.wait_for_timeout(15000)
        page1.locator("[id=\"__jsview0--UI_PROD_QUOTE_EXT.POL_ZZPOLTITLE_CD-arrow\"]").click()
        page1.get_by_role("option", name=campaign["title"]).click()

        policy_title = page1.locator("[id$='POL_ZZPOLTITLE_CD-labelText']").inner_text()
        print("Policy Title:", policy_title)

        # ---- Save Quote in Txt file ----
        self.log_submission(submission_no)

        # ---- Policy Type -----
        policy_type = campaign["type"]
        campaign_cb = page1.locator("[id$='POL_ZZCAMPAIGN_FG']")
        campaign_cb.wait_for(state="visible", timeout=30000)

        if policy_type == "Campaign":
            if campaign_cb.get_attribute("aria-checked") == "false":
                campaign_cb.click()
            expect(campaign_cb).to_have_attribute("aria-checked", "true")
            print("Policy Type : Campaign")
        else:
            expect(campaign_cb).to_have_attribute("aria-checked", "false")
            print("Policy Type : Contractual Liability")

        # ---- Default Contract ----
        contract_type = page1.locator("[id*='ZZCONTRTYP_CD'][id$='-labelText']").first.inner_text()
        print("Defaulted Contract Type:", contract_type)

        # ===== Contract  Details =========
        page1.get_by_role("table", name="Contract Details").get_by_label("edit").click()

        # ---- Contract Type -------
        # page1.locator("[id=\"__jsview1--UI_ENGG_MULTI_CON_QUOTE_CHILD.ZZCONTRTYP_CD-arrow\"]").click()
        # page1.get_by_role("option", name=campaign["contract"]).click()

        # ---- Selected Contract Type -----
        sel_contract_type = page1.locator("[id*='grid_UI_ENGG_MULTI_CON_QUOTE_CHILD'][id$='-labelText']").first.inner_text()
        print("Selected Contract Type :", sel_contract_type)

        if policy_type == "Campaign":
            # ---- Travel End Date -------
            travel_end = page1.get_by_role("textbox", name="Travel End Date").input_value().strip()

            # ---- Campaign Start & End Date -------
            page1.get_by_role("textbox", name="Campaign Start Date").fill("20.10.2026")

            campaign_end = page1.get_by_role("textbox", name="Campaign End Date")
            campaign_end.fill(travel_end)

            # ----- Campaign Description -----
            page1.get_by_role("textbox", name="Campaign Description").fill("Test")

        # ---- COI Flag -------
        coi_issued = campaign["coi"]
        coi_cb = page1.get_by_role("checkbox", name="COI Issued")
        if coi_issued:
            coi_cb.check()
        else:
            coi_cb.uncheck()

        # # ----- Declaration Period -------
        # if policy_type == "Campaign":
        #     page1.locator("[id=\"__jsview1--UI_ENGG_MULTI_CON_QUOTE_CHILD.DSP_ZZDECPERIOD_CD-arrow\"]").click()
        #     page1.get_by_role("option", name=campaign["declaration"]).click()
        #     declaration_period = page1.locator("[id$='DSP_ZZDECPERIOD_CD-labelText']").inner_text()
        #     print("Declaration Period     :", declaration_period)
        
        # # self.declaration_period(page1, policy_type, sel_contract_type, campaign["declaration"])

        # # ----- Sum Insured -------
        # page1.get_by_role("textbox", name="Sum Insured").click()
        # page1.get_by_role("textbox", name="Sum Insured").fill(campaign["si"])

        # # ---- Premium Method -----
        # if contract_type == "Travel":
        #     dropdown_locator = "span[id$='ICW_ZZPREMMETHOD_CD-arrow']"
        #     label_locator = "[id$='ICW_ZZPREMMETHOD_CD-labelText']"

        # elif contract_type == "Flight Delay/Change":
        #     dropdown_locator = "span[id$='DSP_ZZPREMMETHOD_CD-arrow']"
        #     label_locator = "[id$='DSP_ZZPREMMETHOD_CD-labelText']"

        # page1.locator(dropdown_locator).click()
        # page1.get_by_role("option", name=campaign["prem_method"]).click()

        # premium_method = page1.locator(label_locator).inner_text()
        # print("Premium Method :", premium_method)

        # # ----- Premium Method Selection ----
        # if campaign["prem_method"] == "Rate per Traveller/Trip":
        #     travelers = page1.get_by_role("textbox", name="No. of Travelers/Trips")
        #     travelers.fill(campaign["no of traveler"])
        #     print("No of Travelers:", campaign["no of traveler"])

        # elif campaign["prem_method"] == "% of Fare":
        #     flight_fare = page1.get_by_role("textbox", name="Flight Fare")
        #     flight_fare.fill(campaign["Flight fare"])
        #     print("Flight Fare    :", campaign["Flight fare"])

        # elif campaign["prem_method"] == "Limit of Liability":
        #     print("Sum Insured    :", campaign["si"])

        # # ---- Fare Rate ------
        # rate = page1.get_by_role("textbox", name="% of Fare/Rate")
        # rate.click()
        # rate.press("ControlOrMeta+a")
        # rate.fill(campaign["Rate"])

        # # ---- Premium Rate ----
        # if contract_type == "Travel":
        #     premium_rate_locator = "[id$='ICW_COV_PREMRATE_VL-inner']"

        # elif contract_type == "Flight Delay/Change":
        #     premium_rate_locator = "[id$='DSP_COV_PREMRATE_VL-inner']"

        # premium_rate = page1.locator(premium_rate_locator).input_value()
        # print("Premium Rate   :", premium_rate)

        self.coverages(page1, sel_contract_type)

        page1.get_by_role("button", name="Save").click()
        page1.wait_for_timeout(7000)
        page1.get_by_role("button", name="Cancel").click()

        # ----- Policy Holder Details ---------
        # page1.get_by_role("table", name="Policy Holder Details").get_by_label("edit").click()
        # page1.get_by_role("textbox", name="Phone Number").click()
        # page1.get_by_role("textbox", name="e-Mail").click()
        # page1.get_by_role("button", name="Save").click()
        # page1.get_by_role("button", name="Cancel").click()

        page1.get_by_role("button", name="Save").click()
        page1.wait_for_timeout(3000)
        page1.get_by_role("button", name="Simulate Underwriting").click()
        page1.wait_for_timeout(4000)

        page1.pause()
        
        # Step 2: Identify underwriting status
        if page1.locator("#resultCloseButton").is_visible():
            print("Policy Status  : Referred")
            page1.locator("#resultCloseButton").click()
            status = "Referred"
        else:
            print("Policy Status  : Not Referred")
            status = "Not Referred"

        # Step 3: Review (Common for both scenarios)
        page1.get_by_role("button", name="Review").click()
        page1.wait_for_timeout(30000)

        # Step 4: Submit for Underwriting (Common for both scenarios)
        page1.get_by_role("button", name="Submit for Underwriting").click()
        page1.wait_for_timeout(15000)

        # ---- Premiums ------
        amounts = page1.locator("span.sapMText", has_text="MYR")
        amounts.first.wait_for(state="visible", timeout=90000)

        si            = amounts.nth(0).inner_text().replace("\xa0", " ")
        gp            = amounts.nth(1).inner_text().replace("\xa0", " ")
        rebate        = amounts.nth(2).inner_text().replace("\xa0", " ")
        sst           = amounts.nth(3).inner_text().replace("\xa0", " ")
        sd            = amounts.nth(4).inner_text().replace("\xa0", " ")
        total_payable = amounts.nth(5).inner_text().replace("\xa0", " ")

        print("Sum Insured      :", si)
        print("Gross Premium    :", gp)
        print("Rebate           :", rebate)
        print("Service Tax      :", sst)
        print("Stamp Duty       :", sd)
        print("Total Payable    :", total_payable)

        return status

    def is_coverage_on(self, page1, prefix):
        switch = page1.locator(f'[id="__jsview1--UI_ENGG_MULTI_CON_QUOTE_CHILD.{prefix}_COV_IND"]')
        try:
            switch.wait_for(state="attached", timeout=10000)
        except Exception:
            return False
        return switch.get_attribute("aria-checked") == "true"

    def coverages(self, page1, sel_contract_type):
        if "Flight Delay" in sel_contract_type:
            coverages = [
                ("DSP", "Fly Thru Misconnection Service Guarantee"),
                ("ALP", "Flight Delay Reimbursement"),
                ("EDM", "Flight Change Reimbursement"),
            ]
        else:
            coverages = [("ICW", "On Time Guarantee")]

        for prefix, name in coverages:
            if self.is_coverage_on(page1, prefix):
                print(f"Coverage Selected: {name}")
                self.edit_coverage_fields(page1, prefix, name)

    def edit_coverage_fields(self, page1, prefix, name):
        base = f"__jsview1--UI_ENGG_MULTI_CON_QUOTE_CHILD.{prefix}_"

        # Wait until this coverage's fields are visible
        page1.locator(f'[id="{base}COV_LIMIT_AM-inner"]').wait_for(state="visible", timeout=15000)

        # ----- Declaration Period (Campaign only) -----
        if campaign["type"] == "Campaign":
            page1.locator(f'[id="{base}ZZDECPERIOD_CD-arrow"]').click()
            page1.get_by_role("option", name=campaign["declaration"], exact=True).click()
            declaration_period = page1.locator(f'[id="{base}ZZDECPERIOD_CD-labelText"]').inner_text()
            print(f"Declaration Period :", declaration_period)

        # ----- Sum Insured -----
        sum_insured = page1.locator(f'[id="{base}COV_LIMIT_AM-inner"]')
        sum_insured.click()
        sum_insured.fill(campaign["si"])
        sum_insured.press("Tab")

        # ----- Premium Method -----
        page1.locator(f'[id="{base}ZZPREMMETHOD_CD-arrow"]').click()
        page1.get_by_role("option", name=campaign["prem_method"], exact=True).click()
        premium_method = page1.locator(f'[id="{base}ZZPREMMETHOD_CD-labelText"]').inner_text()
        print(f"Premium Method :", premium_method)

        # ----- Premium Method Selection -----
        if campaign["prem_method"] == "Rate per Traveller/Trip":
            travelers = page1.locator(f'[id="{base}COV_ZZTOTNOOFPOL_VL-inner"]')
            travelers.fill(campaign["no of traveler"])
            travelers.press("Tab")
            print(f"No of Travelers :", campaign["no of traveler"])

        elif campaign["prem_method"] == "% of Fare":
            flight_fare = page1.locator(f'[id="{base}COV_ZZFLYTFARE_AM-inner"]')
            flight_fare.fill(campaign["Flight fare"])
            flight_fare.press("Tab")
            print(f"Flight Fare :", campaign["Flight fare"])

        # ----- Fare Rate -----
        rate = page1.locator(f'[id="{base}COV_PREMRATE_VL-inner"]')
        rate.click()
        rate.press("ControlOrMeta+a")
        rate.fill(campaign["Rate"])
        rate.press("Tab")

        # ----- Premium Rate -----
        premium_rate = rate.input_value()
        print(f"Premium Rate :", premium_rate)
    
    def approved_quote(self, page, submission_no):
        page.get_by_role("link", name="Home").click()
        page.get_by_role("tablist", name="Group Navigation").get_by_text("Quotation Management").click()
        with page.expect_popup() as page1_info:
            page.get_by_role("link", name="My Insurance Worklist Extn").click()
        page1 = page1_info.value
        page1.locator("[id*='TextForSubmissionNumber']").filter(has_text=submission_no).click()
        page1.wait_for_load_state("networkidle")
        page1.locator("[id*='TextForQuoteOptionId'][id$='-txt']").first.click()

        return page1

    def generate_quote(self, page1):
        try:
            # ----- Quote Letter -----
            with page1.expect_popup(timeout=7000) as page2_info:
                page1.get_by_role("button", name="Generate Quote Letter").click()
                page1.wait_for_timeout(7000)
            page2 = page2_info.value
            page2.close()
        except:
            pass
        page1.locator("#idDisclaimerCB-arrow").click()
        page1.get_by_role("option", name="Yes").click()
        page1.wait_for_timeout(5000)

    def issue_policy(self, page1):
        quote_btn = page1.get_by_role("button", name="Generate Quote Letter")
        issue_btn = page1.get_by_role("button", name="Issue Policy")
        ok_btn = page1.get_by_role("button", name="OK", exact=True)
        policy_no = page1.locator("[id$='policyIdForReviewQuote-text']")

        def click_issue_and_wait(timeout_ms):
            issue_btn.click()
            try:
                ok_btn.click(timeout=3000)
            except Exception:
                pass
            try:
                policy_no.wait_for(state="visible", timeout=timeout_ms)
                return True
            except PlaywrightTimeout:
                return False

        # 1. Click Issue Policy, wait 25s
        found = click_issue_and_wait(25000)

        # 2. Refresh and check again
        if not found:
            page1.reload()
            page1.wait_for_load_state("load")
            page1.wait_for_timeout(5000)
            found = policy_no.is_visible()

        # 3. Quote letter -> Yes -> Issue Policy, wait 30s
        if not found:
            page1.wait_for_timeout(7000)
            if quote_btn.is_visible():
                page1.locator("span.sapMSltLabel").click()
                page1.get_by_role("option", name="Yes").click()
                page1.wait_for_timeout(15000)
            found = click_issue_and_wait(30000)

        if not found:
            raise Exception("Policy number not displayed after retries")

        policy_number = policy_no.inner_text().strip()
        print("Policy Number    :", policy_number)
        return policy_number

    def log_submission(self, submission_no, file_path="policy_numbers.txt"):
        with open(file_path, "a", encoding="utf-8") as f:
            f.write(f"{campaign['type']} - {submission_no} - {' ' * 12} - {campaign['title']}\n")

    def save_policy_number(self, submission_no, policy_number, file_path="policy_numbers.txt"):
        prefix = f"{campaign['type']} - {submission_no} -"
        new_line = f"{campaign['type']} - {submission_no} - {policy_number} - {campaign['title']}\n"

        with open(file_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        for i, line in enumerate(lines):
            if line.startswith(prefix):
                lines[i] = new_line
                break
        else:
            lines.append(new_line)

        with open(file_path, "w", encoding="utf-8") as f:
            f.writelines(lines)
    
    def pqm_logout(self, page1):
        print("Terminating the Session")
        page1.wait_for_timeout(3000)
        page1.locator("#meAreaHeaderButton").click()
        page1.get_by_text("Sign Out").click()
        page1.get_by_role("button", name="OK", exact=True).click()
        page1.wait_for_timeout(5000)
        page1.close()

    def pm_logout(self, page):
        page.wait_for_timeout(3000)
        page.locator("#meAreaHeaderButton").click()
        page.get_by_text("Sign Out").click()
        page.get_by_role("button", name="OK").click()
        page.wait_for_timeout(5000)

# ========= Individual - PQM New Business ============
class Individual:
    def _get_creds(self):
        load_dotenv()
        return os.getenv("santhosh"), os.getenv("san_pass")

    def first_login(self, page):
        page.goto(uat_url)
        user, password = self._get_creds()

        page.get_by_role("textbox", name="User").click()
        page.get_by_role("textbox", name="User").fill(user)
        page.get_by_role("textbox", name="Password").click()
        page.get_by_role("textbox", name="Password").fill(password)
        page.get_by_role("button", name="Log On").click()

    def second_login(self, page):
        user, password = self._get_creds()

        page.get_by_label("User").fill(user)
        page.get_by_label("Password").fill(password)
        page.get_by_role("button", name="Log On").click()
        page.wait_for_load_state("networkidle")
        print(f"PQM User logged in as: {user}")

    def navigate_to_quote(self, page):
        page.wait_for_timeout(5000)
        page.get_by_label("More groups").click()
        page.get_by_role("option", name="Quotation Management").click()
        # page.get_by_label("Group Navigation").get_by_text("Quotation Management").click()
        with page.expect_popup() as page1_info:
            page.get_by_role("link", name="Create Insurance Quote Extn").click()
        page1 = page1_info.value
        page.wait_for_timeout(30000)
        return page1

    def bp_screen(self, page1):

        # ------ CPBP ------
        page1.get_by_role("form", name="Commission Participant").get_by_label("Show Value Help").click()
        cpbp = page1.get_by_role("searchbox", name="Search")
        cpbp.fill(campaign["CPBP"])
        cpbp.press("Enter")
        com = page1.get_by_role("option").first
        com.click()

        # ------- Product Selection --------
        page1.get_by_role("form", name="Sales Product Information").get_by_label("Show Value Help").click()
        page1.wait_for_timeout(2000)
        page1.get_by_text("Personal Accident, Travel & Health", exact=True).click()

        # ------ BP selection ---------
        page1.get_by_label("Select Options").click()
        page1.get_by_role("option", name="Organization").click()
        page1.get_by_role("form", name="Policyholder Information").get_by_label("Show Value Help").click()

        bp = page1.get_by_role("searchbox", name="Search")
        bp.fill(campaign["BP"])
        bp.press("Enter")
        first_bp = page1.get_by_role("option").first
        first_bp.click()

        submission_no = page1.locator("#__xmlview2--inputTextForQuoteId").inner_text()
        print("Submission Number    :", submission_no)

        page1.get_by_role("button", name="Save").click()
        page1.get_by_role("button", name="Next").click()
        page1.get_by_role("button", name="Continue").click()

        return submission_no

    def ind_quote(self, page1):
        # ---- Policy Title -----
        page1.wait_for_timeout(15000)
        page1.locator("[id$='POL_ZZPOLTITLE_CD']").click()
        page1.get_by_role("option", name=individual["ind_title"], exact=True).click()

        # page1.get_by_role("checkbox", name="Travelling in Group").click()

        # --- Policy Type ---
        # page1.locator("[id=\"__jsview0--UI_PROD_QUOTE_EXT.POL_ZZPOLTYPE_CD-arrow\"]").click()

        # ----- Contract Details ----
        page1.get_by_role("table", name="Contract Details").get_by_role("button", name="edit").click()

        # ---- Travel End Date -----
        # page1.get_by_role("textbox", name="Travel End Date").fill("20.12.2027")

        # ----- Route Type -----
        individual["route_type"] = random.choice(ROUTES_BY_TITLE[individual["ind_title"]])
        print(f"Title: {individual['ind_title']} | Route: {individual['route_type']}")

        page1.locator("[id$='CON_ZZTRDESTN_CD']").click()
        page1.get_by_role("option", name=individual["route_type"], exact=True).click()

        # ---- Plan Type ----
        page1.locator('[id$="CON_ZZPLANTYP_CD"]').click()
        page1.get_by_role("option", name=individual["plan_type"]).click()

        # ---- Travel Area Zone -------
        area = page1.locator("[id=\"__jsview3--UI_ENGG_MULTI_CON_QUOTE_CHILD.CON_ZZDESTN_CD-arrow\"]")
        if area.is_visible(timeout=30000):
            area.click()
            page1.get_by_role("option", name=individual["area"]).click()

        # ---- Trip Type -----
        page1.locator("[id$='CON_ZZTRIP_CD']").click()
        page1.get_by_role("option", name=individual["trip_type"]).click()

        # page1.get_by_role("textbox", name="Sum Insured").fill("500,000.00")

        page1.pause()
        page1.wait_for_timeout(5000)
        page1.get_by_role("button", name="edit").click()

        # ---- Relation of IO ----
        page1.locator('[id$="IO_ZZRELATION_CD"]').click()
        page1.get_by_role("option", name="Employee").click()

        page1.get_by_role("textbox", name="Insured BP No.").click()
        page1.get_by_role("searchbox", name="Search").click()
        page1.get_by_role("searchbox", name="Search").fill("Vamshi")
        page1.get_by_role("searchbox", name="Search").press("Enter")
        page1.get_by_role("option").first.click()
        page1.wait_for_timeout(3000)

        io_bp = page1.get_by_role("textbox", name="Insured BP No.").input_value()
        print("Insured Person:",{io_bp})

        age = page1.locator('[id="__jsview2--UI_IO_PERSON_QUOTE_EXT.IO_ZZAGE_VL-inner"]').input_value()
        print("Age:", age)

        page1.get_by_role("button", name="Save").click()
        page1.get_by_role("button", name="Cancel").click()

        page1.get_by_role("button", name="Save").click()
        page1.get_by_role("button", name="Cancel").click()

        page1.get_by_role("button", name="Save").click()
        page1.get_by_role("button", name="Simulate Underwriting").click()
        page1.get_by_role("button", name="Review").click()

    def pqm_logout(self, page1):
        print("Terminating the Session")
        page1.wait_for_timeout(3000)
        page1.locator("#meAreaHeaderButton").click()
        page1.get_by_text("Sign Out").click()
        page1.get_by_role("button", name="OK", exact=True).click()
        page1.wait_for_timeout(5000)
        page1.close()

    def pm_logout(self, page):
        page.wait_for_timeout(3000)
        page.locator("#meAreaHeaderButton").click()
        page.get_by_text("Sign Out").click()
        page.get_by_role("button", name="OK").click()
        page.wait_for_timeout(5000)

# ============ Underwriter ==============
class UW_SAP:
    def __init__(self, sap):
        self.sap = sap

    def _get_creds(self):
        load_dotenv()
        return os.getenv("uw"), os.getenv("uw_pass")

    def first_login(self, page):
        page.goto(uat_url)
        user, password = self._get_creds()

        page.get_by_role("textbox", name="User").click()
        page.get_by_role("textbox", name="User").fill(user)
        page.get_by_role("textbox", name="Password").click()
        page.get_by_role("textbox", name="Password").fill(password)
        page.get_by_role("button", name="Log On").click()

    def second_login(self, page):
        user, password = self._get_creds()

        page.get_by_label("User").fill(user)
        page.get_by_label("Password").fill(password)
        page.get_by_role("button", name="Log On").click()
        page.wait_for_load_state("networkidle")
        print(f"Underwriter logged in as: {user}")

    def navigate_to_uw(self, page):
        page.get_by_label("More groups").click()
        page.get_by_role("option", name="Quotation Management").click()
        # page.get_by_label("Group Navigation").get_by_text("Quotation Management").click()
        with page.expect_popup() as page1_info:
            page.get_by_role("link", name="My Underwriting Worklist Extn").click()
        page1 = page1_info.value
        page.wait_for_timeout(5000)
        return page1

    def approving(self, page1, submission_no):
        page1.get_by_role("cell", name= submission_no).click()
        page1.wait_for_load_state("networkidle")
        print(f"Submission Number: {submission_no} found in the Underwriting worklist ")
        page1.get_by_role("button", name="Underwrite").click()
        page1.get_by_role("button", name="Multi Select").click()
        page1.get_by_role("button", name="Select All", exact=True).click()
        page1.get_by_role("button", name="Assign to Me").click()
        page1.get_by_role("button", name="Accept").click()
        page1.get_by_role("button", name="OK").click()