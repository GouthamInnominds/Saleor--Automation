# Saleor Automation Framework

Comprehensive Python + `pytest` + `Playwright` automation framework for Saleor (API, Integration, UI, and E2E) with **Allure** reporting and **GitHub Actions** CI.

## Folder Structure

- `api/` — Reusable GraphQL/HTTP clients (`graphql_client.py`)
- `config/` — Environment & Playwright settings (`settings.py`)
- `pages/` — Playwright Page Object Model (`base_page.py`, `dashboard_login_page.py`)
- `utils/` — Logging and Faker test data helpers (`logger.py`, `data_factory.py`)
- `tests/` — Test suites separated by layer (`api/`, `integration/`, `ui/`, `e2e/`)
- `.github/workflows/` — CI pipeline (`automation.yml`)

## Quick Start

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
Copy-Item .env.example .env
```

## Running Tests

```powershell
pytest                  # Run all tests
pytest -m api           # Run API tests only
pytest -m ui            # Run UI tests only
pytest -m smoke         # Run smoke suite
```

## Allure Report

```powershell
allure serve reports/allure-results
```
