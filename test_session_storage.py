
from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils

#save and inject the session cookies into browser at run time with playwright
def test_session_storage(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    api_utils = APIUtils()
    getToken = api_utils.getToken(playwright)
    # script to inject token in local storage
    page.add_init_script(f"""localStorage.setItem('token','{getToken}')""")
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_role("button", name="ORDERS").click()
    expect(page.locator("h1.ng-star-inserted")).to_be_visible()
