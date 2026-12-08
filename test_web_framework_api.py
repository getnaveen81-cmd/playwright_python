import json

import pytest
from playwright.sync_api import Playwright, expect

from pageObjects.login import LoginPage


from pageObjects.dashboard import DashBoardPage
from utils.apiBase import APIUtils

with open('data/credentials.json') as file:
    test_data = json.load(file)
    print(test_data)
    user_credentials_list = test_data["credentials"]

@pytest.mark.parametrize("user_credentials", user_credentials_list)
def test_e2e_web_api(playwright:Playwright, browser_instance, user_credentials):
    userName = user_credentials["userEmail"]
    userPassword = user_credentials["userPassword"]

    #create order => order id
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright,user_credentials)

    #login page
    loginPage = LoginPage(browser_instance)
    loginPage.navigate()
    dashboardPage = loginPage.login(userName,userPassword)
    ordersHistoryPage = dashboardPage.selectOrdersNavLink()
    orderDetailsPage = ordersHistoryPage.selectOrder(orderId)
    orderDetailsPage.verifyOrderMessage()


    
