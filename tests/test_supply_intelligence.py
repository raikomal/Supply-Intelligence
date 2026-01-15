import pytest
from pages.login_page import LoginPage
from pages.slider_page import SliderPage


@pytest.mark.e2e
def test_supply_intelligence_flow(driver):

    # LOGIN
    LoginPage(driver).login()

    # SLIDER FLOW + HOVER
    SliderPage(driver).hover_supply_intelligence_card()
