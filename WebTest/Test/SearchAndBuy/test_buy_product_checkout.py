import os
import sys

import pytest

from WebTest.Flows.home_flow import SearchFlow
import project_enviorment.GetData as GetData
from WebTest.Flows.login_flow import LoginFlow
from project_enviorment.GetData import VarData

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.abspath(os.path.join(current_dir, "..", "..", ".."))
sys.path.append(root_dir)

class TestSortByPrice:
    @pytest.mark.webtest
    @pytest.mark.asyncio
    async def test_sort_by_price(self, page):
        login_flow = LoginFlow(page)
        await login_flow.login_with_system_user()
        search_flow = SearchFlow(page)
        products_count = await search_flow.search_by_quary_flow(
            "laptop", to_sort=False)
        assert products_count > 0, "No products found"
        await search_flow.buy_product_cahckout_flow()