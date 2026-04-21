from playwright.sync_api import Page, expect

def test_verify_input_box(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    textBox = page.locator("#name")

    # Verify visibility and enability
    expect(textBox).to_be_visible()
    expect(textBox).to_be_enabled()

    # Check attribute of element
    expect(textBox).to_have_attribute("maxlength", '15')

    # Get attribute value
    textBox.get_attribute("maxlength")  # returns 15

    # Fill value in InputBox
    textBox.fill("Prakash")

    # Get input value from Text Box
    inputValue = textBox.input_value()
    print("value entered is : ", inputValue)
