import pytest

from pages.catalog_page import CatalogPage


@pytest.mark.scrum5
def test_scrum_5_visualizacion_del_catalogo_de_mascotas(driver, base_url, timeout):
    catalog = CatalogPage(driver, base_url, timeout)
    catalog.open_catalog()

    assert catalog.has_expected_categories(), "No se visualizan todas las categorias esperadas."
    catalog.take_screenshot("SCRUM-5_catalogo_categorias")


@pytest.mark.scrum16
def test_scrum_16_ver_productos_de_categoria_fish(driver, base_url, timeout):
    catalog = CatalogPage(driver, base_url, timeout)
    catalog.open_catalog()

    catalog.open_category("FISH")

    assert catalog.has_product("FI-SW-01"), "No se muestra Angelfish/FI-SW-01 en la categoria Fish."
    assert catalog.product_rows_count() >= 4, "La lista de productos Fish no contiene los productos esperados."
    catalog.take_screenshot("SCRUM-16_productos_categoria_fish")
