import pytest
from playwright.sync_api import sync_playwright
from config.config import url

@pytest.fixture
def launch():
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=False)
        context=browser.new_context()
        page=context.new_page()
        page.goto(url)
        yield page
        context.close()
        browser.close()
