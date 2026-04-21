import time
from playwright.sync_api import Page, expect
import pytest

# @pytest.fixture(scope="class")
# def class_page(playwright, request):
#     browser = playwright.chromium.launch(headless=False)
#     context = browser.new_context()
#     page = context.new_page()
#     yield page
#     context.close()
#     browser.close()

# class TestPracticePwLocators():
#     @pytest.fixture(autouse=True, scope="session")
#     def setup(self, class_page):
#         self.page = class_page

#     def test_open_url(self):
#         self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
#         expect(self.page.get_by_alt_text("company-branding")).to_be_visible

#     def test_enter_username(self):
#         expect(self.page.get_by_label("Username")).to_be_visible
#         self.page.get_by_label("Username").fill("Admin")
#         self.page.wait_for_timeout(5000)


def test_verify_pw_locators(page:Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    expect(page.get_by_alt_text("company-branding")).to_be_visible
    time.sleep(2)

    expect(page.get_by_placeholder("Username")).to_be_visible
    page.get_by_placeholder("Username").fill("Admin")
    page.wait_for_timeout(2000)

    expect(page.get_by_placeholder("Password")).to_be_visible
    page.get_by_placeholder("Password").fill("admin123")
    page.wait_for_timeout(2000)

    expect(page.get_by_role("button", name=' Login ')).to_be_visible
    page.get_by_role("button", name=' Login ').click()
    page.wait_for_timeout(2000)
    assert page.url == 'https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index'
    time.sleep(5)




