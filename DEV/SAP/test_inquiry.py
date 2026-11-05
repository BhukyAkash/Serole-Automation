import SAP.sap_utils as sap

# pytest -s sap\test_inquiry.py

def test_inquiry(page):
    try:
        print("\n================ SAP - PC Policy============")
        sap.inquiry_url(page)
        user = sap.login(page)

        # ----- Storing of SAP Locator --------
        frame = page.locator("iframe[title='Application']").content_frame

        sap.travel_inquiry(frame, page)



    finally:
        page.wait_for_timeout(3000)
        page.locator("#meAreaHeaderButton").click()
        page.get_by_text("Sign Out").click()
        page.get_by_role("button", name="OK").click()
        page.wait_for_timeout(5000)
