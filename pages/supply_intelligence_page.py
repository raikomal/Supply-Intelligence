# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# class SupplyIntelligencePage:
#
#     HEADER = (By.XPATH, "//h1")
#     FILTER_SECTION = (By.XPATH, "//div[contains(@class,'filter')]")
#     CHART_SECTION = (By.XPATH, "//canvas | //svg")
#     TABLE_SECTION = (By.XPATH, "//table")
#
#     def __init__(self, driver):
#         self.driver = driver
#         self.wait = WebDriverWait(driver, 20)
#
#     def validate_header(self):
#         header = self.wait.until(EC.visibility_of_element_located(self.HEADER))
#         return header.text
#
#     def validate_filters(self):
#         return self.wait.until(
#             EC.visibility_of_element_located(self.FILTER_SECTION)
#         ).is_displayed()
#
#     def validate_charts(self):
#         return self.wait.until(
#             EC.visibility_of_element_located(self.CHART_SECTION)
#         ).is_displayed()
#
#     def validate_table(self):
#         return self.wait.until(
#             EC.visibility_of_element_located(self.TABLE_SECTION)
#         ).is_displayed()
