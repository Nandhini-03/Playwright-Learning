from playwright.sync_api import Page, expect

def test_bootstrap_dropdown_practice(page:Page):
    page.goto("https://www.flipkart.com/")

    # page.get_by_placeholder("Search for Products, Brands and More").is_visible()
    page.locator("//form[@action='/search']/div/div/input").is_visible()

    # Enter value in search field
    page.locator("//form[@action='/search']/div/div/input").fill("Smart")
    page.wait_for_timeout(2000)

    # Get options xpath
    options = page.locator("//a[@class='ZBdLcw uOWdgt']")
    count = options.count()

    allOptions = options.all_text_contents()
    print("allOptions", allOptions)
    page.wait_for_timeout(2000)

    for i in range(count):
        print(options.nth(i).text_content())

    page.wait_for_timeout(2000)

    # Select specific option
    for i in range(count):
        text = options.nth(i).text_content()
        if text == 'smart tv':
            options.nth(i).click()
            break

    page.wait_for_timeout(5000)