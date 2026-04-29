from WebTest.Flows.base_flows import BaseFlows
from WebTest.PageObject.login_page import LoginPage
from project_enviorment import GetData


class LoginFlow(BaseFlows):

    def __init__(self, page):
        super().__init__(page)
        self.login_page = LoginPage(page)

    async def open_page(self, navigate_to_logon_screen=True, url=None):
        if navigate_to_logon_screen and url is not None:
            await self.page.goto(url)
        return self

    async def do_valid_login(self, email, password):
        await self.login_page.enter_email(email)
        await self.login_page.enter_password(password)
        await self.login_page.click_on_submit_button()
        return self

    async def is_home_page_open(self):
        return await self.login_page.is_home_page_displayed()

    async def do_valid_register(self,email, password,
     first_name="Benny", last_name="Test"):
        await self.login_page.click_on_register_nav_button()
        await self.login_page.enter_first_name(first_name)
        await self.login_page.enter_last_name(last_name)
        await self.login_page.enter_register_email(email)
        await self.login_page.enter_register_password(password, password)
        await self.login_page.click_on_register_submit()
        return self

    async def login_with_system_user(self):
        self.url = GetData.loaded_data[GetData.VarData.WebUrl]
        self.web_user_name = GetData.loaded_data[GetData.VarData.WebUserName]
        self.web_password = GetData.loaded_data[GetData.VarData.WebPassword]
        await self.open_page(True, url=self.url)
        await self.do_valid_login(self.web_user_name, self.web_password)
        return self
        
        # driver = webdriver.Chrome()  # Or any other browser
# login_flow = LoginFlow(driver)
# login_flow.open_page(True, "http://example.com/login").do_valid_login("email@example.com", "password")
# print(login_flow.is_home_page_open())
