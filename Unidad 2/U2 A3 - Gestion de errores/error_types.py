from dataclasses import dataclass
from enum import Enum


class NivelError(Enum):
    ADVERTENCIA = "advertencia"
    ERROR = "error"
    FATAL = "fatal"


class FaseError(Enum):
    LEXICA = "léxica"
    SINTACTICA = "sintáctica"
    SEMANTICA = "semántica"


@dataclass(frozen=True)
class ErrorCode:
    codigo: str
    fase: FaseError
    nivel: NivelError
    descripcion: str


@dataclass(frozen=True)
class CompilerError:
    tipo: ErrorCode
    mensaje: str
    linea: int
    columna: int


ERRORES_LEXICOS = {
    "caracter_desconocido": ErrorCode(
        "LEX001", FaseError.LEXICA, NivelError.ERROR, "Carácter desconocido"
    ),
    "cadena_sin_cierre": ErrorCode(
        "LEX002", FaseError.LEXICA, NivelError.ERROR, "Cadena sin cerrar"
    ),
    "escaneo_interrumpido": ErrorCode(
        "LEX900", FaseError.LEXICA, NivelError.FATAL, "Escaneo interrumpido"
    ),
}
ERRORES_SINTACTICOS = {
    "token_inesperado": ErrorCode(
        "SIN001", FaseError.SINTACTICA, NivelError.ERROR, "Token inesperado"
    ),
}
ERRORES_SEMANTICOS = {
    "nombre_no_declarado": ErrorCode(
        "SEM001", FaseError.SEMANTICA, NivelError.ERROR, "Nombre no declarado"
    ),
    "variable_sin_uso": ErrorCode(
        "SEM101", FaseError.SEMANTICA, NivelError.ADVERTENCIA, "Variable sin uso"
    ),
}
