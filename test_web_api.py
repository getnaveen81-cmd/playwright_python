from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils


def test_e2e_web_api(playwright:Playwright):

    #create order => order id
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright)

    #login
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill("user321@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("User@321")
    page.get_by_role("button",name="Login").click()

    #orders history page => order is present
    page.get_by_role("button", name="ORDERS").click()
    row = page.locator("tr").filter(has_text=orderId)
    row.get_by_role("button",name="View").click()

    print(page.locator(".tagline").text_content())
    expect(page.locator(".tagline")).to_have_text("Thank you for Shopping With Us")
    context.close()

    
