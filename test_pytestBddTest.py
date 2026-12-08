import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from conftest import browser_instance
from pageObjects.login import LoginPage
from utils.apiBaseFramework import APIUtils

scenarios('features/orderTransaction.feature')

@pytest.fixture
def shared_data():
    return {}

@given(parsers.parse('place the order with {username} and {password}'))
def place_the_order(playwright,username,password,shared_data):
    user_credentials = {'userEmail': username, "userPassword": password}
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)
    shared_data['order_id'] = orderId


@given('the user is on the landing page')
def user_is_on_landingPage(browser_instance,shared_data):
    loginPage = LoginPage(browser_instance)
    loginPage.navigate()
    shared_data['login_page'] = loginPage


@when(parsers.parse('user login to portal with {username} and {password}'))
def login_to_portal(username,password,shared_data):
    loginPage = shared_data['login_page']
    dashboardPage = loginPage.login(username,password)
    shared_data['dashboard_page'] = dashboardPage


@when('navigate to orders page')
def navigate_to_orderHistoryPage(shared_data):
    dashboardPage = shared_data['dashboard_page']
    ordersHistoryPage = dashboardPage.selectOrdersNavLink()
    shared_data['orders_history_page'] = ordersHistoryPage


@when('select orderId')
def select_orderId(shared_data):
    ordersHistoryPage = shared_data['orders_history_page']
    orderId = shared_data['order_id']
    orderDetailsPage = ordersHistoryPage.selectOrder(orderId)
    shared_data['order_details_page'] = orderDetailsPage



@then('order message is successfully displayed')
def verify_order_message_is_successfully_displayed(shared_data):
    orderDetailsPage = shared_data['order_details_page']
    orderDetailsPage.verifyOrderMessage()
