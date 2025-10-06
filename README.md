# Analisador Sintático

## Informações do Projeto

**Instituição:** PUCPR  
**Ano:** 2025  
**Professor:** Frank

**Desenvolvedor:**

- Matheus Scabia - mhscabia

---

## Descrição do Projeto

Este projeto implementa um analisador sintático (parser) para uma linguagem de programação simplificada que utiliza notação polonesa reversa (RPN). O analisador é implementado como um parser descendente recursivo do tipo LL(1).

### Características da Linguagem

A linguagem suporta:

- **Operadores Aritméticos:**

  - Adição: `+` (ex.: `(A B +)`)
  - Subtração: `-` (ex.: `(A B -)`)
  - Multiplicação: `_` (ex.: `(A B _)`)
  - Divisão Real: `|` (ex.: `(A B |)`)
  - Divisão Inteira: `/` (ex.: `(A B /)`)
  - Resto da Divisão: `%` (ex.: `(A B %)`)
  - Potenciação: `^` (ex.: `(A B ^)`)

- **Comandos Especiais:**

  - `(N RES)`: Retorna o resultado da expressão N linhas anteriores
  - `(V MEM)`: Armazena o valor V em uma memória chamada MEM
  - `(MEM)`: Retorna o valor armazenado em MEM

- **Estruturas de Controle:**
  - **Tomada de Decisão:** `(IF (condição) THEN (expressão1) ELSE (expressão2) END)`
  - **Laços de Repetição:** `(WHILE (condição) DO (expressão) END)`

## Instruções de Compilação e Execução

### Pré-requisitos

- Python 3.7 ou superior
- Nenhuma dependência externa necessária

### Compilação

O projeto não requer compilação, pois é escrito em Python. Certifique-se de que o Python está instalado e acessível via linha de comando.

### Execução

```bash
python analisador_sintatico.py <arquivo_teste>
```

**Exemplos:**

```bash
python analisador_sintatico.py teste1.txt
python analisador_sintatico.py teste2.txt
python analisador_sintatico.py teste3.txt
```

### Arquivos de Teste

O projeto inclui os seguintes arquivos de teste:

- `teste1.txt`: Operações básicas e comandos especiais
- `teste2.txt`: Expressões aninhadas e estruturas de controle
- `teste3.txt`: Casos complexos e operações avançadas
- `teste_erro.txt`: Casos com erros sintáticos para validação

## Sintaxe das Estruturas de Controle

### Tomada de Decisão (IF)

```
(IF (operando1 operando2 operador_comparação) THEN (expressão1) ELSE (expressão2) END)
```

**Exemplo:**

```
(IF (5 3 >) THEN (10 2 +) ELSE (5 2 -) END)
```

### Laços de Repetição (WHILE)

```
(WHILE (operando1 operando2 operador_comparação) DO (expressão) END)
```

**Exemplo:**

```
(WHILE (X 0 >) DO (X 1 -) END)
```

### Operadores de Comparação

- `>`: Maior que
- `<`: Menor que
- `==`: Igual a
- `!=`: Diferente de
- `>=`: Maior ou igual a
- `<=`: Menor ou igual a

## Saída do Programa

O programa gera:

1. **Lista de tokens** identificados no arquivo
2. **Status da análise sintática** (sucesso ou erro)
3. **Derivação** da gramática
4. **Árvore sintática** em formato texto
5. **Arquivo JSON** com a árvore sintática

## Tratamento de Erros

O analisador detecta e reporta os seguintes tipos de erros:

- Tokens não reconhecidos
- Parênteses não balanceados
- Operadores faltando
- Estruturas de controle malformadas
- Sintaxe inválida

As mensagens de erro incluem a linha e coluna onde o erro foi detectado.
