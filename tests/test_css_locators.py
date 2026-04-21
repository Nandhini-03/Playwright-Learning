from playwright.sync_api import Page, expect

def test_css_selectors(page:Page):
    page.goto("https://demowebshop.tricentis.com/")

    # # tag id -> tag#id  -> tag is optional
    # page.locator("input#small-searchterms").fill("T-shirts")
    # # page.locator("#small-searchterms").fill("T-shirts")  # also correct
    # page.wait_for_timeout(5000)

    # # tag class -> tag.class -> tag is optional
    # page.locator("input.search-box-text").fill("T-shirts")
    # # page.locator(".search-box-text").fill("T-shirts") # also correct
    # page.wait_for_timeout(5000)

    # tag attribute -> tag[attribute] -> tag is optional
    page.locator("input[name=q]").fill("T-shirts")
    # page.locator("[name=q]").fill("T-shirts") # also correct
    page.wait_for_timeout(5000)

    # tag class attribute -> tag.class[attribute] -> tag is optional
    page.locator("input.search-box-text[value='Search store']")
    # page.locator(".search-box-text[value='Search store']") # also correct
    page.wait_for_timeout(5000)