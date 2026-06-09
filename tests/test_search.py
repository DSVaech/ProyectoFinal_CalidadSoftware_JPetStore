import pytest

from pages.search_page import SearchPage


@pytest.mark.scrum6
def test_scrum_6_busqueda_de_productos_en_catalogo(driver, base_url, timeout):
    search = SearchPage(driver, base_url, timeout)
    search.open_catalog()

    search.search("fish")

    assert search.has_related_results("fish"), "La busqueda no mostro resultados relacionados con fish."
    assert search.has_product("FI-SW-01") or search.has_product("FI-FW-02")
    search.take_screenshot("SCRUM-6_busqueda_fish")
