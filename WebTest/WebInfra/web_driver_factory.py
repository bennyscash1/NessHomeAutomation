from playwright.async_api import Browser, Page, Playwright, async_playwright

class WebDriverFactory:
    @staticmethod
    async def create_driver() -> tuple[Playwright, Browser, Page]:
        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.set_viewport_size({"width": 1920, "height": 1080})
        return playwright, browser, page

    @staticmethod
    async def close_driver(playwright: Playwright, browser: Browser) -> None:
        await browser.close()
        await playwright.stop()

