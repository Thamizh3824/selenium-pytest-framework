from selenium.webdriver.common.by import By
from utils.base_driver import BaseDriver

class LoginPage(BaseDriver):

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")


    def login(self, user, pwd):
        self.send_keys(self.USERNAME, user)
        self.send_keys(self.PASSWORD, pwd)
        self.click(self.LOGIN_BTN)