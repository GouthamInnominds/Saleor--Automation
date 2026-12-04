from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Centralized framework configuration loaded from environment / .env."""

    ENV: str = "local"
    SALEOR_API_URL: str = "http://localhost:8000/graphql/"
    SALEOR_DASHBOARD_URL: str = "http://localhost:9000/"
    SALEOR_STOREFRONT_URL: str = "http://localhost:3000/"

    SALEOR_ADMIN_EMAIL: str = "admin@example.com"
    SALEOR_ADMIN_PASSWORD: str = "admin"
    SALEOR_CUSTOMER_EMAIL: str = "customer@example.com"
    SALEOR_CUSTOMER_PASSWORD: str = "password123"
    SALEOR_APP_TOKEN: str = ""

    HEADLESS: bool = True
    BROWSER: str = "chromium"
    DEFAULT_TIMEOUT_MS: int = 15000

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
