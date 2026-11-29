from dataclasses import dataclass
from typing import Optional

from TokenTypes import (
    AGRUPADORES, ARITMETICOS, ASIGNACION, CIERRES, COMPARACION,
    DELIMITADORES, LOGICOS, RESERVADAS, TokenType,
)


@dataclass(frozen=True)
class Token:
    type: TokenType
    lexeme: str
    line: int
    column: int

    @staticmethod
    def classify_operator(lexeme: str) -> Optional[TokenType]:
        return (
            ARITMETICOS.get(lexeme) or COMPARACION.get(lexeme)
            or LOGICOS.get(lexeme) or ASIGNACION.get(lexeme)
        )

    @staticmethod
    def classify_delimiter(lexeme: str) -> Optional[TokenType]:
        return DELIMITADORES.get(lexeme)

    @staticmethod
    def classify_word(lexeme: str) -> TokenType:
        word_operator = LOGICOS.get(lexeme)
        if word_operator is not None:
            return word_operator
        if lexeme in CIERRES:
            return CIERRES[lexeme]
        if lexeme in RESERVADAS:
            return TokenType.RESERVADA
        return TokenType.IDENTIFICADOR

    def is_arithmetic_operator(self) -> bool:
        return ARITMETICOS.get(self.lexeme) is self.type

    def is_comparison_operator(self) -> bool:
        return COMPARACION.get(self.lexeme) is self.type

    def is_logical_operator(self) -> bool:
        return LOGICOS.get(self.lexeme) is self.type

    def is_operator(self) -> bool:
        return self.classify_operator(self.lexeme) is self.type

    def is_grouping(self) -> bool:
        return AGRUPADORES.get(self.lexeme) is self.type

    def is_delimiter(self) -> bool:
        return self.classify_delimiter(self.lexeme) is self.type

    def is_closing_keyword(self) -> bool:
        return CIERRES.get(self.lexeme) is self.type

    def is_endif(self) -> bool:
        return self.type is TokenType.FIN_SI and self.lexeme == "fin_si"

    def is_endwhile(self) -> bool:
        return self.type is TokenType.FIN_MIENTRAS and self.lexeme == "fin_mientras"

    def is_endfor(self) -> bool:
        return self.type is TokenType.FIN_PARA and self.lexeme == "fin_para"

    def is_endrepeat(self) -> bool:
        return self.type is TokenType.FIN_REPETIR and self.lexeme == "fin_repetir"
