
# //////////////////////////////////////////////////////////
# UNINTER - Análise e Desenvolvimento de Sistemas
# Disciplina: Estrutura de Dados
# Atividade Prática - Questão 2
#
# Aluno: Magno Walério Alves Ferreira
# RU: 4758995
# ////////////////////////////////////////////////////////////

# representa um estado armazenado na Lista Encadeada
class Nodo:

    def __init__(self, sigla, nome_estado):

        # sigla do estado
        self.sigla = sigla

        # nome completo do estado
        self.nome_estado = nome_estado

        # ponteiro para o próximo nodo da lista
        self.proximo = None
