from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage


def login_with_valid_user(driver, base_url: str, timeout: int, credentials: dict[str, str]) -> CatalogPage:
    catalog = CatalogPage(driver, base_url, timeout)
    catalog.open_catalog()
    catalog.go_to_sign_in()
    LoginPage(driver, base_url, timeout).login(credentials["username"], credentials["password"])
    assert catalog.is_logged_in(), "No se encontro Sign Out o My Account despues del login."
    return catalog


def open_fish_product(driver, base_url: str, timeout: int) -> ProductPage:
    catalog = CatalogPage(driver, base_url, timeout)
    catalog.open_catalog()
    catalog.open_category("FISH")
    assert catalog.has_product("FI-SW-01"), "No se encontro el producto FI-SW-01 en la categoria Fish."
    catalog.open_product("FI-SW-01")
    return ProductPage(driver, base_url, timeout)


def add_default_item_to_cart(driver, base_url: str, timeout: int) -> CartPage:
    product = open_fish_product(driver, base_url, timeout)
    product.add_first_available_item_to_cart()
    cart = CartPage(driver, base_url, timeout)
    assert cart.has_item("EST-1"), "El item EST-1 no aparece en el carrito."
    return cart
