# Documentação da Gramática

## Gramática LL(1)

### Regras de Produção (Formato EBNF)

```
PROGRAM → STATEMENT_LIST

STATEMENT_LIST → STATEMENT STATEMENT_LIST
                | STATEMENT

STATEMENT → EXPRESSION
          | CONTROL_STRUCTURE

EXPRESSION → ( EXPRESSION_CONTENT )

EXPRESSION_CONTENT → NUMBER RES
                   | NUMBER IDENTIFIER
                   | IDENTIFIER
                   | OPERAND OPERAND OPERATOR
                   | EXPRESSION OPERAND OPERATOR

OPERAND → NUMBER
        | IDENTIFIER
        | EXPRESSION

OPERATOR → + | - | _ | | | / | % | ^

CONTROL_STRUCTURE → IF_STATEMENT
                  | WHILE_STATEMENT

IF_STATEMENT → ( IF CONDITION THEN EXPRESSION ELSE EXPRESSION END )

WHILE_STATEMENT → ( WHILE CONDITION DO EXPRESSION END )

CONDITION → ( OPERAND OPERAND COMPARISON )

COMPARISON → > | < | == | != | >= | <=
```

### Convenções

- **Não-terminais**: escritos em MAIÚSCULAS (ex: PROGRAM, STATEMENT)
- **Terminais**: escritos em minúsculas ou símbolos (ex: +, -, if, while)
- **Keywords**: IF, THEN, ELSE, END, WHILE, DO, RES
- **Operadores especiais**: \_, | (multiplicação e divisão real respectivamente)

## Conjuntos FIRST

```
FIRST(PROGRAM) = { ( }
FIRST(STATEMENT_LIST) = { ( }
FIRST(STATEMENT) = { ( }
FIRST(EXPRESSION) = { ( }
FIRST(EXPRESSION_CONTENT) = { NUMBER, IDENTIFIER, ( }
FIRST(OPERAND) = { NUMBER, IDENTIFIER, ( }
FIRST(OPERATOR) = { +, -, _, |, /, %, ^ }
FIRST(CONTROL_STRUCTURE) = { ( }
FIRST(IF_STATEMENT) = { ( }
FIRST(WHILE_STATEMENT) = { ( }
FIRST(CONDITION) = { ( }
FIRST(COMPARISON) = { >, <, ==, !=, >=, <= }
```

## Conjuntos FOLLOW

```
FOLLOW(PROGRAM) = { EOF }
FOLLOW(STATEMENT_LIST) = { EOF }
FOLLOW(STATEMENT) = { (, EOF }
FOLLOW(EXPRESSION) = { ), (, EOF }
FOLLOW(EXPRESSION_CONTENT) = { ) }
FOLLOW(OPERAND) = { NUMBER, IDENTIFIER, (, +, -, _, |, /, %, ^ }
FOLLOW(OPERATOR) = { ) }
FOLLOW(CONTROL_STRUCTURE) = { (, EOF }
FOLLOW(IF_STATEMENT) = { (, EOF }
FOLLOW(WHILE_STATEMENT) = { (, EOF }
FOLLOW(CONDITION) = { THEN, DO }
FOLLOW(COMPARISON) = { ) }
```

## Tabela de Análise LL(1)

