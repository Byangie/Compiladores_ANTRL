import argparse
import webbrowser
from docscript.compiler import compile_file

def main():
    parser = argparse.ArgumentParser(
        description="DocScript - Compilador de documentos"
    )

    parser.add_argument(
        "input",
        help="Archivo de entrada .ds"
    )

    parser.add_argument(
        "-o",
        "--output",
        default="output/salida.html",
        help="Archivo HTML de salida"
    )

    parser.add_argument(
        "--open",
        action="store_true",
        help="Abre el documento en el navegador"
    )

    parser.add_argument(
    "--optimize",
    action="store_true",
    help="Optimiza el HTML generado"
    )

    args = parser.parse_args()

    salida = compile_file(args.input, args.output, args.optimize)

    print(f"Documento generado correctamente: {salida}")

    if args.open:
        import os
        ruta_absoluta = os.path.abspath(salida)
        webbrowser.open(f"file:///{ruta_absoluta}")

if __name__ == "__main__":
    main()