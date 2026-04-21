from playwright.sync_api import Page, expect
import re
import time

def test_verify_page_locators(page:Page):
    # page.get_by_alt_text()
    page.goto("https://demo.nopcommerce.com/")
    logo = page.get_by_alt_text("nopCommerce demo store")
    expect(logo).to_be_visible

    # page.get_by_text()
    expect(page.get_by_text("Welcome to our store")).to_be_visible # full text
    expect(page.get_by_text("Welcome to")).to_be_visible # partial text
    expect(page.get_by_text(re.compile(".*Welcome.*"))).to_be_visible # using regular expression

    # page.get_by_role()
    page.goto("https://demo.nopcommerce.com/register?returnUrl=%2F")
    expect(page.get_by_role("heading", name='Register')).to_be_visible

    # page.get_by_label()   
    page.get_by_label("First name:").fill("Gnana")
    page.get_by_label("Last name:").fill("Prakash")   

    # page.get_by_placeholder()
    searchField = page.get_by_placeholder("Search store")
    expect(searchField).to_be_visible
    searchField.fill("Apple Macbook Pro")
    page.wait_for_timeout(5000)  # milliseconds

    # page.get_by_title()
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    expect(page.get_by_title("Home page link")).to_have_text("Home")

    # page.get_by_test_id()
    expect(page.get_by_test_id("profile-name")).to_have_text("John Doe")