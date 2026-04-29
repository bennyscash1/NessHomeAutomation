from playwright.async_api import Page, TimeoutError as PlaywrightTimeoutError

class WeblocatoreFunction():
    DEFAULT_TIMEOUT_IN_SECONDS = 20.0
    MAX_RETRY_ATTEMPTS = 3
    RETRY_WAIT_MS = 700

    def __init__(self, page: Page):
        self.page = page

    async def is_element_found(self, selector: str) -> bool:
        timeout_ms = int(self.DEFAULT_TIMEOUT_IN_SECONDS * 1000)
        for attempt in range(1, self.MAX_RETRY_ATTEMPTS + 1):
            try:
                if await self.page.is_visible(selector, timeout=timeout_ms):
                    return True
                print(f"Element '{selector}' found in DOM but not visible (attempt {attempt}).")
            except PlaywrightTimeoutError:
                print(f"Element '{selector}' not found (attempt {attempt}).")

            if attempt < self.MAX_RETRY_ATTEMPTS:
                await self.page.wait_for_timeout(self.RETRY_WAIT_MS)

        return False


    async def wait_for_element_visibility(self, selector):
        element_visible = await self.is_element_found(selector)
        if not element_visible:
            raise AssertionError(
                f"Element {selector} search failed after {self.MAX_RETRY_ATTEMPTS} attempts"
            )

    async def click(self, selector: str):
        for attempt in range(1, self.MAX_RETRY_ATTEMPTS + 1):
            if await self.is_element_found(selector):
                await self.page.click(selector)
                return
            if attempt < self.MAX_RETRY_ATTEMPTS:
                await self.page.wait_for_timeout(self.RETRY_WAIT_MS)

        raise AssertionError(
            f"Element {selector} click failed after {self.MAX_RETRY_ATTEMPTS} attempts"
        )

    async def fill_text(self, selector: str, text):
      #  self.page.fill(selector, text)
        for attempt in range(1, self.MAX_RETRY_ATTEMPTS + 1):
            if await self.is_element_found(selector):
                await self.page.fill(selector, text)
                return
            if attempt < self.MAX_RETRY_ATTEMPTS:
                await self.page.wait_for_timeout(self.RETRY_WAIT_MS)

        raise AssertionError(
            f"Element {selector} fill failed after {self.MAX_RETRY_ATTEMPTS} attempts"
        )

    async def switch_to_frame(self, frame_selector):
        return self.page.frame(frame_selector)

    async def is_displayed(self, selector):
        try:
            await self.wait_for_element_visibility(selector)
            return await self.page.is_visible(selector)
        except PlaywrightTimeoutError:
            return False

    async def alert_ok(self):
        self.page.on("dialog", lambda dialog: dialog.accept())

    async def get_text_from_at(self, selector, attribute):
        await self.wait_for_element_visibility(selector)
        return await self.page.get_attribute(selector, attribute)

    async def GeneralScrollWeb(self, default_scroll_inch: float = 2):
        pixels_per_inch = 96
        scroll_pixels = int(default_scroll_inch * pixels_per_inch)
        await self.page.evaluate("window.scrollBy(0, arguments[0]);", scroll_pixels)
        return self

    # def mark_element(self, selector):
    #     color = "#0000FF"
    #     element_handle = self.page.query_selector(selector)
    #     if element_handle:
    #         self.page.evaluate("element => element.style.border = '3px solid ' + arguments[1]", element_handle, color)

# Example of usage
# driver = webdriver.Chrome()  # Or any other browser you're using
# base_functions = BaseFunctions(driver)
# Remember to replace 'webdriver.Chrome()' with your actual WebDriver initialization.
