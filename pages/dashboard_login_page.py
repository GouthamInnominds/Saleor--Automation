from pages.base_page import BasePage
from config.settings import settings


class DashboardLoginPage(BasePage):
    """Page Object for Saleor Dashboard login."""

    EMAIL_INPUT = "input[name='email']"
    PASSWORD_INPUT = "input[name='password']"
    SUBMIT_BUTTON = "button[type='submit']"

    def open(self) -> None:
        self.navigate(settings.SALEOR_DASHBOARD_URL)

    def login(self, email: str, password: str) -> None:
        self.page.fill(self.EMAIL_INPUT, email)
        self.page.fill(self.PASSWORD_INPUT, password)
        self.page.click(self.SUBMIT_BUTTON)
