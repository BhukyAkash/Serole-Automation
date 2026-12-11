from sap_pqm import Individual

# pytest -s test_ind.py
def test_sap(page):
    try:
        print("\n================ SAP - Campaign Policy ============")

        ind = Individual()
        ind.first_login(page)
        ind.second_login(page)
        page1= ind.navigate_to_quote(page)
        submission_no = ind.bp_screen(page1)
        ind.ind_quote(page1)
        page1.pause()


    finally:
        ind.pm_logout(page)
        ind.pqm_logout(page1)