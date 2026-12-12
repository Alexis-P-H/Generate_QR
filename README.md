# Generador de Códigos QR - IBERO

Aplicación en Python para generar y personalizar códigos QR en formato PNG.

## Instalación

```bash

pip install -r requirements.txt

```

## Requisitos:

Python 3.10 o superior.

## USO

```bash

python qr_generator.py "texto" nombre.png color, con los tres argumentos en ese orden. Si se omiten, usa por defecto https://www.ibero.edu.co, codigo_qr.png y black.

```

## Códigos de salida:

0 si el QR se generó y 1 si hubo error (contenido vacío, color inválido, ruta que no existe).

## Pruebas:

`python -m pytest -v tests`.

## Estructura:

`qr_generator.py` (funciones `generar_qr`, `leer_argumentos` y `main`), `tests/test_qr_generator.py`, `requirements.txt`.

## Limitación conocida:

los argumentos son posicionales, por lo que omitir el texto corre los demás (por ejemplo, el nombre del archivo sería `black`).
