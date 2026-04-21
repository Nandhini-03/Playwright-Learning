from itertools import count
from math import exp
from playwright.sync_api import Page, expect

def test_verify_css_selectors(page:Page):
    page.goto("https://demowebshop.tricentis.com/")

    # Visibility of logo
    expect(page.get_by_alt_text("Tricentis Demo Web Shop")).to_be_visible

    # count of computer related products
    products = page.locator("h2>a[href*='computer']")
    totalComputerProducts = products.count()
    print("totalComputerProducts", totalComputerProducts)
    

    # print name of first and n'th product
    print("first product name", products.first.text_content())
    print("name of N th product", products.nth(1).text_content())

    # Print all product names
    productTitles = products.all_text_contents()
    print("All product names", productTitles)

    # Products starting with "/build" in href attribute
    building_products = page.locator('h2 > a[href^="/build"]')   # [href^="/build"] mimics XPath starts-with()
    expect(building_products).to_have_count(3)

    # Register link using CSS selector with exact text match
    register_link = page.locator('a[href="/register"]')
    expect(register_link).to_be_visible()

    # Last social media link (Google+) using :last-child
    google_plus_link = page.locator('.follow-us ul li:last-child')
    expect(google_plus_link).to_have_text("Google+")

    # Second social media link (Twitter) using :nth-child(2)
    twitter_link = page.locator('.follow-us ul li:nth-child(2)')
    expect(twitter_link).to_have_text("Twitter")

