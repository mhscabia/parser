from dataclasses import dataclass
from typing import List
import json


@dataclass
class NoArvore:
    value: str
    type: str
    children: List['NoArvore']
    line: int = 0
    column: int = 0


def gerarArvore(derivacao: List[str]) -> NoArvore:
    if not derivacao:
        return NoArvore("", "empty", [])

    raiz = NoArvore(derivacao[0], "non_terminal", [])
    for simbolo in derivacao[1:]:
        if simbolo in [
            'PROGRAM', 'STATEMENT_LIST', 'STATEMENT', 'EXPRESSION', 'EXPRESSION_CONTENT',
            'OPERAND', 'OPERATOR', 'CONTROL_STRUCTURE', 'IF_STATEMENT', 'WHILE_STATEMENT'
        ]:
            filho = NoArvore(simbolo, "non_terminal", [])
        else:
            filho = NoArvore(simbolo, "terminal", [])
        raiz.children.append(filho)

    return raiz


def imprimirArvore(node: NoArvore, level: int = 0) -> str:
    resultado = "  " * level + f"{node.value} ({node.type})\n"
    for filho in node.children:
        resultado += imprimirArvore(filho, level + 1)
    return resultado


def salvarArvore(arvore: NoArvore, arquivo: str):
    def para_dict(node: NoArvore):
        return {
            'value': node.value,
            'type': node.type,
            'line': node.line,
            'column': node.column,
            'children': [para_dict(filho) for filho in node.children]
        }

    arvore_dict = para_dict(arvore)
    with open(arquivo, 'w', encoding='utf-8') as f:
        json.dump(arvore_dict, f, indent=2, ensure_ascii=False)


