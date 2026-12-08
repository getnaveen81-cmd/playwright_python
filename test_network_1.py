import pytest
from playwright.sync_api import Page, expect

fakePayloadOrderResponse = {"data":[],"message":"No Orders"}

# Intercepting response calls with route->fulfil methods to test edge cases

def intercept_response(route):
    route.fulfill(
        json= fakePayloadOrderResponse
    )
@pytest.mark.smoke
def test_network_1(page:Page):
    page.goto("https://rahulshettyacademy.com/client/")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("user321@gmail.com")
    page.get_by_placeholder("enter your passsword").fill("User@321")
    page.get_by_role("button", name="Login").click()
    page.get_by_role("button", name="ORDERS").click()
    order_text = page.locator(".mt-4").text_content()
    print(order_text)
    expect(page.locator(".py-5")).to_have_text(order_text)


