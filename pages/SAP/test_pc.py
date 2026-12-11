from playwright.sync_api import sync_playwright
from test_motor import test_pc
import pytest

# pytest -s sap\test_pc.py

@pytest.mark.no_network_logger
def test_sappc(page):
        # First browser
    test_pc(page)

    # ---- SAP Inquiry (Browser 2) ----
    with sync_playwright() as playwright:
        sap_browser = playwright.chromium.launch(headless=False, args=["--start-maximized"])
        sap_context = sap_browser.new_context(no_viewport=True)
        sap_page = sap_context.new_page()

        test_pc(sap_page)

        sap_context.close()
        sap_browser.close()