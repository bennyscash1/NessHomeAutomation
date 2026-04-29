import pytest

from WebTest.WebInfra.web_driver_factory import WebDriverFactory


@pytest.fixture
def page():
    """
    Provide a Playwright page instance for WebTest tests and ensure
    the browser is closed after each test.
    """
    factory = WebDriverFactory()
    try:
        yield factory.get_page()
    finally:
        factory.close_browser()

