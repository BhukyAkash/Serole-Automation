import pytest
import threading
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, 
                                    args=["--start-maximized"],
                                    slow_mo=500)
        context = browser.new_context(no_viewport=True)  
        page = context.new_page()

        yield page

        context.close()
        browser.close()