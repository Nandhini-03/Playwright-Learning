from playwright.sync_api import Page, expect

def test_verify_xpath_locators(page:Page):
    page.goto("https://demowebshop.tricentis.com/")

    # Absolute Xpath
    logo = page.locator('/html/body/div[4]/div[1]/div[1]/div[1]/a/img')
    expect(logo).to_be_visible

    # Relative Xpath -> //tagname[@attribute='value']
    expect(page.locator('//img[@alt="Tricentis Demo Web Shop"]')).to_be_visible
    page.wait_for_timeout(5000)

    # Xpath with contains()
    computerProducts = page.locator('//h2//a[contains(@href, "computer")]')
    expect(computerProducts).to_have_count(4)

    # Text of first element
    firstElementText = computerProducts.first.text_content()
    print("firstElementText", firstElementText)

    # Text of last element
    secondElementText = computerProducts.last.text_content()
    print("secondElementText", secondElementText)

    # Text of n'th element
    thirdElementText = computerProducts.nth(2).text_content()
    print("thirdElementText", thirdElementText)

    # Print title of products using loop
    for title in computerProducts.all_text_contents():
        print("title", title)

    
    # Xpath with startswith()
    buildingProducts = page.locator("//h2//a[starts-with(@href,'/build')]")
    print("buildingProducts", buildingProducts)
    print("count of buildingProducts", buildingProducts.count())
    expect(buildingProducts).to_have_count(3)

    # Xpath with text()
    registerLink = page.locator('//a[text()="Register"]')
    expect(registerLink).to_be_visible()


    # Xpath with last()
    googlePlusLink = page.locator('//div[@class="column follow-us"]//li[last()]')
    expect(googlePlusLink).to_have_text('Google+')

    # Xpath with position()
    twitterLink = page.locator('//div[@class="column follow-us"]//li[position()=2]')
    expect(twitterLink).to_have_text('Twitter')

