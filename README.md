# Automatización funcional JPetStore

Proyecto de pruebas funcionales de regresión para JPetStore usando Python, Selenium WebDriver, webdriver-manager y pytest con Page Object Model.

## 1. Requisitos previos

- Python 3.10 o superior.
- Microsoft Edge instalado. El proyecto usa Edge por defecto.
- Acceso a internet para abrir JPetStore y descargar EdgeDriver mediante `webdriver-manager`.

URL base usada por defecto:

```text
https://petstore.octoperf.com/actions/Catalog.action
```

Credenciales por defecto para ambiente académico:

```text
User ID: test123
Password: test123
```

Las credenciales no están quemadas en los tests. Se leen desde variables de entorno o archivo `.env`; si no existen, se usan los valores académicos por defecto.

## 2. Crear entorno virtual

```powershell
python -m venv venv
venv\Scripts\activate
```

## 3. Instalar dependencias

```powershell
pip install -r requirements.txt
```

Opcionalmente, crear un archivo `.env` a partir de `.env.example`:

```powershell
copy .env.example .env
```

Variables principales:

```text
BASE_URL=https://petstore.octoperf.com/actions/Catalog.action
JPETSTORE_USERNAME=test123
JPETSTORE_PASSWORD=test123
HEADLESS=false
DEFAULT_TIMEOUT=12
BROWSER=edge
EDGE_BINARY=
```

También se puede ejecutar con Chrome cambiando `BROWSER=chrome`, si el entorno lo requiere.

## 4. Ejecutar todas las pruebas

```powershell
pytest -v
```

Con reporte HTML:

```powershell
pytest -v --html=reports/reporte.html --self-contained-html
```

## 5. Ejecutar una prueba específica

Por archivo:

```powershell
pytest -v tests/test_login.py
```

Por nombre de test:

```powershell
pytest -v tests/test_cart.py::test_scrum_21_modificar_cantidad_de_item_en_carrito
```

Por marcador:

```powershell
pytest -v -m scrum12
pytest -v -m regression
```

## 6. Evidencias

Las capturas quedan en:

```text
evidencias/screenshots/
```

Cada prueba genera una captura funcional del caso y otra captura final automática. Si una prueba falla, `conftest.py` toma una captura adicional con sufijo `failure`.

Los reportes HTML quedan en:

```text
reports/
```

## 7. Casos automatizados

- SCRUM-12 - Iniciar sesión en la tienda.
- SCRUM-14 - Cerrar sesión de la cuenta.
- SCRUM-5 - Visualización del catálogo de mascotas.
- SCRUM-6 - Búsqueda de productos en el catálogo.
- SCRUM-16 - Ver productos de una categoría.
- SCRUM-17 - Ver detalle de un producto.
- SCRUM-19 - Añadir un producto al carrito.
- SCRUM-20 - Ver contenido del carrito.
- SCRUM-21 - Modificar cantidad de un ítem en el carrito.
- SCRUM-22 - Eliminar un ítem del carrito.
- Flujo de regresión completo: catálogo, login, búsqueda, categoría Fish, detalle, carrito, cambio de cantidad, eliminación y logout.

## Estructura

```text
pages/
  base_page.py
  catalog_page.py
  login_page.py
  search_page.py
  product_page.py
  cart_page.py
  account_page.py
tests/
  test_login.py
  test_catalog.py
  test_search.py
  test_product_detail.py
  test_cart.py
  test_regression_flow.py
evidencias/
  screenshots/
reports/
conftest.py
requirements.txt
pytest.ini
README.md
.env.example
```
