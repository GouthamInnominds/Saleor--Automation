import allure
import pytest

from config.settings import settings
from pages.dashboard_login_page import DashboardLoginPage


@allure.feature("Admin E2E Flow")
@pytest.mark.e2e
def test_admin_login_and_verify_api(page, admin_api_client):
    # API check
    res = admin_api_client.execute("query { me { email isStaff } }")
    assert res["data"]["me"]["isStaff"] is True

    # UI check
    login_page = DashboardLoginPage(page)
    login_page.open()
    login_page.login(settings.SALEOR_ADMIN_EMAIL, settings.SALEOR_ADMIN_PASSWORD)
