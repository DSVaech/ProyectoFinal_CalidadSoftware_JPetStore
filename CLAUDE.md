# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project overview

Selenium WebDriver functional/regression test suite for [JPetStore](https://petstore.octoperf.com/actions/Catalog.action), built with Python, pytest, and the Page Object Model pattern.

## Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Copy env file (optional)
cp .env.example .env

# Run all tests
pytest -v

# Run with HTML report
pytest -v --html=reports/reporte.html --self-contained-html

# Run a single test file
pytest -v tests/test_login.py

# Run a single test by name
pytest -v tests/test_cart.py::test_scrum_21_modificar_cantidad_de_item_en_carrito

# Run by marker (e.g. scrum12, scrum14, scrum5, scrum6, scrum16, scrum17, scrum19, scrum20, scrum21, scrum22, regression)
pytest -v -m regression
```

## Environment variables (`.env`)

| Variable | Default |
|---|---|
| `BASE_URL` | `https://petstore.octoperf.com/actions/Catalog.action` |
| `JPETSTORE_USERNAME` | `test123` |
| `JPETSTORE_PASSWORD` | `test123` |
| `BROWSER` | `edge` (`chrome` also supported) |
| `HEADLESS` | `false` |
| `DEFAULT_TIMEOUT` | `12` (seconds) |
| `EDGE_BINARY` / `CHROME_BINARY` | auto-detected |

## Architecture

**Page Object Model** — each page class in `pages/` inherits `BasePage` and exposes domain-level methods. Tests in `tests/` consume page objects; they never call Selenium APIs directly.

- `pages/base_page.py` — `BasePage`: all low-level Selenium helpers (`find`, `click`, `type_text`, `take_screenshot`, etc.). Every page object extends this.
- `pages/` — one file per page: `catalog_page`, `login_page`, `search_page`, `product_page`, `cart_page`, `account_page`.
- `tests/helpers.py` — shared multi-step flows reused across test files: `login_with_valid_user`, `open_fish_product`, `add_default_item_to_cart`.
- `conftest.py` — session-scoped fixtures (`base_url`, `credentials`, `timeout`) and a function-scoped `driver` fixture that creates/tears down the browser. On test failure it auto-captures a `_failure` screenshot; on completion it always captures a `_final_passed/failed` screenshot.

**Screenshots** land in `evidencias/screenshots/`; HTML reports in `reports/`.

## Conventions

- Page object methods are the only place Selenium locators and waits should live.
- Fixtures `driver`, `base_url`, `credentials`, and `timeout` are injected by pytest from `conftest.py`; never instantiate the browser inside a test.
- Use `tests/helpers.py` for multi-step setup flows shared by more than one test.
- Each test is tagged with exactly one SCRUM marker matching its user story (defined in `pytest.ini`); regression tests also carry the `regression` marker.
