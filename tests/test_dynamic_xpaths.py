from playwright.sync_api import Page
import re

def test_handle_dynamic_elements(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # Xpaths:
    #     1)//button[@name='start' or @name='stop']
    #     2)//button[starts-with(@name, 'st')]
    #     3)//button[contains(@name, 'st')]
    #     4)//button[text()='START' or text()='STOP']

    # # Using Xpaths ......
    # for i in range(5):
    #     buttonXpath = page.locator("//button[@name='start' or @name='stop']")
    #     buttonXpath.click()
    #     page.wait_f

    # CSS 
    #     1)button.start , button.stop
    #     2)button[name='start'], button[name='stop']
    #     3)button[name^='st']   # similar to starts-with()
    #     4)button[name*='st']   #  similar to contains()

    # # Using CSS ......
    # for i in range(5):
    #     buttonXpath = page.locator("button[name^='st']")
    #     buttonXpath.click()
    #     page.wait_for_timeout(2000)


    # Using Playwright Locator .....
    for i in range(5):
        buttonXpath = page.get_by_role("button", name=re.compile(r'ST.*'))
        buttonXpath.click()
        page.wait_for_timeout(2000)
