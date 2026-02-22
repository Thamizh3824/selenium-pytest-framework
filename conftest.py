import pytest
import platform
from selenium import webdriver
from datetime import datetime


# ----------------------------
# PyTest HTML Metadata Hook
# ----------------------------
def pytest_metadata(metadata):
    metadata["Browser"] = "Chrome"
    metadata["Platform"] = platform.system()
    metadata["Executed By"] = "Thamizharasan"
    metadata["Test Start Time"] = datetime.now().strftime("%d-%m-%Y %H:%M:%S")


# ----------------------------
# WebDriver Fixture
# ----------------------------
@pytest.fixture
def driver(request):
    driver = webdriver.Chrome()
    driver.maximize_window()

    # Add browser version once driver is available
    if hasattr(request.config, "_metadata"):
        request.config._metadata["Browser Version"] = driver.capabilities.get(
            "browserVersion", "Unknown"
        )

    yield driver

    driver.quit()