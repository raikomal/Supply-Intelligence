from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    USERNAME = (By.XPATH, "//input[@type='text' or @type='email']")
    PASSWORD = (By.XPATH, "//input[@type='password']")
    LOGIN_BTN = (By.XPATH, "//button[normalize-space()='LOGIN']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def login(self, username="user@gmail.com", password="12345"):

        # Username
        username_el = self.wait.until(
            EC.presence_of_element_located(self.USERNAME)
        )
        username_el.clear()
        username_el.send_keys(username)

        # Password
        password_el = self.wait.until(
            EC.presence_of_element_located(self.PASSWORD)
        )
        password_el.clear()
        password_el.send_keys(password)

        # Login button (React-safe click)
        login_btn = self.wait.until(
            EC.visibility_of_element_located(self.LOGIN_BTN)
        )
        self.driver.execute_script("arguments[0].click();", login_btn)
