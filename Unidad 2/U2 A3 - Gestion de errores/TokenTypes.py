from enum import Enum, auto


class TokenType(Enum):
    IDENTIFICADOR = auto()
    ENTERO = auto()
    DECIMAL = auto()
    CADENA = auto()
    RESERVADA = auto()
    SUMA = auto()
    RESTA = auto()
    MULTIPLICACION = auto()
    DIVISION = auto()
    MODULO = auto()
    IGUAL = auto()
    DIFERENTE = auto()
    MENOR = auto()
    MAYOR = auto()
    MENOR_IGUAL = auto()
    MAYOR_IGUAL = auto()
    AND = auto()
    OR = auto()
    NOT = auto()
    ASIGNACION = auto()
    PAREN_IZQ = auto()
    PAREN_DER = auto()
    LLAVE_IZQ = auto()
    LLAVE_DER = auto()
    CORCHETE_IZQ = auto()
    CORCHETE_DER = auto()
    COMA = auto()
    PUNTO = auto()
    PUNTO_COMA = auto()
    DOS_PUNTOS = auto()
    FIN_SI = auto()
    FIN_MIENTRAS = auto()
    FIN_PARA = auto()
    FIN_REPETIR = auto()
    EOF = auto()


ARITMETICOS = {
    "+": TokenType.SUMA, "-": TokenType.RESTA, "*": TokenType.MULTIPLICACION,
    "/": TokenType.DIVISION, "%": TokenType.MODULO,
}
COMPARACION = {
    "==": TokenType.IGUAL, "!=": TokenType.DIFERENTE,
    "<": TokenType.MENOR, ">": TokenType.MAYOR,
    "<=": TokenType.MENOR_IGUAL, ">=": TokenType.MAYOR_IGUAL,
}
LOGICOS = {"y": TokenType.AND, "o": TokenType.OR, "!": TokenType.NOT}
AGRUPADORES = {
    "(": TokenType.PAREN_IZQ, ")": TokenType.PAREN_DER,
    "{": TokenType.LLAVE_IZQ, "}": TokenType.LLAVE_DER,
    "[": TokenType.CORCHETE_IZQ, "]": TokenType.CORCHETE_DER,
}
DELIMITADORES = {
    **AGRUPADORES,
    ",": TokenType.COMA, ".": TokenType.PUNTO,
    ";": TokenType.PUNTO_COMA, ":": TokenType.DOS_PUNTOS,
}
CIERRES = {
    "fin_si": TokenType.FIN_SI,
    "fin_mientras": TokenType.FIN_MIENTRAS,
    "fin_para": TokenType.FIN_PARA,
    "fin_repetir": TokenType.FIN_REPETIR,
}
RESERVADAS = frozenset({
    "quote", "let", "if", "else", "show", "int", "decimal", "text",
})
ASIGNACION = {"=": TokenType.ASIGNACION}
