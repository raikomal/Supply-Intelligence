from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class SliderPage:

    SUPPLY_INSIGHTS_BTN = (
        By.XPATH,
        "//button[normalize-space()='Supply Insights']"
    )

    SUPPLY_INTELLIGENCE_CARD = (
        By.XPATH,
        "//img[@alt='Supply Intelligence']/ancestor::div[contains(@class,'cursor-pointer')]"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_supply_intelligence(self):
        # STEP 1 — Click Supply Insights
        insights = self.wait.until(
            EC.element_to_be_clickable(self.SUPPLY_INSIGHTS_BTN)
        )
        self.driver.execute_script("arguments[0].click();", insights)
        print("✅ Clicked Supply Insights")

        # Small wait for cards to mount
        time.sleep(2)

        # STEP 2 — Click Supply Intelligence card
        card = self.wait.until(
            EC.presence_of_element_located(self.SUPPLY_INTELLIGENCE_CARD)
        )
        self.driver.execute_script("arguments[0].click();", card)
        print("✅ Clicked Supply Intelligence card")

        # STEP 3 — HARD STOP (NO MORE WAITS)
        time.sleep(3)
        print("✅ Supply Intelligence navigation attempt completed")
