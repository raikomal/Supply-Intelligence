import pytest
from pages.login_page import LoginPage
from pages.slider_page import SliderPage
from pages.supply_insights_page import SupplyInsightsPage
from pages.supply_intelligence_page import SupplyIntelligencePage
from utils.ui_report_writer import start_supply_report, write_supply_report


@pytest.mark.e2e
def test_supply_intelligence_flow(driver):

    start_supply_report()

    # LOGIN
    LoginPage(driver).login()
    write_supply_report("Login", "PASS")

    # SLIDER
    SliderPage(driver).open_micro_apps()
    write_supply_report("Slider Navigation", "PASS")

    # SUPPLY INSIGHTS
    supply = SupplyInsightsPage(driver)
    supply.open_supply_insights()
    write_supply_report("Open Supply Insights", "PASS")

    # SUPPLY INTELLIGENCE CARD
    supply.hover_and_open_supply_intelligence()
    write_supply_report("Open Supply Intelligence", "PASS")

    # VALIDATIONS
    intelligence = SupplyIntelligencePage(driver)

    header = intelligence.validate_header()
    write_supply_report("Header Validation", "PASS", header)

    assert intelligence.validate_filters()
    write_supply_report("Filter Section", "PASS")

    assert intelligence.validate_charts()
    write_supply_report("Chart Section", "PASS")

    assert intelligence.validate_table()
    write_supply_report("Table Section", "PASS")
