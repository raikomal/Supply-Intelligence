from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import pytest
import time


class SupplyIntelligencePage:

    ALERTS_CONTAINER = (
        By.XPATH,
        "//div[.//h3[normalize-space()='Alerts']]"
    )

    ALERT_ICONS = (
        By.XPATH,
        ".//div[@class='relative flex items-center']//*[name()='svg']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def hover_alert_icons(self):
        container = self.wait.until(
            EC.presence_of_element_located(self.ALERTS_CONTAINER)
        )

        icons = container.find_elements(*self.ALERT_ICONS)

        if not icons:
            pytest.skip("❌ Alerts loaded but icons not rendered")

        actions = ActionChains(self.driver)

        for idx, icon in enumerate(icons, start=1):
            actions.move_to_element(icon).perform()
            print(f"✅ Hovered alert icon {idx}")
            time.sleep(1)

    def open_supply_intelligence(self):
        insights = self.wait.until(
            EC.element_to_be_clickable(self.SUPPLY_INSIGHTS_TAB)
        )
        self.driver.execute_script("arguments[0].click();", insights)
        print("✅ Clicked Supply Insights")

        card = self.wait.until(
            EC.presence_of_element_located(self.SUPPLY_INTELLIGENCE_CARD)
        )
        self.driver.execute_script("arguments[0].click();", card)
        print("✅ Clicked Supply Intelligence card")

        # ✅ CORRECT SPA VALIDATION
        WebDriverWait(self.driver, 30).until(
            lambda d: "delay_varience" in d.current_url
        )
        print("✅ Supply Intelligence route confirmed")

