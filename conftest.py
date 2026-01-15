import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

BASE_URL = "http://103.204.95.212:8084"

@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")

    # ✅ Selenium Manager (NO ChromeDriverManager)
    driver = webdriver.Chrome(options=options)

    driver.get(BASE_URL)
    yield driver
    driver.quit()
