import subprocess
import sys
from pathlib import Path

import pytest

from qr_generator import generar_qr

SCRIPT = Path(__file__).resolve().parent.parent / "qr_generator.py"


def ejecutar(args, cwd):
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          cwd=cwd, capture_output=True, text=True)


def test_genera_png_valido(tmp_path):
    salida = tmp_path / "qr.png"
    generar_qr("https://www.ibero.edu.co", str(salida))
    assert salida.exists() and salida.stat().st_size > 0


@pytest.mark.parametrize("contenido", ["", "   "])
def test_contenido_vacio(tmp_path, contenido):
    with pytest.raises(ValueError, match="no puede estar vacío"):
        generar_qr(contenido, str(tmp_path / "a.png"))


def test_tamano_caja_invalido(tmp_path):
    with pytest.raises(ValueError, match="mayor que cero"):
        generar_qr("hola", str(tmp_path / "a.png"), tamano_caja=0)


def test_color_invalido(tmp_path):
    with pytest.raises(ValueError):
        generar_qr("hola", str(tmp_path / "a.png"), color_relleno="colorinvalido")


def test_contenido_demasiado_largo(tmp_path):
    with pytest.raises(ValueError):
        generar_qr("a" * 3000, str(tmp_path / "a.png"))


def test_ruta_inexistente(tmp_path):
    with pytest.raises(RuntimeError, match="No se pudo guardar"):
        generar_qr("hola", str(tmp_path / "noexiste" / "x.png"))


def test_cli_exitoso(tmp_path):
    r = ejecutar(["hola", "x.png", "black"], tmp_path)
    assert r.returncode == 0
    assert "QR generado exitosamente en: x.png" in r.stdout
    assert (tmp_path / "x.png").exists()


def test_cli_contenido_vacio(tmp_path):
    r = ejecutar(["", "x.png", "black"], tmp_path)
    assert r.returncode == 1
    assert "Error: El contenido para el QR no puede estar vacío." in r.stderr


def test_cli_sin_argumentos(tmp_path):
    r = ejecutar([], tmp_path)
    assert r.returncode == 0
    assert (tmp_path / "codigo_qr.png").exists()


def test_cli_argumentos_corridos(tmp_path):
    r = ejecutar(["salida2.png", "black"], tmp_path)
    assert r.returncode == 0
    assert (tmp_path / "black").exists()