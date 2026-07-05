
# ////////////////////////////////////////////////////////
# UNINTER - Análise e Desenvolvimento de Sistemas
# Disciplina: Estrutura de Dados
# Atividade Prática - Questão 2
#
# Aluno: Magno Walério Alves Ferreira
# RU: 4758995
# //////////////////////////////////////////////////////////

from nodo import Nodo


# cada posição da Tabela Hash representa uma lista encadeada de estados
class ListaEncadeada:

    def __init__(self):

        # referência para o primeiro nodo da lista encadeada
        self.head = None

    # Insere um novo estado sempre no início da lista
    def inserir(self, sigla, nome_estado):

        novo_nodo = Nodo(sigla, nome_estado)

        # O novo nodo aponta para o antigo primeiro elemento da lista
        novo_nodo.proximo = self.head

        # O novo nodo passa a ser o primeiro da lista
        self.head = novo_nodo

    # Exibe todos os estados armazenados na lista
    def imprimir(self):

        if self.head is None:
            print("None", end="")
            return

        estado_atual = self.head

        # percorre todo os estados armazenados na lista
        while estado_atual is not None:

            print(estado_atual.sigla, end="")

            # imprime a seta somente quando existir outro estado
            if estado_atual.proximo is not None:
                print(" -> ", end="")

            estado_atual = estado_atual.proximo
