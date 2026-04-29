from WebTest.PageObject.base_pages import BasePages


class HomePage(BasePages):

    def __init__(self, page):
        super().__init__(page)

        self.m_search_input_field = "//input[@id='small-searchterms']"
        self.m_search_button = "//input[@value='Search']"

        #Sorting elements
        self.m_sort_by_elemnt = "//select[@id='products-orderby']"


        self.m_sort_price_low_high = "https://demowebshop.tricentis.com/search?q=computer&orderby=10"
        self.m_sort_price_high_low = "https://demowebshop.tricentis.com/search?q=computer&orderby=11"
        self.m_sort_created_on = "//select[@id='products-orderby']/option[contains(@value, 'orderby=15')]"

        self.m_product_items = "//div[@class='product-grid']"
        self.m_count_items = "//div[@class='item-box']"
        self.m_add_to_cart_button = "//input[@value='Add to cart']"

        self.navigation_to_cart = "//span[normalize-space()='Shopping cart']"
        self.checkout_button = "//button[@id='checkout']"
        self.terms_of_service = "//input[@id='termsofservice']"
    async def enter_search_query(self, query):
        await self.fill_text(self.m_search_input_field, query)
        return self
    async def click_on_search_button(self):
        await self.click(self.m_search_button)
        return self

    async def click_on_sort_by_elemnt(self):
        await self.click(self.m_sort_by_elemnt)
        return self
    async def click_on_sort_by_low_to_high(self):
        await self.page.select_option(self.m_sort_by_elemnt, value=self.m_sort_price_low_high)
        return self
    async def click_on_sort_by_high_to_low(self):
        await self.page.select_option(self.m_sort_by_elemnt, value=self.m_sort_price_high_low)
        return self

    #result list functions
    async def get_products_count(self) -> int:
        await self.wait_for_element_visibility(self.m_product_items)
        products = self.page.locator(self.m_count_items)      
        return await products.count()

#add to cart functions
    async def add_product_to_cart(self):
        await self.click(self.m_add_to_cart_button)
        return self

    async def navigate_to_cart(self):
        await self.click(self.navigation_to_cart)
        return self
    async def click_on_terms_of_service(self):
        await self.click(self.terms_of_service)
        return self
    async def click_on_checkout_button(self):
        await self.click(self.checkout_button)
        return self
