from typing import List
from tokens import Token, TokenType


class AnalisadorLexico:
    def __init__(self):
        self.tokens: List[Token] = []
        self.current_line = 1
        self.current_column = 1

    def tokenizar(self, texto: str) -> List[Token]:
        self.tokens = []
        self.current_line = 1
        self.current_column = 1

        linhas = texto.split('\n')
        for num_linha, linha in enumerate(linhas, 1):
            self.current_line = num_linha
            self.current_column = 1
            self._tokenizar_linha(linha.strip())

        self.tokens.append(
            Token(TokenType.EOF, "", self.current_line, self.current_column))
        return self.tokens

    def _tokenizar_linha(self, linha: str):
        if not linha or linha.strip().startswith('#'):
            return

        i = 0
        while i < len(linha):
            ch = linha[i]

            if ch.isspace():
                self.current_column += 1
                i += 1
                continue

            elif ch == '(':
                self.tokens.append(
                    Token(TokenType.PARENTHESIS_OPEN, ch, self.current_line, self.current_column))
                self.current_column += 1
                i += 1

            elif ch == ')':
                self.tokens.append(
                    Token(TokenType.PARENTHESIS_CLOSE, ch, self.current_line, self.current_column))
                self.current_column += 1
                i += 1

            elif ch in ['+', '-', '*', '_', '|', '/', '%', '^']:
                self.tokens.append(
                    Token(TokenType.OPERATOR, ch, self.current_line, self.current_column))
                self.current_column += 1
                i += 1

            elif ch == '=' and i + 1 < len(linha) and linha[i + 1] == '=':
                # Operador de igualdade ==
                self.tokens.append(
                    Token(TokenType.OPERATOR, '==', self.current_line, self.current_column))
                self.current_column += 2
                i += 2

            elif ch == '!' and i + 1 < len(linha) and linha[i + 1] == '=':
                # Operador de diferença !=
                self.tokens.append(
                    Token(TokenType.OPERATOR, '!=', self.current_line, self.current_column))
                self.current_column += 2
                i += 2

            elif ch == '>' and i + 1 < len(linha) and linha[i + 1] == '=':
                # Operador maior ou igual >=
                self.tokens.append(
                    Token(TokenType.OPERATOR, '>=', self.current_line, self.current_column))
                self.current_column += 2
                i += 2

            elif ch == '<' and i + 1 < len(linha) and linha[i + 1] == '=':
                # Operador menor ou igual <=
                self.tokens.append(
                    Token(TokenType.OPERATOR, '<=', self.current_line, self.current_column))
                self.current_column += 2
                i += 2

            elif ch in ['>', '<']:
                # Operadores de comparação simples > e <
                self.tokens.append(
                    Token(TokenType.OPERATOR, ch, self.current_line, self.current_column))
                self.current_column += 1
                i += 1

            elif ch.isdigit() or ch == '.':
                numero = self._extrair_numero(linha, i)
                self.tokens.append(
                    Token(TokenType.NUMBER, numero, self.current_line, self.current_column))
                self.current_column += len(numero)
                i += len(numero)

            elif ch.isalpha():
                ident = self._extrair_identificador(linha, i)
                token_type = self._tipo_keyword(ident)
                self.tokens.append(
                    Token(token_type, ident, self.current_line, self.current_column))
                self.current_column += len(ident)
                i += len(ident)

            else:
                raise SyntaxError(
                    f"Caractere não reconhecido '{ch}' na linha {self.current_line}, coluna {self.current_column}")

    def _extrair_numero(self, linha: str, inicio: int) -> str:
        i = inicio
        while i < len(linha) and (linha[i].isdigit() or linha[i] == '.'):
            i += 1
        return linha[inicio:i]

    def _extrair_identificador(self, linha: str, inicio: int) -> str:
        i = inicio
        while i < len(linha) and (linha[i].isalnum() or linha[i] == '_'):
            i += 1
        return linha[inicio:i]

    def _tipo_keyword(self, palavra: str) -> TokenType:
        keywords = {
            'RES': TokenType.RES,
            'IF': TokenType.IF,
            'THEN': TokenType.THEN,
            'ELSE': TokenType.ELSE,
            'END': TokenType.END,
            'WHILE': TokenType.WHILE,
            'DO': TokenType.DO
        }
        return keywords.get(palavra.upper(), TokenType.IDENTIFIER)


def lerTokens(arquivo: str) -> List[Token]:
    try:
        with open(arquivo, 'r', encoding='utf-8') as f:
            conteudo = f.read()

        analisador = AnalisadorLexico()
        tokens = analisador.tokenizar(conteudo)

        print(f"Tokens lidos do arquivo '{arquivo}':")
        for token in tokens:
            print(
                f"  {token.type.value}: '{token.value}' (linha {token.line}, coluna {token.column})")

        return tokens

    except FileNotFoundError as exc:
        raise FileNotFoundError(f"Arquivo '{arquivo}' não encontrado") from exc
    except Exception as e:
        raise SyntaxError(f"Erro ao ler tokens: {str(e)}") from e
