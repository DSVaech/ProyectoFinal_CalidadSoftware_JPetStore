from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_TABLE = (By.XPATH, "//div[@id='Cart']//table")
    UPDATE_CART_BUTTON = (By.NAME, "updateCartQuantities")
    CHECKOUT_BUTTON = (By.LINK_TEXT, "Proceed to Checkout")
    EMPTY_CART_MESSAGE = (By.XPATH, "//*[contains(text(), 'Your cart is empty')]")

    def is_cart_visible(self) -> bool:
        return self.element_exists(self.CART_TABLE)

    def has_item(self, item_id: str = "EST-1") -> bool:
        return self.element_exists((By.XPATH, f"//div[@id='Cart']//td[contains(normalize-space(.), '{item_id}')]"))

    def has_cart_details(self) -> bool:
        text = self.page_text()
        return all(label in text for label in ["Item ID", "Quantity", "Total Cost"]) and self.is_cart_visible()

    def update_quantity(self, quantity: int, item_id: str = "EST-1") -> None:
        field = self.visible((By.XPATH, f"//tr[td[contains(normalize-space(.), '{item_id}')]]//input[@name]"))
        field.clear()
        field.send_keys(str(quantity))
        self.click(self.UPDATE_CART_BUTTON)

    def quantity_for(self, item_id: str = "EST-1") -> str:
        field = self.visible((By.XPATH, f"//tr[td[contains(normalize-space(.), '{item_id}')]]//input[@name]"))
        return field.get_attribute("value") or ""

    def remove_item(self, item_id: str = "EST-1") -> None:
        self.click((By.XPATH, f"//tr[td[contains(normalize-space(.), '{item_id}')]]//a[normalize-space(.)='Remove']"))

    def is_empty(self) -> bool:
        return self.element_exists(self.EMPTY_CART_MESSAGE) or not self.has_item()
