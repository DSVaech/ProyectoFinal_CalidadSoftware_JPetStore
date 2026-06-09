from selenium.webdriver.common.by import By

from pages.catalog_page import CatalogPage


class SearchPage(CatalogPage):
    def results_count(self) -> int:
        return len(self.driver.find_elements(By.XPATH, "//div[@id='Catalog']//table//tr[td]"))

    def has_related_results(self, keyword: str = "fish") -> bool:
        text = self.page_text().lower()
        return self.results_count() > 0 and keyword.lower() in text
