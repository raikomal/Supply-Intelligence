# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# class SupplyInsightsPage:
#
#     SUPPLY_INSIGHTS_TAB = (By.XPATH, "//span[text()='Supply Insights']")
#     SUPPLY_INTELLIGENCE_CARD = (By.XPATH, "//div[contains(.,'Supply Intelligence')]")
#
#     def __init__(self, driver):
#         self.driver = driver
#         self.wait = WebDriverWait(driver, 20)
#
#     def open_supply_insights(self):
#         self.wait.until(EC.element_to_be_clickable(self.SUPPLY_INSIGHTS_TAB)).click()
#
#     def hover_and_open_supply_intelligence(self):
#         card = self.wait.until(
#             EC.visibility_of_element_located(self.SUPPLY_INTELLIGENCE_CARD)
#         )
#         ActionChains(self.driver).move_to_element(card).pause(1).click(card).perform()
