import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def browser():

    playwright = sync_playwright().start()

    browser = playwright.chromium.launch(
        headless=False,
        slow_mo=200
    )

    yield browser

    browser.close()
    playwright.stop()


@pytest.fixture
def context(browser):

    context = browser.new_context()

    yield context

    context.close()


@pytest.fixture
def page(context):

    page = context.new_page()

    yield page

    page.close()
    
    
