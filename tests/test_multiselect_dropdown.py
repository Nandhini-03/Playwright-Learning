from playwright.sync_api import Page, expect

def test_verify_multi_select_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com")

    # Select multiple options from dropdown
    # By label
    page.locator("#colors").select_option(["Red", "Blue", 'Green'])
    page.locator("#colors").select_option(label = ["Red", "Blue", 'Green'])

    # For multi dropdown selection value and index keyword is manadatory
    # By Value
    page.locator("#colors").select_option(value=['red', 'white', 'green'])

    # By Index
    page.locator('#colors').select_option(index=[2, 4])

    drodpown_options = page.locator("#colors>option")
    expect(drodpown_options).to_have_count(7)

