from playwright.sync_api import Page, expect

def test_openurl(page:Page, request):
    browser_name = request.config.getoption("--browser")
    print(f"\nLaunching browser: {browser_name}")
    page.goto("https://practicetestautomation.com/practice-test-login/")
    print("Entered Url")
    expect(page).to_have_url("https://practicetestautomation.com/practice-test-login/")