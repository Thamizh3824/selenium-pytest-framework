# Selenium PyTest Automation Framework

This project is a Selenium automation framework built using **PyTest** and **Page Object Model (POM)**.

## 🔧 Tech Stack:
- Python
- Selenium WebDriver
- PyTest
- PyTest HTML Reports

## 📁 Framework Structure:
- `pages/` – Page Object classes
- `tests/` – Test cases
- `utils/` – Common reusable utilities
- `conftest.py` – Fixtures and hooks
- `pytest.ini` – PyTest configuration

## 🚀 Features:
- Page Object Model design
- Explicit waits for stability
- HTML report generation
- Browser & execution metadata in reports
- Clean test structure


🌐 Test Application:
https://www.saucedemo.com/


👤 Author:
Thamizharasan T


## Automated Test Scenarios:
The framework automates several key UI test scenarios on https://www.saucedemo.com/:

1. Valid Login Verification
   - Verify that a user can log in with valid credentials.
   - Expected Result: User is redirected to the product dashboard.

2. Invalid Login Validation
   - Verify that login fails when incorrect credentials are entered.
   - Expected Result: Error message "Username and password do not match" is displayed.

3. Empty Field Validation
   - Verify that validation messages appear when login fields are left empty.
   - Expected Result: Appropriate validation message is displayed.

4. Dashboard UI Element Verification
   - Verify that key UI elements such as product list, menu button, and cart icon are visible after login.
   - Expected Result: All required elements are displayed correctly.

5. Navigation Flow Testing
   - Verify that users can navigate between pages such as inventory page and cart page.
   - Expected Result: Correct page loads without errors.

6. Add Product to Cart Validation
   - Verify that a product can be successfully added to the shopping cart.
   - Expected Result: Cart badge updates and product appears in the cart page.

7. Logout Validation
   - Verify that users can log out successfully from the application.
   - Expected Result: User is redirected to the login page.

   
## ▶️ How to Run Tests:
```bash
    pip install -r requirements.txt
    pytest
