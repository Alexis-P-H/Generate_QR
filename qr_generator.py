import sys
import qrcode


def generar_qr(
    contenido: str,
    salida: str = "codigo_qr.png",
    color_relleno: str = "black",
    color_fondo: str = "white",
    tamano_caja: int = 10,
) -> None:
    if not contenido or not contenido.strip():
        raise ValueError("El contenido para el QR no puede estar vacío.")

    if tamano_caja <= 0:
        raise ValueError("El tamaño de caja debe ser mayor que cero.")

    try:
        qr = qrcode.QRCode(version=1, box_size=tamano_caja, border=4)
        qr.add_data(contenido.strip())
        qr.make(fit=True)

        imagen = qr.make_image(fill_color=color_relleno, back_color=color_fondo)
        imagen.save(salida)
    except OSError as exc:
        raise RuntimeError(f"No se pudo guardar el archivo '{salida}': {exc}") from exc

def leer_argumentos(argv):
    texto = argv[1] if len(argv) > 1 else "https://www.ibero.edu.co"
    archivo = argv[2] if len(argv) > 2 else "codigo_qr.png"
    color = argv[3] if len(argv) > 3 else "black"
    return texto, archivo, color

def main(argv=None):
    if argv is None:
        argv = sys.argv
    
    texto, archivo, color = leer_argumentos(argv)

    try:
        generar_qr(texto, archivo, color_relleno=color)
        print(f"QR generado exitosamente en: {archivo}")
        return 0
    except (ValueError, RuntimeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())