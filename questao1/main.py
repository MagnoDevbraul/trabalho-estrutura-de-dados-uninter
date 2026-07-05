
# /////////////////////////////////////////////////////
# UNINTER - Análise e Desenvolvimento de Sistemas
# Disciplina: Estrutura de Dados
# Atividade Prática - Questão 1
#
# Aluno: Magno Walério Alves Ferreira
# RU: 4758995
# /////////////////////////////////////////////////////

from lista_encadeada import ListaEncadeada

# exibe o menu principal do sistema
def menu():

    fila_triagem = ListaEncadeada()

    while True:

        print("\n" + "\u2554" + "\u2550" * 32 + "\u2557")
        print("\u2551       SISTEMA DE TRIAGEM       \u2551")
        print("\u2551" + "\u2550" * 32 + "\u2551")
        print("\u2551 1 - Registrar paciente         \u2551")
        print("\u2551 2 - Mostrar paciente na fila   \u2551")
        print("\u2551 3 - Chamar paciente            \u2551")
        print("\u2551 4 - Sair                       \u2551")
        print("\u255a" + "\u2550" * 32 + "\u255d")

        opcao = input("Escolha uma opção: ")

        # adiciona um novo pacient na fila
        if opcao == "1":
            fila_triagem.inserir()

        # exibe todos os pacientes da fila
        elif opcao == "2":
            fila_triagem.imprimirListaEspera()

        # chama o próximo paciente para atendimento
        elif opcao == "3":
            fila_triagem.atenderPaciente()

        # finaliza o programa
        elif opcao == "4":
            print("Sistema encerrado.")
            break

        else:
            print("Opção inválida")


# inicia o sistema
if __name__ == "__main__":
    menu()
