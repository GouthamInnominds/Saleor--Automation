from playwright.sync_api import Page

from config.settings import settings


class BasePage:
    """Base Page Object with common Playwright helpers."""

    def __init__(self, page: Page):
        self.page = page
        self.page.set_default_timeout(settings.DEFAULT_TIMEOUT_MS)

    def navigate(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded")

    def get_title(self) -> str:
        return self.page.title()

    def is_visible(self, selector: str) -> bool:
        return self.page.locator(selector).is_visible()
