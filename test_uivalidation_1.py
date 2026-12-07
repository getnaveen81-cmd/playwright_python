import time

from playwright.sync_api import Page, expect


def test_uiValidationDynamicScript(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("combobox").select_option("teach")
    page.get_by_role("link", name="terms and conditions").click()
    page.get_by_role("checkbox", name="terms").check()
    page.get_by_role("button", name="Sign In").click()
    iphoneProduct = page.locator("app-card").filter(has_text="iphone X")
    iphoneProduct.get_by_role("button").click()
    nokiaProduct = page.locator("app-card").filter(has_text="Nokia Edge")
    nokiaProduct.get_by_role("button").click()
    page.get_by_text(" Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)


def test_handlingChildWindows(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as newPage_info:
        page.locator("a[href*='documents-request']").click()
        childPage = newPage_info.value
        text = childPage.locator(".red").text_content().split("at")[1].split(" ")[1]

        print(" "+text)
        assert text == "mentor@rahulshettyacademy.com"



