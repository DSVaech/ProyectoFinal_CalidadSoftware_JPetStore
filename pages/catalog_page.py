from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CatalogPage(BasePage):
    CATEGORY_IDS = {
        "Fish": "FISH",
        "Dogs": "DOGS",
        "Cats": "CATS",
        "Reptiles": "REPTILES",
        "Birds": "BIRDS",
    }

    CATALOG = (By.ID, "Catalog")
    SEARCH_INPUT = (By.NAME, "keyword")
    SEARCH_BUTTON = (By.NAME, "searchProducts")
    SIGN_IN_LINK = (By.LINK_TEXT, "Sign In")
    SIGN_OUT_LINK = (By.LINK_TEXT, "Sign Out")
    MY_ACCOUNT_LINK = (By.LINK_TEXT, "My Account")

    def open_catalog(self) -> None:
        self.open(self.base_url)

    def go_to_sign_in(self) -> None:
        self.click(self.SIGN_IN_LINK)

    def go_to_cart(self) -> None:
        self.click((By.XPATH, "//a[contains(@href, 'Cart.action') and contains(@href, 'viewCart')]"))

    def sign_out(self) -> None:
        self.click(self.SIGN_OUT_LINK)

    def is_logged_in(self) -> bool:
        return self.element_exists(self.SIGN_OUT_LINK) or self.element_exists(self.MY_ACCOUNT_LINK)

    def is_logged_out(self) -> bool:
        return self.element_exists(self.SIGN_IN_LINK)

    def visible_categories(self) -> list[str]:
        html = self.driver.page_source
        visible = []
        for name, category_id in self.CATEGORY_IDS.items():
            if f"categoryId={category_id}" in html:
                visible.append(name)
        return visible

    def has_expected_categories(self) -> bool:
        return set(self.visible_categories()) == set(self.CATEGORY_IDS.keys())

    def search(self, keyword: str) -> None:
        self.type_text(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BUTTON)

    def open_category(self, category_id: str = "FISH") -> None:
        self.click((By.XPATH, f"//a[contains(@href, 'categoryId={category_id}')][1]"))

    def open_product(self, product_id: str = "FI-SW-01") -> None:
        self.click((By.XPATH, f"//a[contains(normalize-space(.), '{product_id}') or contains(@href, 'productId={product_id}')]"))

    def product_rows_count(self) -> int:
        return len(self.driver.find_elements(By.XPATH, "//div[@id='Catalog']//table//tr[td]"))

    def has_product(self, product_id: str) -> bool:
        return self.element_exists((By.XPATH, f"//div[@id='Catalog']//a[contains(normalize-space(.), '{product_id}')]"))
