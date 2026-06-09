import pytest

from pages.product_page import ProductPage
from tests.helpers import open_fish_product


@pytest.mark.scrum17
def test_scrum_17_ver_detalle_de_un_producto(driver, base_url, timeout):
    product = open_fish_product(driver, base_url, timeout)

    product.open_first_item()

    item_detail = ProductPage(driver, base_url, timeout)
    assert item_detail.has_item_detail(), "No se encontro precio ni boton Add to Cart en el detalle del item."
    assert item_detail.any_text_present(["EST-1", "Angelfish"])
    item_detail.take_screenshot("SCRUM-17_detalle_item")
