
# /////////////////////////////////////////////////////
# UNINTER - Análise e Desenvolvimento de Sistemas  
# Disciplina: Estrutura de Dados
# Atividade Prática - Questão 1
#
# Aluno: Magno Walério Alves Ferreira
# RU: 4758995 
# //////////////////////////////////////////////////////

# representa um paciente na lista
class Nodo:

    def __init__(self, numero, cor):

        # armazena o número e a cor do cartão do paciente
        self.numero = numero
        self.cor = cor

    # refere-se ao próximo paciente da fila
        self.proximo = None
