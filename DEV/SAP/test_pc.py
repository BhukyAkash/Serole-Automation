from test_motor import test_pc

# pytest -s sap\test_pc.py

def test_sappc(page, browser):
    # First browser
    test_pc(page)

    # Second Browser
    sap_context = browser.new_context(no_viewport=True)
    sap_page = sap_context.new_page()

    test_pc(sap_page)

    sap_context.close()