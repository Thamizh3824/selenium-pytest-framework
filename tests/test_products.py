from pages.login_page import LoginPage
from pages.products_page import ProductsPage

def test_products_page(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    products = ProductsPage(driver)

    assert products.is_products_page_displayed(), "Login failed - Products page not visible"

def test_add_product_to_cart(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    products = ProductsPage(driver)
    products.add_backpack_to_cart()

    assert products.get_cart_count() == "1" , "Product not added to cart"

def test_cart_badge_visible(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    products = ProductsPage(driver)
    products.add_backpack_to_cart()

    assert products.get_cart_count() is not None

def test_logout(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")

    products = ProductsPage(driver)
    products.logout()

    assert "saucedemo.com" in driver.current_url
    