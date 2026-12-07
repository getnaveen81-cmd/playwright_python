import json

import pytest
from playwright.sync_api import Playwright, expect

from utils.apiBase import APIUtils

with open('playwright/data/credentials.json') as file:
    test_data = json.load(file)
    print(test_data)
    user_credentials_list = test_data["credentials"]

@pytest.mark.parametrize("user_credentials", user_credentials_list)
def test_e2e_web_api(playwright:Playwright, user_credentials):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #create order => order id
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright,user_credentials)

    #login

    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_placeholder("email@example.com").fill(user_credentials["userEmail"])
    page.get_by_placeholder("enter your passsword").fill(user_credentials["userPassword"])
    page.get_by_role("button",name="Login").click()

    # orders history page => order is present
    page.get_by_role("button", name="ORDERS").click()
    row = page.locator("tr").filter(has_text=orderId)
    # row.get_by_role("button",name="View").click()
    #
    # print(page.locator(".tagline").text_content())
    # expect(page.locator(".tagline")).to_have_text("Thank you for Shopping With Us")
    context.close()

    
