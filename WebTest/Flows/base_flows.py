from playwright.async_api import Page

from WebTest.PageObject.base_pages import BasePages


# Assuming BaseTest is defined somewhere within your project

class BaseFlows:
    def __init__(self, page):
        self.page = page

        self.base_pages = BasePages(page)

    def get_current_url(self):
        return self.page.url

    async def navigate_to_url(self, url):
        await self.page.goto(url)

