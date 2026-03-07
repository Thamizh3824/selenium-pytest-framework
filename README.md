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


## Automated Test Scenarios

The framework automates several key UI test scenarios:

- Valid Login Verification
- Invalid Login Validation
- Empty Field Validation
- Dashboard UI Element Verification
- Navigation Flow Testing
- Add Product to Cart Validation

## ▶️ How to Run Tests:
```bash
    pip install -r requirements.txt
    pytest
