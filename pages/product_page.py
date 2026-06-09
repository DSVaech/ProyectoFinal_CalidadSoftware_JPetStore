from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART = (By.LINK_TEXT, "Add to Cart")

    def open_first_item(self) -> None:
        self.click((By.XPATH, "//div[@id='Catalog']//a[contains(@href, 'viewItem')][1]"))

    def add_first_available_item_to_cart(self) -> None:
        self.click((By.XPATH, "//a[contains(@href, 'addItemToCart') and normalize-space(.)='Add to Cart'][1]"))

    def add_current_item_to_cart(self) -> None:
        self.click(self.ADD_TO_CART)

    def has_item_detail(self) -> bool:
        text = self.page_text()
        has_price = "$" in text or "List Price" in text or "16.50" in text
        return has_price or self.element_exists(self.ADD_TO_CART)
