from typing import List, Dict, Tuple
from tokens import Token, TokenType


def parsear(tokens: List[Token], tabela_ll1: Dict[Tuple[str, str], List[str]]):
    class Parser:
        def __init__(self, tokens, table):
            self.tokens = tokens
            self.table = table
            self.current_token_index = 0
            self.derivation: List[str] = []

        def get_current_token(self):
            if self.current_token_index < len(self.tokens):
                return self.tokens[self.current_token_index]
            return Token(TokenType.EOF, "", 0, 0)

        def advance(self):
            if self.current_token_index < len(self.tokens):
                self.current_token_index += 1

        def parse(self):
            try:
                self.parse_program()
                return True, self.derivation, ""
            except SyntaxError as e:
                return False, self.derivation, str(e)

        def parse_program(self):
            self.derivation.append("PROGRAM")
            self.parse_statement_list()

        def parse_statement_list(self):
            self.derivation.append("STATEMENT_LIST")
            self.parse_statement()
            if self.get_current_token().type != TokenType.EOF:
                self.parse_statement_list()

        def parse_statement(self):
            self.derivation.append("STATEMENT")
            current_token = self.get_current_token()

            # Se começar com '(', precisamos olhar o próximo token
            if current_token.type == TokenType.PARENTHESIS_OPEN:
                saved_index = self.current_token_index
                self.advance()  # Pula o '('

                next_token = self.get_current_token()

                self.current_token_index = saved_index

                if next_token.type in [TokenType.IF, TokenType.WHILE]:
                    self.parse_control_structure()
                else:
                    self.parse_expression()
            elif current_token.type in [TokenType.IF, TokenType.WHILE]:
                self.parse_control_structure()
            else:
                raise SyntaxError(
                    f"Token inesperado '{current_token.value}' na linha {current_token.line}")

        def parse_expression(self):
            self.derivation.append("EXPRESSION")
            current_token = self.get_current_token()

            if current_token.type != TokenType.PARENTHESIS_OPEN:
                raise SyntaxError(
                    f"Esperado '(' na linha {current_token.line}")

            self.advance()
            self.parse_expression_content()

            current_token = self.get_current_token()
            if current_token.type != TokenType.PARENTHESIS_CLOSE:
                raise SyntaxError(
                    f"Esperado ')' na linha {current_token.line}")

            self.advance()

        def parse_expression_content(self):
            self.derivation.append("EXPRESSION_CONTENT")
            current_token = self.get_current_token()

            if current_token.type == TokenType.NUMBER:
                self.advance()
                next_token = self.get_current_token()
                if next_token.type == TokenType.RES:
                    self.advance()
                elif next_token.type == TokenType.IDENTIFIER:
                    self.advance()
                else:
                    self.current_token_index -= 1
                    self.parse_operand()
                    self.parse_operand()
                    self.parse_operator()
            elif current_token.type == TokenType.IDENTIFIER:
                self.advance()
                next_token = self.get_current_token()
                if next_token.type == TokenType.PARENTHESIS_CLOSE:
                    pass
                else:
                    self.current_token_index -= 1
                    self.parse_operand()
                    self.parse_operand()
                    self.parse_operator()
            elif current_token.type == TokenType.PARENTHESIS_OPEN:
                self.parse_operand()
                self.parse_operand()
                self.parse_operator()
            else:
                raise SyntaxError(
                    f"Conteúdo de expressão inválido na linha {current_token.line}")

        def parse_operand(self):
            self.derivation.append("OPERAND")
            current_token = self.get_current_token()

            if current_token.type == TokenType.NUMBER:
                self.advance()
            elif current_token.type == TokenType.IDENTIFIER:
                self.advance()
            elif current_token.type == TokenType.PARENTHESIS_OPEN:
                self.parse_expression()
            else:
                raise SyntaxError(
                    f"Operando inválido '{current_token.value}' na linha {current_token.line}")

        def parse_operator(self):
            self.derivation.append("OPERATOR")
            current_token = self.get_current_token()

            if current_token.type == TokenType.OPERATOR:
                self.advance()
            else:
                raise SyntaxError(
                    f"Operador inválido '{current_token.value}' na linha {current_token.line}")

        def parse_control_structure(self):
            self.derivation.append("CONTROL_STRUCTURE")
            current_token = self.get_current_token()

            # Se estamos em '(', pula para o próximo token
            if current_token.type == TokenType.PARENTHESIS_OPEN:
                self.advance()
                current_token = self.get_current_token()

            if current_token.type == TokenType.IF:
                self.parse_if_statement()
            elif current_token.type == TokenType.WHILE:
                self.parse_while_statement()
            else:
                raise SyntaxError(
                    f"Estrutura de controle inválida na linha {current_token.line}")

        def parse_if_statement(self):
            self.derivation.append("IF_STATEMENT")
            current_token = self.get_current_token()
            if current_token.type != TokenType.IF:
                raise SyntaxError(
                    f"Esperado 'IF' na linha {current_token.line}")
            self.advance()

            self.parse_condition()

            current_token = self.get_current_token()
            if current_token.type != TokenType.THEN:
                raise SyntaxError(
                    f"Esperado 'THEN' na linha {current_token.line}")
            self.advance()

            self.parse_expression()

            current_token = self.get_current_token()
            if current_token.type != TokenType.ELSE:
                raise SyntaxError(
                    f"Esperado 'ELSE' na linha {current_token.line}")
            self.advance()

            self.parse_expression()

            current_token = self.get_current_token()
            if current_token.type != TokenType.END:
                raise SyntaxError(
                    f"Esperado 'END' na linha {current_token.line}")
            self.advance()

            current_token = self.get_current_token()
            if current_token.type != TokenType.PARENTHESIS_CLOSE:
                raise SyntaxError(
                    f"Esperado ')' após END na linha {current_token.line}")
            self.advance()

        def parse_while_statement(self):
            self.derivation.append("WHILE_STATEMENT")

            current_token = self.get_current_token()
            if current_token.type != TokenType.WHILE:
                raise SyntaxError(
                    f"Esperado 'WHILE' na linha {current_token.line}")
            self.advance()

            self.parse_condition()

            current_token = self.get_current_token()
            if current_token.type != TokenType.DO:
                raise SyntaxError(
                    f"Esperado 'DO' na linha {current_token.line}")
            self.advance()

            self.parse_expression()

            current_token = self.get_current_token()
            if current_token.type != TokenType.END:
                raise SyntaxError(
                    f"Esperado 'END' na linha {current_token.line}")
            self.advance()

            current_token = self.get_current_token()
            if current_token.type != TokenType.PARENTHESIS_CLOSE:
                raise SyntaxError(
                    f"Esperado ')' após END na linha {current_token.line}")
            self.advance()

        def parse_condition(self):
            self.derivation.append("CONDITION")
            current_token = self.get_current_token()
            if current_token.type != TokenType.PARENTHESIS_OPEN:
                raise SyntaxError(
                    f"Esperado '(' na condição na linha {current_token.line}")
            self.advance()

            self.parse_operand()

            self.parse_operand()

            self.parse_comparison()
            current_token = self.get_current_token()
            if current_token.type != TokenType.PARENTHESIS_CLOSE:
                raise SyntaxError(
                    f"Esperado ')' após condição na linha {current_token.line}")
            self.advance()

        def parse_comparison(self):
            self.derivation.append("COMPARISON")
            current_token = self.get_current_token()
            if current_token.type == TokenType.OPERATOR and current_token.value in ['>', '<', '==', '!=', '>=', '<=']:
                self.advance()
            else:
                raise SyntaxError(
                    f"Operador de comparação inválido '{current_token.value}' na linha {current_token.line}")

    parser = Parser(tokens, tabela_ll1)
    return parser.parse()
