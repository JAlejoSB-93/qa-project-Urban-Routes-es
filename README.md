# Urban Routes: pruebas automatizadas

## Descripción

Suite de pruebas automatizadas de interfaz para **Urban Routes**, una aplicación web para pedir un taxi. Las pruebas recorren el proceso completo de pedido, paso a paso, con un escenario independiente por cada paso:

1. Configurar las direcciones de origen y destino.
2. Seleccionar la tarifa Comfort.
3. Agregar el número de teléfono y confirmar el código recibido.
4. Agregar una tarjeta de crédito.
5. Escribir un mensaje para el conductor.
6. Activar manta y pañuelos.
7. Agregar dos helados.
8. Comprobar que aparece el modal de búsqueda de automóvil.
9. Comprobar que aparece la información del conductor asignado.

Cada prueba abre su propio navegador, prepara sus precondiciones y termina con un `assert` sobre el resultado esperado, así que se puede ejecutar sola o junto con las demás.

## Tecnologías

- Python 3
- Selenium WebDriver 4
- pytest
- Google Chrome
- Patrón de diseño Page Object Model (POM)

## Estructura del proyecto

| Archivo | Contenido |
|---|---|
| `data.py` | <br/>Datos estáticos: URL de la aplicación, direcciones, teléfono, tarjeta y mensaje para el conductor. |
| `helpers.py` | Funciones de apoyo, como `retrieve_phone_code()`, que obtiene el código de confirmación del teléfono. |
| `page.py` | Clase `UrbanRoutesPage`: localizadores y métodos para interactuar con la página. |
| `test_main.py` | Clase `TestUrbanRoutes`: las 9 pruebas, con la creación y el cierre del navegador. |

## Instalación

1. Instala Google Chrome. Selenium descarga el controlador del navegador de forma automática.
2. Instala las dependencias:

```
pip install selenium pytest
```

## Configuración

Abre `data.py` y actualiza `urban_routes_url` con la URL del servidor de la sesión actual, porque cambia cada vez que se inicia el entorno.

## Ejecución

Todas las pruebas:

```
python -m pytest -v test_main.py
```

Una sola prueba:

```
python -m pytest -v test_main.py -k test_add_credit_card
```

## Notas

- `test_set_phone` usa `retrieve_phone_code()`, que lee los registros de red de Chrome. Por eso el navegador se crea con la capacidad `goog:loggingPrefs` en `performance`. La función solo debe llamarse después de solicitar el código en la aplicación.
- Para que se abra la ventana de búsqueda de automóvil, la aplicación exige escribir antes un mensaje para el conductor. Las pruebas 8 y 9 lo hacen como precondición.
- La información del conductor puede tardar unos segundos en aparecer; la prueba 9 espera hasta 30 segundos.