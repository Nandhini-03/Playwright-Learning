from playwright.sync_api import Page

def test_verify_sorted_dropdown(page:Page):
    page.goto("https://testautomationpractice.blogspot.com")

    # dropdown_options = page.locator("#colors>option")  # unsorted list
    dropdown_options = page.locator('#animals>option')  # sorted list

    options_text = [text.strip() for text in dropdown_options.all_text_contents()]
    sorted_list = sorted(options_text)
    # sorted_list = sorted(options_text, reverse=True) #  to sort in descending order

    print("original list ", options_text)
    print("sorted list ", sorted_list)

    if options_text == sorted_list:
        print("dropdown is in sorted order")
    else:
        print("dropdown is not in sorted order")