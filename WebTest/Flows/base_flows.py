from playwright.sync_api import Page

from WebTest.PageObject.base_pages import BasePages


# Assuming BaseTest is defined somewhere within your project

class BaseFlows:
    def __init__(self, page):
        self.page = page

        self.base_pages = BasePages(page)

    def get_current_url(self):
        return self.page.url

    def navigate_to_url(self, url):
        self.page.goto(url)

