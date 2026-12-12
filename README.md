# Generador de Códigos QR - IBERO

Aplicación en Python para generar y personalizar códigos QR en formato PNG.

## Requisitos

- Python 3.10 o superior.

## Instalación

```bash
pip install -r requirements.txt
```

Para ejecutar las pruebas también se necesita el paquete de desarrollo:

```bash
pip install -r requirements-dev.txt
```

## Uso

```bash
python qr_generator.py "https://www.ibero.edu.co" "codigo_qr.png" "black"
```

Argumentos (todos opcionales):

1. Texto o URL a codificar. Por defecto: `https://www.ibero.edu.co`.
2. Nombre del archivo PNG de salida. Por defecto: `codigo_qr.png`.
3. Color de relleno del código. Por defecto: `black`.

Si el programa termina bien, muestra `QR generado exitosamente en: <archivo>` y devuelve código 0. Si hay un error (contenido vacío, contenido demasiado largo, color no válido o ruta no escribible), muestra `Error: ...` en la salida de errores y devuelve código 1.

## Pruebas

```bash
python -m pytest -v tests
```

Las pruebas de caracterización cubren el QR válido, el contenido vacío, el contenido demasiado largo, el color inválido y la ruta no escribible, tanto en la función `generar_qr` como en la línea de comandos.

## Estructura

- `qr_generator.py`: función `generar_qr`, lectura de argumentos (`leer_argumentos`) y punto de entrada (`main`).
- `tests/`: pruebas con pytest.
