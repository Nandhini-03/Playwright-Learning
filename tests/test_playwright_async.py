import playwright
from playwright.async_api import Page, expect
import playwright.async_api
import pytest

@pytest.mark.asyncio
async def test_openurl(page:Page):
    async with playwright.async_api as p: 
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto("https://practicetestautomation.com/practice-test-login/")
        await expect(page).to_have_url("https://practicetestautomation.com/practice-test-login/")