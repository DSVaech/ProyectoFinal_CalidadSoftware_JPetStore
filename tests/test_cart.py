import pytest

from pages.cart_page import CartPage
from tests.helpers import add_default_item_to_cart


@pytest.mark.scrum19
def test_scrum_19_anadir_producto_al_carrito(driver, base_url, timeout):
    cart = add_default_item_to_cart(driver, base_url, timeout)

    assert cart.has_item("EST-1"), "El producto agregado no aparece en el carrito."
    cart.take_screenshot("SCRUM-19_producto_en_carrito")


@pytest.mark.scrum20
def test_scrum_20_ver_contenido_del_carrito(driver, base_url, timeout):
    cart = add_default_item_to_cart(driver, base_url, timeout)

    assert cart.has_cart_details(), "El carrito no muestra producto, cantidad, precio y total."
    cart.take_screenshot("SCRUM-20_contenido_carrito")


@pytest.mark.scrum21
def test_scrum_21_modificar_cantidad_de_item_en_carrito(driver, base_url, timeout):
    cart = add_default_item_to_cart(driver, base_url, timeout)

    cart.update_quantity(2, "EST-1")

    assert cart.quantity_for("EST-1") == "2", "La cantidad del item no se actualizo a 2."
    cart.take_screenshot("SCRUM-21_cantidad_actualizada")


@pytest.mark.scrum22
def test_scrum_22_eliminar_item_del_carrito(driver, base_url, timeout):
    cart = add_default_item_to_cart(driver, base_url, timeout)

    cart.remove_item("EST-1")

    empty_cart = CartPage(driver, base_url, timeout)
    assert empty_cart.is_empty(), "El carrito no quedo vacio despues de eliminar el item."
    empty_cart.take_screenshot("SCRUM-22_carrito_vacio")
