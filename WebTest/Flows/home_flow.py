from enum import Enum

from WebTest.Flows.base_flows import BaseFlows
from WebTest.PageObject.home_pages import HomePage
from WebTest.PageObject.login_page import LoginPage
from project_enviorment import GetData


class SearchFlow(BaseFlows):
    class SortBy(Enum):
        HIGH_TO_LOW = "HighToLow"
        LOW_TO_HIGH = "LowToHigh"      

    def __init__(self, page):
        super().__init__(page)
        self.home_page = HomePage(page)

    async def search_by_quary_flow(self, quary, sort_enum:
        SortBy=SortBy.LOW_TO_HIGH,  to_sort=True) -> int:
        await self.home_page.enter_search_query(quary)
        await self.home_page.click_on_search_button()
        if to_sort:
            await self.home_page.click_on_sort_by_elemnt()
            if sort_enum == self.SortBy.LOW_TO_HIGH:
                await self.home_page.click_on_sort_by_low_to_high()
            elif sort_enum == self.SortBy.HIGH_TO_LOW:
                await self.home_page.click_on_sort_by_high_to_low()
 
        products_count = await self.home_page.get_products_count()
        return products_count

    
    async def buy_product_cahckout_flow(self):
        await self.home_page.add_product_to_cart()
        await self.home_page.navigate_to_cart()
        await self.home_page.click_on_terms_of_service()
        await self.home_page.click_on_checkout_button()
        return self
    



