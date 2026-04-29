import os
import sys

import pytest

import project_enviorment.GetData as GetData
from WebTest.Flows.login_flow import LoginFlow
from project_enviorment.GetData import VarData

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.abspath(os.path.join(current_dir, "..", "..", ".."))
sys.path.append(root_dir)

class TestLoginWeb:
    def setup_method(self):
        self.url = GetData.loaded_data[VarData.WebUrl]
        self.web_user_name = GetData.loaded_data[VarData.WebUserName]
        self.web_password = GetData.loaded_data[VarData.WebPassword]

    @pytest.mark.webtest
    @pytest.mark.asyncio
    async def test_login_web(self, page):
        login_flow = LoginFlow(page)

        await login_flow.open_page(True, url=self.url)
        await login_flow.do_valid_login(self.web_user_name, self.web_password)

        assert await login_flow.is_home_page_open()
