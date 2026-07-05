
# /////////////////////////////////////////////////////
# UNINTER - Análise e Desenvolvimento de Sistemas
# Disciplina: Estrutura de Dados
# Atividade Prática - Questão 2
#
# Aluno: Magno Walério Alves Ferreira
# RU: 4758995
# /////////////////////////////////////////////////////

from lista_encadeada import ListaEncadeada


# representa uma tabela hash com 10 posições
class TabelaHash:

    def __init__(self):

        # cria uma tabela hash com 10 posições inicialmente vazias
        self.tabela = [None] * 10

    # calcula a posição onde o estado será armazenado
    def funcao_hash(self, sigla):

        sigla = sigla.upper()

        # de acordo com o enunciado
        # O Distrito Federal sempre ocupa a posição 7
        if sigla == "DF":
            return 7

        # soma os valores ASCII das duas letras da sigla
        valor_ascii = ord(sigla[0]) + ord(sigla[1])

        # retorna o resto da divisão por 10 para obter a posição na tabela
        return valor_ascii % 10

    # insere um estado na posição calculada pela função hash
    def inserir(self, sigla, nome_estado):

        posicao = self.funcao_hash(sigla)

        # caso a posição esteja vazia, cria uma nova lista encadeada
        if self.tabela[posicao] is None:
            self.tabela[posicao] = ListaEncadeada()

        # insere o estado no início da lista
        self.tabela[posicao].inserir(sigla, nome_estado)

    # Exibe todo o conteúdo da tabela hash
    def imprimir(self, titulo):

        largura = 50
        # topo da tabela
        print("\n" + "╔" + "═" * (largura + 2) + "╗")
        print(f"║ {titulo.center(largura)} ║")
        print("╠" + "═" * (largura + 2) + "╣")

        # percorre todas as posições da tabela
        for indice in range(10):

            linha = f"{indice}: "

            if self.tabela[indice] is None:

                linha += "None"

            else:

                estado_atual = self.tabela[indice].head
                estados = []

                while estado_atual is not None:

                    estados.append(estado_atual.sigla)
                    estado_atual = estado_atual.proximo

                linha += " -> ".join(estados)
                linha += " -> None"

            print(f"║ {linha.ljust(largura)} ║")

        # fim da tabela
        print("╚" + "═" * (largura + 2) + "╝")

    # adiciona todos os estados brasileiros e o Distrito Federal
    def carregar_estados(self):

        estados = [

            ("AC", "Acre"),
            ("AL", "Alagoas"),
            ("AP", "Amapá"),
            ("AM", "Amazonas"),
            ("BA", "Bahia"),
            ("CE", "Ceará"),
            ("DF", "Distrito Federal"),
            ("ES", "Espírito Santo"),
            ("GO", "Goiás"),
            ("MA", "Maranhão"),
            ("MT", "Mato Grosso"),
            ("MS", "Mato Grosso do Sul"),
            ("MG", "Minas Gerais"),
            ("PA", "Pará"),
            ("PB", "Paraíba"),
            ("PR", "Paraná"),
            ("PE", "Pernambuco"),
            ("PI", "Piauí"),
            ("RJ", "Rio de Janeiro"),
            ("RN", "Rio Grande do Norte"),
            ("RS", "Rio Grande do Sul"),
            ("RO", "Rondônia"),
            ("RR", "Roraima"),
            ("SC", "Santa Catarina"),
            ("SP", "São Paulo"),
            ("SE", "Sergipe"),
            ("TO", "Tocantins")

        ]

        # percorre a lista de estados realizando todas as inserções
        for sigla, nome in estados:
            self.inserir(sigla, nome)

    # adiciona o estado fictício solicitado na atividade
    def inserir_estado_ficticio(self):

        self.inserir(
            "MF",
            "Magno Walério Alves Ferreira"
        )
