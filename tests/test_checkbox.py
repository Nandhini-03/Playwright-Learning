from playwright.sync_api import Page, expect
import random

def test_handle_check_boxes(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # Select checkbox
    checkBoxXpath = page.get_by_label("Sunday")

    # Validate visibility and enability
    expect(checkBoxXpath).to_be_visible
    expect(checkBoxXpath).to_be_enabled

    # Validate not checked initially
    expect(checkBoxXpath).not_to_be_checked()

    # # Select/Check the check box
    # checkBoxXpath.check()
    # expect(checkBoxXpath).to_be_checked()
    # page.wait_for_timeout(3000)

    # Count number of checkboxes
    days = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    dayLocators=[]

    for day in days:
        dayXpath = page.get_by_label(day)
        dayLocators.append(dayXpath)

    totalNumOfCheckboxes = len(dayLocators)

    # # Select all checkboxes and assert them
    # for checkbox in dayLocators:
    #     checkbox.check()
    #     expect(checkbox).to_be_checked()

    # page.wait_for_timeout(2000)

    # # UnSelect last 3 checkboxes
    # j=0
    # for i in range(3):
    #     print("j", j)
    #     print("dayLocators[-1 + j]", dayLocators[-1 + j])
    #     dayLocators[-1 + j].uncheck()
    #     expect(dayLocators[-1 + j]).not_to_be_checked()
    #     j = j-1

    # # # can also be written as 
    # # for checkbox in dayLocators[-3:]:
    # #     checkbox.uncheck()
    # #     expect(checkbox).not_to_be_checked()

    # page.wait_for_timeout(2000)

    # # Toggle checkboxes
    # for checkbox in dayLocators:
    #     checkboxSelected = checkbox.is_checked()
    #     if checkboxSelected:
    #         checkbox.uncheck()
    #         expect(checkbox).not_to_be_checked()
    #     else:
    #         checkbox.check()
    #         expect(checkbox).to_be_checked()

    # page.wait_for_timeout(5000)

    # # Randomly check checkboxes
    # randomLocators = random.sample(dayLocators, 3)
    # for checkbox in randomLocators:
    #     checkbox.check()
    #     expect(checkbox).to_be_checked()


    # page.wait_for_timeout(5000)

    # Select checkbox based on lable or input
    # weekday = 'Friday'
    weekday = input("Enter the weekday : ")

    for lable in days:
        if lable == weekday:
            checkbox = page.get_by_label(lable)
            checkbox.check()
            expect(checkbox).to_be_checked()


    page.wait_for_timeout(5000)

