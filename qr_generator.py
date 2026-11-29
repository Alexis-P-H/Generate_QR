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

    qr = qrcode.QRCode(version=1, box_size=tamano_caja, border=4)
    qr.add_data(contenido.strip())
    qr.make(fit=True)

    imagen = qr.make_image(fill_color=color_relleno, back_color=color_fondo)
    imagen.save(salida)


if __name__ == "__main__":
    texto = sys.argv[1] if len(sys.argv) > 1 else "https://www.ibero.edu.co"
    archivo = sys.argv[2] if len(sys.argv) > 2 else "codigo_qr.png"
    color = sys.argv[3] if len(sys.argv) > 3 else "black"

    generar_qr(texto, archivo, color_relleno=color)
    print(f"QR generado exitosamente en: {archivo}")