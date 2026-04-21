from playwright.sync_api import Page, expect
import random

def test_verify_radiobuttons_checkbox(page:Page):
    page.goto("https://practice-automation.com/form-fields/")

    # # List all radio button values
    # radioButtons = ['Red', 'Blue', 'Yellow', 'Green', '#FFC0CB']

    # # Validate visibility, enability and not checked 
    # for i in radioButtons:
    #     radioXpath = page.locator("input[value='" + str(i) + "']")
    #     print("radioXpath", radioXpath)
    #     expect(radioXpath).to_be_visible()
    #     expect(radioXpath).to_be_enabled()
    #     expect(radioXpath).not_to_be_checked()

    
    # # Choose random radio button
    # randomRadioButton = random.sample(radioButtons, 1)
    # print("randomRadioButton", randomRadioButton)
    # selectedRadioButton = page.locator("input[value='" + str(randomRadioButton[0]) + "']")
    # print("selectedRadioButton", selectedRadioButton)
    # selectedRadioButton.check()
    # expect(selectedRadioButton).to_be_checked()

    # page.wait_for_timeout(2000)

    # List all checkbox lable
    favouriteDrinks = ['Water', 'Milk', 'Coffee', 'Wine', 'Ctrl-Alt-Delight']

    # Validate visibility, enability and not checked
    for i in favouriteDrinks:
        checkboxXpath = 'input[value=' + str(i) + ']'
        expect(page.locator(checkboxXpath)).to_be_visible()
        expect(page.locator(checkboxXpath)).to_be_enabled()
        expect(page.locator(checkboxXpath)).not_to_be_checked()

    page.wait_for_timeout(3000)

    
    # Check random checkboxes
    randomValues = random.sample(favouriteDrinks, 3)

    for value in randomValues:
        checkboxXpath = 'input[value=' + str(value) + ']'
        page.locator(checkboxXpath).check()
        expect(page.locator(checkboxXpath)).to_be_checked()

    page.wait_for_timeout(3000)

    # Toggle checkboxes
    for value in favouriteDrinks:
        checkboxXpath = 'input[value=' + str(value) + ']'
        checkboxLocator = page.locator(checkboxXpath)
        if (checkboxLocator).is_checked():
            checkboxLocator.uncheck()
            expect(checkboxLocator).not_to_be_checked()
        else:
            checkboxLocator.check()
            expect(checkboxLocator).to_be_checked()

    page.wait_for_timeout(3000)


