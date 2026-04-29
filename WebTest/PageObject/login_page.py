from WebTest.PageObject.base_pages import BasePages


class LoginPage(BasePages):

    def __init__(self, page):
        super().__init__(page)

        self.m_user_name_input_field = "//input[@id='Email']"
        self.m_password_input_field = "//input[@id='Password']"
        self.m_submit_button = "//input[@value='Log in']"
        self.m_home_page_logo_by = "//img[@alt='Tricentis Demo Web Shop']"

        #register page elements
        self.m_register_button = "//a[normalize-space()='Register']"
        self.m_first_name_input_field = "//input[@id='FirstName']"
        self.m_last_name_input_field = "//input[@id='LastName']"
        self.m_email_input_field = "//input[@id='Email']"
        self.m_password_input_field = "//input[@id='Password']"
        self.m_confirm_password_input_field = "//input[@id='ConfirmPassword']"
        self.m_register_submit_button = "//input[@id='register-button']"

# login page functions
    def enter_email(self, email):
        self.fill_text(self.m_user_name_input_field, email)
        return self

    def enter_password(self, password):
        self.fill_text(self.m_password_input_field, password)
        return self

    def click_on_submit_button(self):
        self.click(self.m_submit_button)
        return self

    def is_home_page_displayed(self):
        self.is_element_found(self.m_home_page_logo_by)
        return True

#Register page functions
    def click_on_register_nav_button(self):
        self.click(self.m_register_button)
        return self
    
    def enter_first_name(self, first_name):
        self.fill_text(self.m_first_name_input_field, first_name)
        return self

    def enter_last_name(self, last_name):
        self.fill_text(self.m_last_name_input_field, last_name)
        return self

    def enter_register_email(self, email):
        self.fill_text(self.m_email_input_field, email)
        return self

    def enter_register_password(self, password, confirm_password):
        self.fill_text(self.m_password_input_field, password)
        self.fill_text(self.m_confirm_password_input_field, confirm_password)
        return self

    def click_on_register_submit(self):
        self.click(self.m_register_submit_button)
        return self