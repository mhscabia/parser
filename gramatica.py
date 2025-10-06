from typing import Dict, Any


def construirGramatica() -> Dict[str, Any]:
    parsing_table = {
        ('PROGRAM', '('): ['STATEMENT_LIST'],
        ('STATEMENT_LIST', '('): ['STATEMENT', 'STATEMENT_LIST'],
        ('STATEMENT_LIST', 'IF'): ['STATEMENT', 'STATEMENT_LIST'],
        ('STATEMENT_LIST', 'WHILE'): ['STATEMENT', 'STATEMENT_LIST'],
        ('STATEMENT_LIST', 'EOF'): ['STATEMENT'],
        ('STATEMENT', '('): ['EXPRESSION'],
        ('STATEMENT', 'IF'): ['CONTROL_STRUCTURE'],
        ('STATEMENT', 'WHILE'): ['CONTROL_STRUCTURE'],
        ('EXPRESSION', '('): ['PARENTHESIS_OPEN', 'EXPRESSION_CONTENT', 'PARENTHESIS_CLOSE'],
        ('EXPRESSION_CONTENT', '('): ['EXPRESSION', 'OPERAND', 'OPERATOR'],
        ('EXPRESSION_CONTENT', 'NUMBER'): ['NUMBER', 'RES'],
        ('EXPRESSION_CONTENT', 'IDENTIFIER'): ['IDENTIFIER'],
        ('OPERAND', '('): ['EXPRESSION'],
        ('OPERAND', 'NUMBER'): ['NUMBER'],
        ('OPERAND', 'IDENTIFIER'): ['IDENTIFIER'],
        ('OPERATOR', '+'): ['+'],
        ('OPERATOR', '-'): ['-'],
        ('OPERATOR', '*'): ['*'],
        ('OPERATOR', '_'): ['_'],
        ('OPERATOR', '|'): ['|'],
        ('OPERATOR', '/'): ['/'],
        ('OPERATOR', '%'): ['%'],
        ('OPERATOR', '^'): ['^'],
        ('CONTROL_STRUCTURE', 'IF'): ['IF_STATEMENT'],
        ('CONTROL_STRUCTURE', 'WHILE'): ['WHILE_STATEMENT'],
        ('IF_STATEMENT', '('): ['PARENTHESIS_OPEN', 'IF', 'CONDITION', 'THEN', 'STATEMENT', 'ELSE', 'STATEMENT', 'END', 'PARENTHESIS_CLOSE'],
        ('WHILE_STATEMENT', '('): ['PARENTHESIS_OPEN', 'WHILE', 'CONDITION', 'DO', 'STATEMENT', 'END', 'PARENTHESIS_CLOSE'],
        ('CONDITION', '('): ['PARENTHESIS_OPEN', 'OPERAND', 'OPERAND', 'COMPARISON', 'PARENTHESIS_CLOSE']
    }

    return {'parsing_table': parsing_table}


