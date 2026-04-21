import re
from playwright.sync_api import expect

def test_google_search(page):
    page.goto("https://www.google.com/ncr")
    print("opened google")
    try:
        page.get_by_role("button", name="Accept all").click(timeout=5000)
    except Exception:
        print("No popup")

    page.get_by_role("combobox", name='Search').fill("Playwright Python")
    page.keyboard.press("Enter")
    expect(page).to_have_title(re.compile("Playwright", re.IGNORECASE))
