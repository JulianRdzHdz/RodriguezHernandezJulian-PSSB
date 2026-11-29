from collections.abc import Iterable

from error_types import CompilerError


class ErrorReporter:
    def __init__(self, fuente: str):
        self.lines = fuente.replace("\r\n", "\n").replace("\r", "\n").split("\n")

    def format_error_with_context(self, item: CompilerError) -> str:
        header = (
            f"{item.linea}:{item.columna} "
            f"{item.tipo.nivel.value} {item.tipo.fase.value} "
            f"[{item.tipo.codigo}]: {item.mensaje}"
        )
        if not 1 <= item.linea <= len(self.lines):
            return header

        source_line = self.lines[item.linea - 1]
        prefix = source_line[:max(0, item.columna - 1)]
        pointer = "".join("\t" if char == "\t" else " " for char in prefix)
        return f"{header}\n{source_line}\n{pointer}^"

    def print_errors(self, diagnostics: Iterable[CompilerError]) -> None:
        for item in diagnostics:
            print(self.format_error_with_context(item))
