
# /////////////////////////////////////////////////////
# UNINTER - Análise e Desenvolvimento de Sistemas
# Disciplina: Estrutura de Dados
# Atividade Prática - Questão 1
#
# Aluno: Magno Walério Alves Ferreira
# RU: 4758995
# //////////////////////////////////////////////////////

from nodo import Nodo

# representa a fila de pacientes utilizando lista encadeada simples
class ListaEncadeada:

    def __init__(self):
        self.head = None

    # controla a numeração automática dos cartões
        self.proximo_verde = 1
        self.proximo_amarelo = 201

    # insere um paciente com cartão verde no final da fila
    def inserirSemPrioridade(self, nodo):

        paciente_atual = self.head

        while paciente_atual.proximo is not None:
            paciente_atual = paciente_atual.proximo

        paciente_atual.proximo = nodo

    # mantém todos os pacientes com cartão amarelos antes dos cartões verdes
    def inserirComPrioridade(self, nodo):

        if self.head is None:
            self.head = nodo
            return

        if self.head.cor == "V":
            nodo.proximo = self.head
            self.head = nodo
            return

        paciente_atual = self.head

        # percorre todos os pacientes amarelos antes de inserir o novo
        while paciente_atual.proximo is not None and paciente_atual.proximo.cor == "A":
            paciente_atual = paciente_atual.proximo

        nodo.proximo = paciente_atual.proximo
        paciente_atual.proximo = nodo

    # gera automaticamente o cartão e adiciona o paciente à fila
    def inserir(self):

        while True:

            cor = input("Digite a cor do cartão (A/V): ").upper()

            if cor in ("A", "V"):
                break

            print("Cor inválida. Digite 'A' para Amarelo ou 'V' para Verde.")

        if cor == "V":
            numero = self.proximo_verde
            self.proximo_verde += 1
        else:
            numero = self.proximo_amarelo
            self.proximo_amarelo += 1

        novo_nodo = Nodo(numero, cor)

        # se a fila estiver vazia, o novo paciente será o primeiro da fila
        #  caso contrário, será inserido conforme a prioridade do cartão
        if self.head is None:
            self.head = novo_nodo

        elif cor == "V":
            self.inserirSemPrioridade(novo_nodo)

        else:
            self.inserirComPrioridade(novo_nodo)

        print("Paciente cadastrado com sucesso! ")
        print(f"Cartão gerado: {cor}{numero} ")

    # exibe todos os pacientes da fila de espera,
    # com seus respectivos cartões
    def imprimirListaEspera(self):

        if self.head is None:

            print("\n" + "\u2554" + "\u2550" * 25 + "\u2557")
            print("\u2551       FILA VAZIA        \u2551")
            print("\u255a" + "\u2550" * 25 + "\u255d")
            return

        # definindo tamanho padrão da tabela
        largura_interna = 34  
        paciente_atual = self.head

        # topo da tabela
        print("\n" + "\u2554" + "\u2550" * largura_interna + "\u2557")

        # centralização do título
        print(f"\u2551" + " " * 9 + "LISTA DE ESPERA" + " " * 10 + "\u2551")

        # linha interna
        print("\u2560" + "\u2550" * largura_interna + "\u2563")

        # corpo da tabela (pacientes)
        while paciente_atual is not None:
            dados_paciente = f"Cartão: {paciente_atual.cor}{paciente_atual.numero}"

            # alinhando a palavra cartão à esquerda
            texto_paciente = f"{dados_paciente:<14}"

            # calcula o total de espaços em branco
            total_espacos = largura_interna - len(texto_paciente)

            # dividindo os espaços em branco em partes iguais
            margem_esquerda = total_espacos // 2

            # a margem direita pega o resto (se o total for ímpar, evita que a tabela quebre)
            margem_direita = total_espacos - margem_esquerda

            # gera os espaços necessários para centralizar o texto
            espacos_esq = " " * margem_esquerda
            espacos_dir = " " * margem_direita

            # centraliza o texto na tabela
            print(f"\u2551{espacos_esq}{texto_paciente}{espacos_dir}\u2551")

            # avança para o próximo paciente da fila
            paciente_atual = paciente_atual.proximo

        # fim da tabela
        print("\u255a" + "\u2550" * largura_interna + "\u255d")

    # remove o primeiro paciente da fila para atendimento
    def atenderPaciente(self):

        if self.head is None:
            print("\nNão há pacientes aguardando.")
            return

        paciente = self.head

        print(
            "\nChamando paciente "
            f"cartão {paciente.cor}{paciente.numero}"
        )

    # o segundo paciente da fila passa ser o primeiro
        self.head = self.head.proximo
