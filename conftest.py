import os
import re
import subprocess
import tempfile
from datetime import datetime
from pathlib import Path

import pytest
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager


load_dotenv()


def _env_bool(name: str, default: str = "false") -> bool:
    return os.getenv(name, default).strip().lower() in {"1", "true", "yes", "y"}


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", "https://petstore.octoperf.com/actions/Catalog.action")


@pytest.fixture(scope="session")
def credentials() -> dict[str, str]:
    return {
        "username": os.getenv("JPETSTORE_USERNAME", "test123"),
        "password": os.getenv("JPETSTORE_PASSWORD", "test123"),
    }


@pytest.fixture(scope="session")
def timeout() -> int:
    return int(os.getenv("DEFAULT_TIMEOUT", "12"))


@pytest.fixture
def driver(request: pytest.FixtureRequest):
    Path("evidencias/screenshots").mkdir(parents=True, exist_ok=True)
    Path("reports").mkdir(parents=True, exist_ok=True)

    browser_name = os.getenv("BROWSER", "edge").strip().lower()
    options = EdgeOptions() if browser_name == "edge" else Options()
    if _env_bool("HEADLESS"):
        options.add_argument("--headless=new")

    width = os.getenv("BROWSER_WIDTH", "1366")
    height = os.getenv("BROWSER_HEIGHT", "768")
    profile_dir = tempfile.TemporaryDirectory(prefix="jpetstore_browser_")
    options.add_argument(f"--window-size={width},{height}")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(f"--user-data-dir={profile_dir.name}")

    browser = None
    try:
        browser = _create_browser(browser_name, options)
        request.node.driver = browser

        yield browser

        status = "failed" if getattr(request.node, "rep_call", None) and request.node.rep_call.failed else "passed"
        _save_screenshot(browser, f"{request.node.name}_final_{status}")
    finally:
        if browser:
            browser.quit()
        profile_dir.cleanup()


def _save_screenshot(driver, name: str) -> Path:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = "".join(char if char.isalnum() or char in ("-", "_") else "_" for char in name)
    path = Path("evidencias/screenshots") / f"{timestamp}_{safe_name}.png"
    driver.save_screenshot(str(path))
    return path


def _create_browser(browser_name: str, options):
    if browser_name == "edge":
        edge_binary = _find_edge_binary()
        if edge_binary:
            options.binary_location = str(edge_binary)

        try:
            browser_version = _browser_version(edge_binary)
            manager_kwargs = {"version": browser_version} if browser_version else {}
            return webdriver.Edge(
                service=EdgeService(
                    EdgeChromiumDriverManager(
                        url="https://msedgedriver.microsoft.com",
                        latest_release_url="https://msedgedriver.microsoft.com/LATEST_RELEASE",
                        **manager_kwargs,
                    ).install()
                ),
                options=options,
            )
        except Exception as error:
            print(f"\nEdgeDriver con webdriver-manager no estuvo disponible: {error}")
            print("Intentando fallback con Selenium Manager para Microsoft Edge.\n")
            return webdriver.Edge(options=options)

    if browser_name == "chrome":
        chrome_binary = _find_chrome_binary()
        if chrome_binary:
            options.binary_location = str(chrome_binary)

        try:
            browser_version = _browser_version(chrome_binary)
            manager_kwargs = {"driver_version": browser_version} if browser_version else {}
            return webdriver.Chrome(
                service=Service(ChromeDriverManager(**manager_kwargs).install()),
                options=options,
            )
        except Exception as error:
            print(f"\nChromeDriver con webdriver-manager no estuvo disponible: {error}")
            print("Intentando fallback con Selenium Manager para Google Chrome.\n")
            return webdriver.Chrome(options=options)

    raise ValueError("BROWSER debe ser 'edge' o 'chrome'.")


def _find_chrome_binary() -> Path | None:
    candidates = [
        os.getenv("CHROME_BINARY", ""),
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        str(Path.home() / "AppData/Local/Google/Chrome/Application/chrome.exe"),
        str(Path(".drivers/chrome-win64/chrome.exe")),
    ]

    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return Path(candidate).resolve()
    return None


def _find_edge_binary() -> Path | None:
    candidates = [
        os.getenv("EDGE_BINARY", ""),
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        str(Path.home() / "AppData/Local/Microsoft/Edge/Application/msedge.exe"),
    ]

    for candidate in candidates:
        if candidate and Path(candidate).exists():
            return Path(candidate).resolve()
    return None


def _browser_version(chrome_binary: Path | None) -> str | None:
    if not chrome_binary:
        return None

    if chrome_binary.name.lower() == "msedge.exe":
        version = _windows_product_version(chrome_binary)
        if version:
            return version

    try:
        output = subprocess.check_output([str(chrome_binary), "--version"], text=True).strip()
    except (OSError, subprocess.SubprocessError):
        return None

    match = re.search(r"(\d+\.\d+\.\d+\.\d+)", output)
    return match.group(1) if match else None


def _windows_product_version(binary: Path) -> str | None:
    command = [
        "powershell",
        "-NoProfile",
        "-Command",
        f"(Get-Item -LiteralPath '{binary}').VersionInfo.ProductVersion",
    ]
    try:
        output = subprocess.check_output(command, text=True).strip()
    except (OSError, subprocess.SubprocessError):
        return None

    match = re.search(r"(\d+\.\d+\.\d+\.\d+)", output)
    return match.group(1) if match else None


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)

    if report.when == "call" and report.failed and hasattr(item, "driver"):
        _save_screenshot(item.driver, f"{item.name}_failure")
