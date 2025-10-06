import sys
from analisador_lexico import lerTokens
from gramatica import construirGramatica
from parser_ll1 import parsear
from arvore_sintatica import gerarArvore, imprimirArvore, salvarArvore


def main():
    if len(sys.argv) != 2:
        print("Uso: python analisador_sintatico_simples.py <arquivo_teste>")
        sys.exit(1)

    arquivo_teste = sys.argv[1]

    try:
        print(
            f"=== Analisador Sintático - Processando arquivo: {arquivo_teste} ===\n")

        print("1. Lendo tokens...")
        tokens = lerTokens(arquivo_teste)
        print(f"Total de tokens: {len(tokens)}\n")

        print("2. Construindo gramática e tabela LL(1)...")
        grammar_data = construirGramatica()
        print("Gramática construída com sucesso!\n")

        print("3. Executando análise sintática...")
        sucesso, derivacao, erro = parsear(
            tokens, grammar_data['parsing_table'])

        if sucesso:
            print("[OK] Análise sintática bem-sucedida!")
            print(f"Derivação: {' -> '.join(derivacao)}")
        else:
            print(f"[ERRO] Erro sintático: {erro}")
            return

        print("\n4. Gerando árvore sintática...")
        arvore = gerarArvore(derivacao)
        print("Árvore sintática gerada!")

        print("\n5. Árvore sintática:")
        print(imprimirArvore(arvore))

        arquivo_arvore = arquivo_teste.replace('.txt', '_arvore.json')
        salvarArvore(arvore, arquivo_arvore)
        print(f"Árvore salva em: {arquivo_arvore}")

        print("\n=== Análise concluída com sucesso! ===")

    except Exception as e:
        print(f"Erro: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
