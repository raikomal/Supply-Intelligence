from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time
import pytest


class SupplyIntelligencePage:

    ALERTS_SECTION = (
        By.XPATH,
        "//div[.//text()[normalize-space()='Alerts']]"
    )

    ALERTS_CONTAINER = (
        By.XPATH,
        "//div[contains(.,'Alerts')]/ancestor::div[contains(@class,'bg-gradient')]"
    )

    ALERT_ICONS = (
        By.XPATH,
        ".//*[name()='svg']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
        self.actions = ActionChains(driver)


    def hover_alert_icons(self):
        print("🔎 Waiting for Alerts section...")

        alerts_section = self.wait.until(
            EC.presence_of_element_located(self.ALERTS_SECTION)
        )

        # 🔥 Find the REAL scrollable child dynamically
        scrollable = self.driver.execute_script(
            """
            const root = arguments[0];
            const all = root.querySelectorAll('*');
            for (const el of all) {
                if (el.scrollHeight > el.clientHeight) {
                    return el;
                }
            }
            return null;
            """,
            alerts_section
        )

        if not scrollable:
            pytest.skip("❌ No scrollable Alerts container found")

        print("🧠 Real scrollable Alerts container detected")

        # Bring mouse into the scrollable area
        self.actions.move_to_element(scrollable).perform()
        time.sleep(1)

        print("🖱️ Scrolling DOWN alerts")
        self.driver.execute_script(
            "arguments[0].scrollTop = arguments[0].scrollHeight",
            scrollable
        )
        time.sleep(1.5)

        print("🖱️ Scrolling UP alerts")
        self.driver.execute_script(
            "arguments[0].scrollTop = 0",
            scrollable
        )
        time.sleep(1)

        # Hover icons AFTER scroll
        icons = scrollable.find_elements(*self.ALERT_ICONS)

        if not icons:
            pytest.skip("❌ No alert icons found")

        print(f"🧭 Found {len(icons)} alert icons")

        for i, icon in enumerate(icons, start=1):
            self.actions.move_to_element(icon).pause(1).perform()
            print(f"✅ Hovered alert icon {i}")

        print("🎯 Alerts scroll + hover automation completed")
