from playwright.sync_api import Page, expect

def test_bootstrap_dropdown(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    # Login 
    page.get_by_placeholder("Username").fill("Admin")
    page.wait_for_timeout(1000)

    page.get_by_placeholder("Password").fill("admin123")
    page.wait_for_timeout(1000)

    page.get_by_role("button", name=' Login ').click()
    page.wait_for_timeout(5000)
    assert page.url == 'https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index'

    # Open PIM
    page.get_by_text("PIM").click()
    page.wait_for_timeout(2000)
    
    # Click on Job Title dropdown

    page.locator("form i").nth(2).click()
    # form — targets the element
    # i — targets the element (commonly used for icons)
    # The space between them means descendant (any inside , not just direct children)

    # Capture all options from dropdown
    page.wait_for_timeout(2000)
    options = page.locator("div[role='listbox'] span")
    count = options.count()
    print("number of options in dropdown", count)
    expect(options).to_have_count(count)
    page.wait_for_timeout(2000)

    print("All options from dropdown", options.all_text_contents())

    for i in range(count):
        print(options.nth(i).text_content())

    # Select/click on specific option
    for i in range(count):
        text = options.nth(i).inner_text()
        print("option to be selected", text)
        if text == 'Automaton Tester':
            print("Matching")
            options.nth(i).click()
            break

    page.wait_for_timeout(2000)


    