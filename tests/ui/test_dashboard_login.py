import allure
import pytest

from pages.dashboard_login_page import DashboardLoginPage


@allure.feature("Saleor Dashboard UI")
@pytest.mark.ui
@pytest.mark.smoke
def test_dashboard_login_page_loads(page):
    login_page = DashboardLoginPage(page)
    login_page.open()
    assert login_page.is_visible(DashboardLoginPage.EMAIL_INPUT)
