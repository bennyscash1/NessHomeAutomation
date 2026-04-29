import os
import sys

import pytest

from Infra.common_function import generate_random_gmail_email, generate_random_number
import project_enviorment.GetData as GetData
from WebTest.Flows.login_flow import LoginFlow
from project_enviorment.GetData import VarData

current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.abspath(os.path.join(current_dir, "..", "..", ".."))
sys.path.append(root_dir)

class TestRegisterWeb:
    def setup_method(self):
        self.url = GetData.loaded_data[VarData.WebUrl]
        self.email = generate_random_gmail_email()
        self.password = "Qw762031!"

    @pytest.mark.webtest
    @pytest.mark.asyncio
    async def test_web_register(self, page):
        login_flow = LoginFlow(page)
        await login_flow.open_page(True, url=self.url)

        await login_flow.do_valid_register(email=self.email, password=self.password)

        assert await login_flow.is_home_page_open()
