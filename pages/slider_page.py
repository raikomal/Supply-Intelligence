from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time


class SliderPage:

    DEMAND_BTN = (By.XPATH, "//button[normalize-space()='Demand Insights']")
    CAPACITY_BTN = (By.XPATH, "//button[normalize-space()='Capacity Insights']")
    SUPPLY_BTN = (By.XPATH, "//button[normalize-space()='Supply Insights']")

    SUPPLY_INTELLIGENCE_CARD = (
        By.XPATH, "//img[@alt='Supply Intelligence']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def _click_slider_button(self, locator):
        btn = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.execute_script("arguments[0].click();", btn)
        time.sleep(1)  # React state settle

    def navigate_to_supply_insights(self):
        """
        Demand → Capacity → Supply
        """
        self._click_slider_button(self.DEMAND_BTN)
        self._click_slider_button(self.CAPACITY_BTN)
        self._click_slider_button(self.SUPPLY_BTN)

        time.sleep(2)  # allow cards to render

    def hover_supply_intelligence_card(self):
        """
        Hover Supply Intelligence card inside Supply Insights
        """

        # Ensure Supply Insights loaded
        self.navigate_to_supply_insights()

        card = self.wait.until(
            EC.presence_of_element_located(self.SUPPLY_INTELLIGENCE_CARD)
        )

        # Scroll into view
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", card
        )
        time.sleep(1)

        # Hover (VERY IMPORTANT for React cards)
        ActionChains(self.driver).move_to_element(card).pause(1).perform()

        print("✅ Hovered on Supply Intelligence card")
