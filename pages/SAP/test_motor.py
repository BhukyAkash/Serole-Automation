import SAP.sap_utils as sap
import pytest
from vehicle_info import info

# pytest -s SAP\test_motor.py::test_mc
@pytest.mark.no_network_logger
def test_mc(page):
    try:
        print("\n================ SAP - MC Policy ============")
        print(f"Vehicle Number  : {info['MC']['vehicle_no']}")
        print(f"Business Partner: {info['BP_MC']}")
        sap.url(page)
        user = sap.login(page)

        # -------- Storing of SAP Locator --------
        frame = page.locator("iframe[title='Application']").content_frame

        # -------- Policy Dates --------
        page.wait_for_load_state("networkidle")
        sap.policy_dates(frame, page)

        # -------- Product --------
        sap.mc_product(frame, page)

        # -------- BP & Commission Contract --------
        if str(info["BP_MC"]).strip().upper() == "NO BP FOUND":
            print("No BP Found - Skipping MC automation")
            return
        else:
            sap.bp(frame, page, info["BP_MC"])

        # -------- Contract Level --------
        contract_start = sap.mc_contract(frame, page)

        # -------- Coverage Type --------
        sap.mc_coverage(frame, page)

        # -------- Release Application ----------
        sap.release(frame, page, "MC", contract_start, user)

        # ------- ISM & NCD Service --------
        # sap.service(frame, page)

    except Exception as e:
        print(f"Test failed: {e}")

    finally:
        page.wait_for_timeout(3000)
        page.locator("#meAreaHeaderButton").click()
        page.get_by_text("Sign Out").click()
        page.get_by_role("button", name="OK").click()
        page.wait_for_timeout(5000)

# pytest -s SAP\test_motor.py::test_pc
@pytest.mark.no_network_logger
def test_pc(page):
    try:
        print("\n================ SAP - PC Policy ============")
        print(f"Vehicle Number  : {info['PC']['vehicle_no']}")
        print(f"Business Partner: {info['BP_PC']}")
        sap.url(page)
        user = sap.login(page)

        # ----- Storing of SAP Locator --------
        frame = page.locator("iframe[title='Application']").content_frame

        # ----------- Policy Dates --------
        sap.policy_dates(frame, page)

        # -------- Product --------
        sap.pc_product(frame, page)

        # ----- BP & Commission Contract ------
        if str(info["BP_PC"]).strip().upper() == "NO BP FOUND":
            print("No BP Found - Skipping PC automation")
            return
        else:
            sap.bp(frame, page, info["BP_PC"])

        # -------- Contract Level --------
        contract_start = sap.pc_contract(frame, page)

        # -------- Coverage Type --------------
        sap.pc_coverage(frame, page)

        # -------- Release Application --------
        sap.release(frame, page, "PC", contract_start, user)

        # ------- ISM & NCD Service --------
        # sap.service(frame, page)

    except Exception as e:
        print(f"Test failed: {e}")

    finally:
        page.wait_for_timeout(3000)
        page.locator("#meAreaHeaderButton").click()
        page.get_by_text("Sign Out").click()
        page.get_by_role("button", name="OK").click()
        # page.wait_for_timeout(5000)

# pytest -s SAP\test_motor.py::test_cv
@pytest.mark.no_network_logger
def test_cv(page):
    try:
        print("\n================ SAP - CV Policy ============")
        print(f"Vehicle Number  : {info['CV']['vehicle_no']}")
        print(f"Business Partner: {info['BP_CV']}")
        sap.url(page)
        user = sap.login(page)

        # ----- Storing of SAP Locator --------
        frame = page.locator("iframe[title='Application']").content_frame

        # ----------- Policy Dates --------
        sap.policy_dates(frame, page)

        # -------- Product --------
        sap.cv_product(frame, page)

        # ----- BP & Commission Contract ------
        if str(info["BP_CV"]).strip().upper() == "NO BP FOUND":
            print("No BP Found - Skipping CV automation")
            return
        else:
            sap.bp(frame, page, info["BP_CV"])

        # -------- Contract Level --------
        contract_start = sap.cv_contract(frame, page)

        # -------- Coverage Type --------------
        sap.cv_coverage(frame, page)

        # -------- Release Application --------
        sap.release(frame, page, "CV", contract_start, user)

        # ------- ISM & NCD Service --------
        # sap.service(frame, page)

    except Exception as e:
        print(f"Test failed: {e}")

    finally:
        page.wait_for_timeout(3000)
        page.locator("#meAreaHeaderButton").click()
        page.get_by_text("Sign Out").click()
        page.get_by_role("button", name="OK").click()
        page.wait_for_timeout(5000)