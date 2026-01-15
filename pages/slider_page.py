from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SliderPage:

    MICRO_APPS_ICON = (By.XPATH, "//div[contains(@class,'micro-apps')] | //span[text()='Micro-Apps']")
    HITACHI_TOWER_TRACK = (By.XPATH, "//span[contains(text(),'Hitachi Tower Track')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_micro_apps(self):
        """
        Opens Micro-Apps slider and lands on Hitachi Tower Track
        """
        self.wait.until(
            EC.element_to_be_clickable(self.MICRO_APPS_ICON)
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(self.HITACHI_TOWER_TRACK)
        )
