import re
from typing import List

from Token import Token
from TokenTypes import TokenType


IDENTIFICADOR = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")
NUMERO = re.compile(r"[0-9]+(?:\.[0-9]+)?")
CADENA = re.compile(r'"[^"\r\n]*"')


class Scanner:
    def __init__(self, fuente: str):
        self.fuente = fuente

    def scan_tokens(self) -> List[Token]:
        fuente = self.fuente.replace("\r\n", "\n").replace("\r", "\n")
        tokens = []
        for line, text in enumerate(fuente.split("\n"), start=1):
            pos = 0
            while pos < len(text):
                char = text[pos]
                if char in " \t":
                    pos += 1
                    continue
                if char == "#":
                    break
                tok = self.scan_token(text, line, pos)
                tokens.append(tok)
                pos += len(tok.lexeme)
        tokens.append(Token(TokenType.EOF, "", line, len(text) + 1))
        return tokens

    @staticmethod
    def scan_token(text: str, line: int, pos: int) -> Token:
        column = pos + 1

        word = IDENTIFICADOR.match(text, pos)
        if word:
            lexeme = word.group()
            return Token(Token.classify_word(lexeme), lexeme, line, column)

        number = NUMERO.match(text, pos)
        if number:
            lexeme = number.group()
            tipo = TokenType.DECIMAL if "." in lexeme else TokenType.ENTERO
            return Token(tipo, lexeme, line, column)

        char = text[pos]
        if char == '"':
            literal = CADENA.match(text, pos)
            if literal is None:
                raise ValueError(f"{line}:{column}: cadena sin cierre")
            return Token(TokenType.CADENA, literal.group(), line, column)

        # Probar el operador más largo antes de aceptar un solo carácter.
        if pos + 1 < len(text):
            pair = text[pos:pos + 2]
            tipo = Token.classify_operator(pair)
            if tipo is not None:
                return Token(tipo, pair, line, column)

        tipo = Token.classify_operator(char) or Token.classify_delimiter(char)
        if tipo is not None:
            return Token(tipo, char, line, column)

        raise ValueError(f"{line}:{column}: carácter inválido {char!r}")
