from pathlib import Path
from typing import Iterable

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Metodos comunes para todas las paginas del sitio JPetStore."""

    def __init__(self, driver: WebDriver, base_url: str, timeout: int = 12) -> None:
        self.driver = driver
        self.base_url = base_url
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str | None = None) -> None:
        self.driver.get(url or self.base_url)
        self.wait_for_page_ready()

    def wait_for_page_ready(self) -> None:
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

    def find(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_all(self, locator: tuple[str, str]) -> list[WebElement]:
        self.wait.until(EC.presence_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def visible(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    def clickable(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator: tuple[str, str]) -> None:
        self.clickable(locator).click()
        self.wait_for_page_ready()

    def type_text(self, locator: tuple[str, str], text: str) -> None:
        element = self.visible(locator)
        element.clear()
        element.send_keys(text)

    def text_is_present(self, expected_text: str) -> bool:
        try:
            self.wait.until(EC.text_to_be_present_in_element((By.TAG_NAME, "body"), expected_text))
            return True
        except TimeoutException:
            return False

    def any_text_present(self, expected_texts: Iterable[str]) -> bool:
        body = self.visible((By.TAG_NAME, "body")).text
        return any(text in body for text in expected_texts)

    def element_exists(self, locator: tuple[str, str]) -> bool:
        return len(self.driver.find_elements(*locator)) > 0

    def page_text(self) -> str:
        return self.visible((By.TAG_NAME, "body")).text

    def take_screenshot(self, name: str, folder: str = "evidencias/screenshots") -> Path:
        Path(folder).mkdir(parents=True, exist_ok=True)
        safe_name = "".join(char if char.isalnum() or char in ("-", "_") else "_" for char in name)
        path = Path(folder) / f"{safe_name}.png"
        self.driver.save_screenshot(str(path))
        return path

    def click_link_by_text(self, text: str) -> None:
        self.click((By.LINK_TEXT, text))

    def click_link_containing_href(self, href_part: str) -> None:
        self.click((By.XPATH, f"//a[contains(@href, '{href_part}')]"))
