import re
from typing import List, Optional

from Token import Token
from TokenTypes import TokenType
from error_handler import ErrorHandler


IDENTIFICADOR = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")
NUMERO = re.compile(r"[0-9]+(?:\.[0-9]+)?")
CADENA = re.compile(r'"[^"\r\n]*"')


class Scanner:
    def __init__(self, fuente: str, error_handler: Optional[ErrorHandler] = None):
        self.fuente = fuente
        self.error_handler = error_handler if error_handler is not None else ErrorHandler()

    def scan_tokens(self) -> List[Token]:
        fuente = self.fuente.replace("\r\n", "\n").replace("\r", "\n")
        tokens = []
        if self.error_handler.has_fatal:
            return tokens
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
                if self.error_handler.has_fatal:
                    return tokens
                if tok is None:
                    # Una cadena abierta consume el resto de su línea.
                    pos = len(text) if char == '"' else pos + 1
                    continue
                tokens.append(tok)
                pos += len(tok.lexeme)
        tokens.append(Token(TokenType.EOF, "", line, len(text) + 1))
        return tokens

    def scan_token(self, text: str, line: int, pos: int) -> Optional[Token]:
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
                self.error_handler.report_unterminated_string(line, column)
                return None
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

        self.error_handler.report_unknown_char(char, line, column)
        return None
