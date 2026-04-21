# import pytest
# from playwright.sync_api import sync_playwright

# @pytest.fixture(scope="session")
# def browser(request):
#     browser_names = request.config.getoption("--browser")
#     browser_name = browser_names[0]
#     print("browser_name", browser_name)
#     with sync_playwright() as p:
#         browser_type = getattr(p, browser_name)
#         browser = browser_type.launch(headless=False)
#         # browser = p.chromium.launch(headless=False)
#         yield browser
#         browser.close()

# @pytest.fixture()
# def page(browser):
#     page = browser.new_page()
#     yield page
#     page.close()

