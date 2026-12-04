import allure
import pytest

from api.graphql_client import SaleorGraphQLClient
from config.settings import settings


@pytest.fixture(scope="session")
def api_client() -> SaleorGraphQLClient:
    """Unauthenticated GraphQL client for public queries."""
    client = SaleorGraphQLClient(base_url=settings.SALEOR_API_URL)
    yield client
    client.close()


@pytest.fixture(scope="session")
def admin_api_client() -> SaleorGraphQLClient:
    """Authenticated GraphQL client using admin credentials."""
    client = SaleorGraphQLClient(base_url=settings.SALEOR_API_URL)
    client.authenticate(settings.SALEOR_ADMIN_EMAIL, settings.SALEOR_ADMIN_PASSWORD)
    yield client
    client.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach Playwright screenshot to Allure report on UI/E2E test failure."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page is not None:
            allure.attach(
                page.screenshot(full_page=True),
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
