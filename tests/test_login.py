import pytest

from pages.catalog_page import CatalogPage
from pages.login_page import LoginPage
from tests.helpers import login_with_valid_user


@pytest.mark.scrum12
def test_scrum_12_iniciar_sesion_en_la_tienda(driver, base_url, timeout, credentials):
    catalog = CatalogPage(driver, base_url, timeout)
    catalog.open_catalog()
    catalog.go_to_sign_in()

    LoginPage(driver, base_url, timeout).login(credentials["username"], credentials["password"])

    assert catalog.is_logged_in(), "El inicio de sesion no fue exitoso."
    catalog.take_screenshot("SCRUM-12_login_exitoso")


@pytest.mark.scrum14
def test_scrum_14_cerrar_sesion_de_la_cuenta(driver, base_url, timeout, credentials):
    catalog = login_with_valid_user(driver, base_url, timeout, credentials)

    catalog.sign_out()

    assert catalog.is_logged_out(), "El enlace Sign In no aparece despues de cerrar sesion."
    catalog.take_screenshot("SCRUM-14_logout_exitoso")
