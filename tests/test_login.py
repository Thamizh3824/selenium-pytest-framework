from pages.login_page import LoginPage

def test_valid_login(driver):
    driver.get("https://www.saucedemo.com/")
    login = LoginPage(driver)
    login.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url

def test_invalid_login(driver):
    driver.get("https://www.saucedemo.com/")
    login = LoginPage(driver)
    login.login("invalid_user", "invalid_password")
    error = login.get_error_message()
    assert "Username and password do not match any user in this service" in error

def test_empty_login(driver):
    driver.get("https://www.saucedemo.com/")
    login = LoginPage(driver)
    login.login("", "")
    error = login.get_error_message()
    assert "Username is required" in error

