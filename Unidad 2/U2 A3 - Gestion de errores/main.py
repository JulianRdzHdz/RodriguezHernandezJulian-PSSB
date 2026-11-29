import argparse
import sys
from pathlib import Path

from Scanner import Scanner
from error_handler import ErrorHandler
from error_reporter import ErrorReporter


DEMO = (
    "quote Frenos {\n"
    "\tlet piezas: int = @ 3;\n"
    '\tshow "Cambio de balatas\n'
    "\tlet precio: decimal = 85.50 ^ 2;\n"
    "}\n"
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Scanner léxico de CotizaTaller")
    parser.add_argument("archivo", nargs="?", type=Path)
    args = parser.parse_args()

    try:
        fuente = DEMO if args.archivo is None else args.archivo.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as error:
        print(f"No se pudo leer el archivo: {error}", file=sys.stderr)
        return 2

    handler = ErrorHandler()
    tokens = Scanner(fuente, error_handler=handler).scan_tokens()
    ErrorReporter(fuente).print_errors(handler.diagnostics)

    if handler.has_errors:
        print(f"Escaneo detenido antes de la siguiente fase. Errores: {len(handler.errors)}.")
        return 1

    for item in tokens:
        print(f"{item.line}:{item.column} {item.type.name:<16} {item.lexeme!r}")
    print("Escaneo completado sin errores.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
