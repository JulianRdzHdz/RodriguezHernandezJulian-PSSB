from error_types import CompilerError, ErrorCode, ERRORES_LEXICOS, NivelError


class ErrorHandler:
    def __init__(self):
        self.diagnostics: list[CompilerError] = []

    @property
    def errors(self) -> list[CompilerError]:
        return [item for item in self.diagnostics
                if item.tipo.nivel is not NivelError.ADVERTENCIA]

    @property
    def warnings(self) -> list[CompilerError]:
        return [item for item in self.diagnostics
                if item.tipo.nivel is NivelError.ADVERTENCIA]

    @property
    def has_errors(self) -> bool:
        return bool(self.errors)

    @property
    def has_warnings(self) -> bool:
        return bool(self.warnings)

    @property
    def has_fatal(self) -> bool:
        return any(item.tipo.nivel is NivelError.FATAL for item in self.diagnostics)

    def clear(self) -> None:
        self.diagnostics.clear()

    def report(self, tipo: ErrorCode, linea: int, columna: int, mensaje: str = "") -> None:
        self.diagnostics.append(
            CompilerError(tipo, mensaje or tipo.descripcion, linea, columna)
        )

    def report_unknown_char(self, char: str, linea: int, columna: int) -> None:
        self.report(ERRORES_LEXICOS["caracter_desconocido"], linea, columna,
                    f"Carácter desconocido: {char!r}")

    def report_unterminated_string(self, linea: int, columna: int) -> None:
        self.report(ERRORES_LEXICOS["cadena_sin_cierre"], linea, columna,
                    "Falta la comilla doble de cierre.")

    def report_fatal(self, mensaje: str, linea: int, columna: int) -> None:
        self.report(ERRORES_LEXICOS["escaneo_interrumpido"], linea, columna, mensaje)
