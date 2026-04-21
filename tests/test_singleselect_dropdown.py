from playwright.sync_api import Page, expect

def test_verify_single_select_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com")

    # 3 ways to select options from dropdown
    # By label
    page.locator("#country").select_option("India")
    page.locator("#country").select_option(label="India")

    # By value
    page.locator('#country').select_option("germany")
    page.locator('#country').select_option(value="germany")

    # By Index
    page.locator("#country").select_option(index=3)

    # Check number of options in dropdown
    dropdown_options = page.locator("#country>option")
    expect(dropdown_options).to_have_count(10)

    for text in dropdown_options.all_text_contents():
        print("dropdown value : ", text)