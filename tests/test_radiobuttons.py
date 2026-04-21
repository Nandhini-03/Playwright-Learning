from playwright.sync_api import Page, expect

def test_handle_radio_buttons(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    buttonXpath = page.locator("#male")

    # Validate visibility and enability
    expect(buttonXpath).to_be_visible
    expect(buttonXpath).to_be_enabled

    # Validate not checked initially
    expect(buttonXpath).not_to_be_checked()

    # Select/Check radio button
    buttonXpath.check()
    expect(buttonXpath).to_be_checked()
    page.wait_for_timeout(3000)
