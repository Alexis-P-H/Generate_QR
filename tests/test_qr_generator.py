"""Pruebas de caracterización de qr_generator.py.

Fijan el comportamiento actual (salidas, errores y códigos de salida)
para poder refactorizar sin cambiar lo que ve la persona usuaria.
"""
import os
import subprocess
import sys

import pytest
from PIL import Image

import qr_generator
from qr_generator import generar_qr

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SCRIPT = os.path.join(RAIZ, "qr_generator.py")


def ejecutar_cli(*args, cwd):
    return subprocess.run(
        [sys.executable, SCRIPT, *args],
        cwd=cwd,
        capture_output=True,
        text=True,
    )


# --- Generación directa de la función -------------------------------------

def test_qr_valido_crea_png(tmp_path):
    salida = tmp_path / "qr.png"
    resultado = generar_qr("https://www.ibero.edu.co", str(salida))
    assert resultado is None
    assert salida.exists()
    with Image.open(salida) as imagen:
        assert imagen.format == "PNG"
        assert imagen.size[0] == imagen.size[1] > 0


def test_contenido_con_espacios_se_recorta(tmp_path):
    # El contenido se recorta antes de codificarse: mismo resultado que sin espacios.
    a = tmp_path / "a.png"
    b = tmp_path / "b.png"
    generar_qr("  hola  ", str(a))
    generar_qr("hola", str(b))
    assert a.read_bytes() == b.read_bytes()


@pytest.mark.parametrize("contenido", ["", "   ", "\n\t"])
def test_contenido_vacio_lanza_value_error(tmp_path, contenido):
    with pytest.raises(ValueError, match="no puede estar vacío"):
        generar_qr(contenido, str(tmp_path / "qr.png"))


def test_contenido_demasiado_largo_lanza_value_error(tmp_path):
    with pytest.raises(ValueError):
        generar_qr("a" * 3000, str(tmp_path / "qr.png"))


def test_color_invalido_lanza_value_error(tmp_path):
    with pytest.raises(ValueError, match="unknown color specifier"):
        generar_qr("hola", str(tmp_path / "qr.png"), color_relleno="colorinvalido")


def test_tamano_caja_no_positivo_lanza_value_error(tmp_path):
    with pytest.raises(ValueError, match="mayor que cero"):
        generar_qr("hola", str(tmp_path / "qr.png"), tamano_caja=0)


def test_ruta_no_escribible_lanza_runtime_error(tmp_path):
    destino = tmp_path / "no_existe" / "qr.png"
    with pytest.raises(RuntimeError, match="No se pudo guardar"):
        generar_qr("hola", str(destino))


def test_valores_por_defecto(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    generar_qr("hola")
    assert (tmp_path / "codigo_qr.png").exists()


# --- Interfaz de línea de comandos ----------------------------------------

def test_cli_valido(tmp_path):
    r = ejecutar_cli("https://www.ibero.edu.co", "qr.png", "black", cwd=tmp_path)
    assert r.returncode == 0
    assert r.stdout.strip() == "QR generado exitosamente en: qr.png"
    assert r.stderr == ""
    assert (tmp_path / "qr.png").exists()


def test_cli_sin_argumentos_usa_valores_por_defecto(tmp_path):
    r = ejecutar_cli(cwd=tmp_path)
    assert r.returncode == 0
    assert r.stdout.strip() == "QR generado exitosamente en: codigo_qr.png"
    assert (tmp_path / "codigo_qr.png").exists()


def test_cli_contenido_vacio(tmp_path):
    r = ejecutar_cli("", "qr.png", "black", cwd=tmp_path)
    assert r.returncode == 1
    assert r.stdout == ""
    assert r.stderr.strip() == "Error: El contenido para el QR no puede estar vacío."
    assert not (tmp_path / "qr.png").exists()


def test_cli_contenido_demasiado_largo(tmp_path):
    r = ejecutar_cli("a" * 3000, "qr.png", "black", cwd=tmp_path)
    assert r.returncode == 1
    assert r.stdout == ""
    assert r.stderr.startswith("Error: ")


def test_cli_color_invalido(tmp_path):
    r = ejecutar_cli("hola", "qr.png", "colorinvalido", cwd=tmp_path)
    assert r.returncode == 1
    assert r.stdout == ""
    assert "unknown color specifier: 'colorinvalido'" in r.stderr


def test_cli_ruta_no_escribible(tmp_path):
    r = ejecutar_cli("hola", "no_existe/qr.png", "black", cwd=tmp_path)
    assert r.returncode == 1
    assert r.stdout == ""
    assert r.stderr.startswith("Error: No se pudo guardar el archivo 'no_existe/qr.png'")
