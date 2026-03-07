from selenium.webdriver.common.by import By
from utils.base_driver import BaseDriver

class LoginPage(BaseDriver):

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR_MSG = (By.CSS_SELECTOR, "h3[data-test='error']")


    def login(self, user, pwd):
        self.send_keys(self.USERNAME, user)
        self.send_keys(self.PASSWORD, pwd)
        self.click(self.LOGIN_BTN)

    def get_error_message(self):
        return self.wait_for_element_visible(self.ERROR_MSG).text
    