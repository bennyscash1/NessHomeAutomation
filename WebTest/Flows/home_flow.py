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

    def search_by_quary_flow(self, quary, sort_enum: "SearchFlow.SortBy")-> int:
        self.home_page \
            .enter_search_query(quary) \
            .click_on_search_button()

        self.home_page.click_on_sort_by_elemnt()
        if sort_enum == self.SortBy.LOW_TO_HIGH:
            self.home_page.click_on_sort_by_low_to_high()
        elif sort_enum == self.SortBy.HIGH_TO_LOW:
            self.home_page.click_on_sort_by_high_to_low()
       
        else:
            raise ValueError(f"Unsupported sort enum: {sort_enum}")
        products_count = self.home_page.get_products_count()
        return products_count
    
    



