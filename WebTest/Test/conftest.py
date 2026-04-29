import pytest

from WebTest.WebInfra.web_driver_factory import WebDriverFactory


@pytest.fixture
async def page():
    """
    Provide a Playwright page instance for WebTest tests and ensure
    the browser is closed after each test.
    """
    playwright, browser, page = await WebDriverFactory.create_driver()
    try:
        yield page
    finally:
        await WebDriverFactory.close_driver(playwright, browser)

