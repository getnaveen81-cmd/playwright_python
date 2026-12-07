import time

from narwhals import nth
from playwright.sync_api import Page, expect


def test_UIChecks(page:Page):
    # # show/hide, placeholder
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button",name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    # handling alerts
    page.on("dialog", lambda dialog:dialog.accept())
    page.get_by_role("button",name="Confirm").click()

    # handling frames
    pageFrame = page.frame_locator("#courses-iframe")
    pageFrame.get_by_role("link",name="All Access plan").click()
    expect(pageFrame.locator("body")).to_contain_text("why we are Leaders in market?!")


    #mouse hover
    page.locator("#mousehover").hover()
    page.get_by_role("link", name="Reload").click()

    #handling tables identify the price of the rice = 37
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for num in range(page.locator("th").count()):
        if page.locator("th").nth(num).filter(has_text="Price").count()>0:
            price_column = num
            print(f"the column number of price is : {num}")
            break
    rice_row = page.locator("tr").filter(has_text="Rice")
    expect(rice_row.locator("td").nth(price_column)).to_have_text("37")