| Não-Terminal       | (                                                                           | NUMBER                         | IDENTIFIER | +   | -   | \_  | \|  | /   | %   | ^   | >   | <   | ==  | !=  | >=  | <=  | IF                       | THEN | ELSE | END | WHILE                    | DO  | RES | EOF       |
| ------------------ | --------------------------------------------------------------------------- | ------------------------------ | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------------------ | ---- | ---- | --- | ------------------------ | --- | --- | --------- |
| PROGRAM            | STATEMENT_LIST                                                              |                                |            |     |     |     |     |     |     |     |     |     |     |     |     |     |                          |      |      |     |                          |     |     |           |
| STATEMENT_LIST     | STATEMENT STATEMENT_LIST                                                    |                                |            |     |     |     |     |     |     |     |     |     |     |     |     |     | STATEMENT STATEMENT_LIST |      |      |     | STATEMENT STATEMENT_LIST |     |     | STATEMENT |
| STATEMENT          | EXPRESSION                                                                  |                                |            |     |     |     |     |     |     |     |     |     |     |     |     |     | CONTROL_STRUCTURE        |      |      |     | CONTROL_STRUCTURE        |     |     |           |
| EXPRESSION         | ( EXPRESSION_CONTENT )                                                      |                                |            |     |     |     |     |     |     |     |     |     |     |     |     |     |                          |      |      |     |                          |     |     |           |
| EXPRESSION_CONTENT | EXPRESSION OPERAND OPERATOR                                                 | NUMBER RES / NUMBER IDENTIFIER | IDENTIFIER |     |     |     |     |     |     |     |     |     |     |     |     |     |                          |      |      |     |                          |     |     |           |
| OPERAND            | EXPRESSION                                                                  | NUMBER                         | IDENTIFIER |     |     |     |     |     |     |     |     |     |     |     |     |     |                          |      |      |     |                          |     |     |           |
| OPERATOR           |                                                                             |                                |            | +   | -   | \_  | \|  | /   | %   | ^   |     |     |     |     |     |     |                          |      |      |     |                          |     |     |           |
| CONTROL_STRUCTURE  | IF_STATEMENT (se próximo token = IF) / WHILE_STATEMENT (se próximo = WHILE) |                                |            |     |     |     |     |     |     |     |     |     |     |     |     |     |                          |      |      |     |                          |     |     |           |
| IF_STATEMENT       | ( IF CONDITION THEN EXPRESSION ELSE EXPRESSION END )                        |                                |            |     |     |     |     |     |     |     |     |     |     |     |     |     |                          |      |      |     |                          |     |     |           |
| WHILE_STATEMENT    | ( WHILE CONDITION DO EXPRESSION END )                                       |                                |            |     |     |     |     |     |     |     |     |     |     |     |     |     |                          |      |      |     |                          |     |     |           |
| CONDITION          | ( OPERAND OPERAND COMPARISON )                                              |                                |            |     |     |     |     |     |     |     |     |     |     |     |     |     |                          |      |      |     |                          |     |     |           |
| COMPARISON         |                                                                             |                                |            |     |     |     |     |     |     |     | >   | <   | ==  | !=  | >=  | <=  |                          |      |      |     |                          |     |     |           |

## Exemplo de Árvore Sintática

Entrada: `(5 3 +)`

```
PROGRAM
└── STATEMENT_LIST
    └── STATEMENT
        └── EXPRESSION
            ├── (
            ├── EXPRESSION_CONTENT
            │   ├── OPERAND
            │   │   └── NUMBER: 5
            │   ├── OPERAND
            │   │   └── NUMBER: 3
            │   └── OPERATOR
            │       └── +
            └── )
```

## Exemplo com Estrutura de Controle

Entrada: `(IF (5 3 >) THEN (10 2 +) ELSE (5 2 -) END)`

```
PROGRAM
└── STATEMENT_LIST
    └── STATEMENT
        └── CONTROL_STRUCTURE
            └── IF_STATEMENT
                ├── (
                ├── IF
                ├── CONDITION
                │   ├── (
                │   ├── OPERAND: 5
                │   ├── OPERAND: 3
                │   ├── COMPARISON: >
                │   └── )
                ├── THEN
                ├── EXPRESSION
                │   ├── (
                │   ├── OPERAND: 10
                │   ├── OPERAND: 2
                │   ├── OPERATOR: +
                │   └── )
                ├── ELSE
                ├── EXPRESSION
                │   ├── (
                │   ├── OPERAND: 5
                │   ├── OPERAND: 2
                │   ├── OPERATOR: -
                │   └── )
                ├── END
                └── )
```

## Árvore Sintática da Última Execução

Arquivo processado: `teste1.txt`

```
PROGRAM (non_terminal)
  STATEMENT_LIST (non_terminal)
  STATEMENT (non_terminal)
  EXPRESSION (non_terminal)
  EXPRESSION_CONTENT (non_terminal)
  OPERAND (non_terminal)
  OPERAND (non_terminal)
  OPERATOR (non_terminal)
  STATEMENT_LIST (non_terminal)
  STATEMENT (non_terminal)
  EXPRESSION (non_terminal)
  EXPRESSION_CONTENT (non_terminal)
  OPERAND (non_terminal)
  OPERAND (non_terminal)
  OPERATOR (non_terminal)
  [... mais nós da árvore ...]
```

## Características do Parser

1. **Tipo**: Descendente Recursivo LL(1)
2. **Lookahead**: 1 token
3. **Conflitos**: Nenhum (gramática determinística)
4. **Recuperação de Erros**: Reporta erro e encerra análise
5. **Estruturas Suportadas**:
   - Expressões aritméticas em RPN
   - Comandos especiais (RES, MEM)
   - Estruturas de decisão (IF-THEN-ELSE-END)
   - Laços de repetição (WHILE-DO-END)
   - Expressões aninhadas sem limite

## Observações

- A gramática evita ambiguidades através do uso de lookahead
- O parser usa backtracking limitado para diferenciar IF/WHILE de expressões normais
- Todas as estruturas devem estar entre parênteses
- As condições em IF e WHILE seguem o padrão RPN: `(operando1 operando2 operador_comparação)`
