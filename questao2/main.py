
# ////////////////////////////////////////////////////
# UNINTER - Análise e Desenvolvimento de Sistemas
# Disciplina: Estrutura de Dados
# Atividade Prática - Questão 2
#
# Aluno: Magno Walério Alves Ferreira
# RU: 4758995
# ////////////////////////////////////////////////////

from tabela_hash import TabelaHash


# executa o programa principal
def main():

    # cria uma nova tabela hash
    tabela_estados = TabelaHash()

    # exibe a tabela antes de inserir qualquer estado
    tabela_estados.imprimir(
        "TABELA HASH ANTES DE INSERIR OS ESTADOS"
    )

    # realiza a inserção dos estados brasileiros e do Distrito Federal
    tabela_estados.carregar_estados()

    # exibe a tabela após as inserções
    tabela_estados.imprimir(
        "TABELA HASH APÓS INSERÇÃO DOS ESTADOS"
    )

    # adiciona o estado fictício
    tabela_estados.inserir_estado_ficticio()

    print("\nEstado fictício inserido: ")
    print("Sigla: MF")
    print("Nome: Magno Walério Alves Ferreira")

    # exibe a tabela atualizada
    tabela_estados.imprimir(
        "TABELA HASH APÓS INSERÇÃO DO ESTADO FICTÍCIO"
    )


# inicia a execução do programa
if __name__ == "__main__":
    main()
