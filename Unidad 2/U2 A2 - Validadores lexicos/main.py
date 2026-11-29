from Scanner import Scanner
from Token import Token
from TokenTypes import TokenType as T


def comprobar(nombre, fuente, tipos, validador=None):
    scanner = Scanner(fuente)
    tokens = scanner.scan_tokens()
    assert tokens == scanner.scan_tokens(), "El scanner debe poder repetirse"
    assert tokens[-1].type is T.EOF
    tokens = tokens[:-1]
    assert [(tok.lexeme, tok.type) for tok in tokens] == list(zip(fuente.split(), tipos))
    if validador is not None:
        assert all(validador(tok) for tok in tokens), nombre
    print(f"{nombre}: " + ", ".join(f"{tok.lexeme!r} -> {tok.type.name}" for tok in tokens))
    return tokens


def main():
    comprobar("Aritméticos", "+ - * / %",
              [T.SUMA, T.RESTA, T.MULTIPLICACION, T.DIVISION, T.MODULO],
              Token.is_arithmetic_operator)
    comprobar("Comparación", "== != < > <= >=",
              [T.IGUAL, T.DIFERENTE, T.MENOR, T.MAYOR, T.MENOR_IGUAL, T.MAYOR_IGUAL],
              Token.is_comparison_operator)
    comprobar("Lógicos", "y o !", [T.AND, T.OR, T.NOT], Token.is_logical_operator)
    comprobar("Agrupación", "( ) { } [ ]",
              [T.PAREN_IZQ, T.PAREN_DER, T.LLAVE_IZQ, T.LLAVE_DER,
               T.CORCHETE_IZQ, T.CORCHETE_DER],
              lambda tok: tok.is_grouping() and tok.is_delimiter())
    comprobar("Puntuación", ", . ; :", [T.COMA, T.PUNTO, T.PUNTO_COMA, T.DOS_PUNTOS],
              lambda tok: tok.is_delimiter() and not tok.is_grouping())

    cierres = comprobar("Cierres", "fin_si fin_mientras fin_para fin_repetir",
                        [T.FIN_SI, T.FIN_MIENTRAS, T.FIN_PARA, T.FIN_REPETIR],
                        Token.is_closing_keyword)
    validadores = [Token.is_endif, Token.is_endwhile, Token.is_endfor, Token.is_endrepeat]
    for i, tok in enumerate(cierres):
        assert [validador(tok) for validador in validadores] == [
            i == j for j in range(len(validadores))
        ]
    assert not Token(T.IDENTIFICADOR, "fin_si", 1, 1).is_endif()

    ids = comprobar("Prefijos", "if_extra fin_si_extra yema orden",
                     [T.IDENTIFICADOR] * 4)
    assert all(not tok.is_operator() and not tok.is_closing_keyword() for tok in ids)

    muestra = (
        "quote Frenos {\r\n"
        '  let precio: decimal = 85.50; # importe\r\n'
        '  if precio>=80 y precio!=0 { show "Balatas #1"; }\r\n'
        "}"
    )
    tokens = Scanner(muestra).scan_tokens()
    observados = {tok.lexeme: tok for tok in tokens}
    assert observados["quote"].type is T.RESERVADA
    assert observados["="].type is T.ASIGNACION
    assert observados["85.50"].type is T.DECIMAL
    assert (observados["85.50"].line, observados["85.50"].column) == (2, 25)
    assert observados['"Balatas #1"'].type is T.CADENA
    assert "importe" not in observados
    assert [tok.lexeme for tok in Scanner("x>=2!=0 !y 2.").scan_tokens()] == [
        "x", ">=", "2", "!=", "0", "!", "y", "2", ".", ""
    ]
    assert Scanner("").scan_tokens() == [Token(T.EOF, "", 1, 1)]
    print(f"CotizaTaller: {len(tokens) - 1} tokens sin EOF; 85.50 en 2:25")

    for fuente, mensaje in [
        ("\n  @", "2:3: carácter inválido '@'"),
        ('show "texto', "1:6: cadena sin cierre"),
    ]:
        try:
            Scanner(fuente).scan_tokens()
        except ValueError as error:
            assert str(error) == mensaje
            print(f"Diagnóstico verificado: {error}")
        else:
            raise AssertionError(f"Faltó el diagnóstico: {mensaje}")

    print("Todas las pruebas de la U2 A2 pasaron.")


if __name__ == "__main__":
    main()
