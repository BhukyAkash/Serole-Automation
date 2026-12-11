from sap_pqm import SAP, UW_SAP

# pytest -s test_uw.py
def test_sap(page):

    pqm = SAP()
    page1 = None
    try:
        print("\n================ SAP - Campaign Policy ============")

        pqm.first_login(page)
        pqm.second_login(page)
        page1           = pqm.navigate_to_quote(page)
        submission_no   = pqm.bp_screen(page1)
        status          = pqm.airasia(page1, submission_no)

        if status == "Referred":
            print("\n========== Underwriter Approval ==========")
            uw = UW_SAP(pqm)
            uw_browser = page.context.browser.browser_type.launch(headless=False, args=["--start-maximized"])
            uw_context = uw_browser.new_context(no_viewport=True)
            try:
                uw_page = uw_context.new_page()
                uw_page.bring_to_front()
                uw.first_login(uw_page)
                uw.second_login(uw_page)
                uw_popup = uw.navigate_to_uw(uw_page)
                uw.approving(uw_popup, submission_no)
                print("Quote has been Approved Successfully")

            finally:
                uw_context.close()
                uw_browser.close()
        else:
            print("Policy Not Referred - Skipping Underwriter Approval")

        page1 = pqm.approved_quote(page, submission_no)
        pqm.generate_quote(page1)
        policy_number = pqm.issue_policy(page1)
        pqm.save_policy_number(submission_no, policy_number)

    finally:
        try:
            pqm.pm_logout(page)
        except Exception as e:
            print(f"pm_logout skipped: {e}")

        if page1:
            try:
                pqm.pqm_logout(page1)
            except Exception as e:
                print(f"pqm_logout skipped: {e}")