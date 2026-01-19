import pytest
from pages.login_page import LoginPage
from pages.slider_page import SliderPage
from pages.supply_intelligence_page import SupplyIntelligencePage
import time


@pytest.mark.e2e
def test_supply_intelligence_alerts_flow(driver):

    LoginPage(driver).login()

    SliderPage(driver).open_supply_intelligence()

    # STOP HERE — nothing else
    time.sleep(3)

    supply_page = SupplyIntelligencePage(driver)
    supply_page.hover_alert_icons()