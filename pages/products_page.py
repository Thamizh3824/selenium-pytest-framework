from selenium.webdriver.common.by import By
from utils.base_driver import BaseDriver

class ProductsPage(BaseDriver):

    PRODUCTS_TITLE = (By.CLASS_NAME, "title")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON = (By.CLASS_NAME, "shopping_cart_link")

    MENU_BTN = (By.ID, "react-burger-menu-btn")
    LOGOUT_BTN = (By.ID, "logout_sidebar_link")

    def is_products_page_displayed(self):
        return self.wait_for_element_visible(self.PRODUCTS_TITLE).is_displayed()
    
    def add_backpack_to_cart(self):
        self.click(self.ADD_BACKPACK)   

    def get_cart_count(self):
        return self.wait_for_element_visible(self.CART_BADGE).text
    
    def logout(self):
        self.click(self.MENU_BTN)
        self.click(self.LOGOUT_BTN)