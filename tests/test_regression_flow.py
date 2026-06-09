import pytest

from pages.cart_page import CartPage
from pages.catalog_page import CatalogPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.search_page import SearchPage


@pytest.mark.regression
def test_flujo_de_regresion_completo(driver, base_url, timeout, credentials):
    catalog = CatalogPage(driver, base_url, timeout)
    catalog.open_catalog()
    assert catalog.has_expected_categories()
    catalog.take_screenshot("REG-01_catalogo")

    catalog.go_to_sign_in()
    LoginPage(driver, base_url, timeout).login(credentials["username"], credentials["password"])
    assert catalog.is_logged_in()
    catalog.take_screenshot("REG-02_login")

    search = SearchPage(driver, base_url, timeout)
    search.search("fish")
    assert search.has_related_results("fish")
    search.take_screenshot("REG-03_busqueda")

    catalog.open_category("FISH")
    assert catalog.has_product("FI-SW-01")
    catalog.take_screenshot("REG-04_categoria_fish")

    catalog.open_product("FI-SW-01")
    product = ProductPage(driver, base_url, timeout)
    product.open_first_item()
    assert product.has_item_detail()
    product.take_screenshot("REG-05_detalle_item")

    product.add_current_item_to_cart()
    cart = CartPage(driver, base_url, timeout)
    assert cart.has_item("EST-1")
    assert cart.has_cart_details()
    cart.take_screenshot("REG-06_carrito")

    cart.update_quantity(2, "EST-1")
    assert cart.quantity_for("EST-1") == "2"
    cart.take_screenshot("REG-07_cantidad_actualizada")

    cart.remove_item("EST-1")
    assert cart.is_empty()
    cart.take_screenshot("REG-08_item_eliminado")

    catalog.sign_out()
    assert catalog.is_logged_out()
    catalog.take_screenshot("REG-09_logout")
