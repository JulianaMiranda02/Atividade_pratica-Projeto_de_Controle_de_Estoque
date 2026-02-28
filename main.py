# Importa a biblioteca para trabalhar com data e hora
from datetime import datetime

# CLASSE PARA REGISTRAR ENTRADA
class RegistroEntrada:
    def __init__(self, id_Produto:int, quantidade:int, responsavel:str):
        self.id_Produto : int = id_Produto # Guarda o ID do produto
        self.quantidade: int = quantidade  # Guarda a quantidade que entrou
        self.data = datetime.now()         # Guarda data e hora atual
        self.responsavel: str = responsavel  # Guarda nome do responsável

# Método mostrar os dados do registro
    def MostrarRegistro(self):
        print()
        print("==== REGISTO DE ENTRADA ====")
        print(f'ID do Produto: {self.id_Produto}')
        print(f'Quantidade que entrou: {self.quantidade}')
        print(f'Data: {self.data}')
        print(f'Responsavel: {self.responsavel}')

# CLASSE PARA REGISTRAR SAÍDA
class RegistroSaida:
    def __init__(self, id_Produto:int, quantidade:int, responsavel:str):
        self.id_Produto : int = id_Produto
        self.quantidade: int = quantidade
        self.data = datetime.now()
        self.responsavel: str = responsavel

    def MostrarRegistro(self):
        print()
        print("==== REGISTO DE SAIDA ====")
        print(f'ID do Produto: {self.id_Produto}')
        print(f'Quantidade que saiu: {self.quantidade}')
        print(f'Data: {self.data}')
        print(f'Responsavel: {self.responsavel}')


class Produto:

# Construtor da classe Produto
    def __init__(self, id_Produto:int, nomeProduto:str, quantidadeProduto:int, responsavel:str):
        self.id_Produto : int = id_Produto
        self.nomeProduto : str = nomeProduto
        self.quantidadeProduto: int = quantidadeProduto
        self.dataCadastro = datetime.now()
        self.responsavel: str = responsavel

# Método para mostrar informações do produto
    def MostrarProduto(self):
        print()
        print("==== PRODUTO ====")
        print(f'ID: {self.id_Produto}')
        print(f'Nome do Produto: {self.nomeProduto}')
        print(f'Quantidade disponivel: {self.quantidadeProduto}')
        print(f'Data: {self.dataCadastro}')
        print(f'Responsavel: {self.responsavel}')

# FUNÇÃO MENU
def MostrarMenu():
    print("==== MENU ====")
    print("1 - Cadastrar produto")
    print("2 - Registrar entrada do produto")
    print("3 - Consultar produtos")
    print("4 - Registrar saida do produto")
    print("5 - Consultar todas entradas de produtos ")
    print("6 - Consultar todas saídas de produtos")
    print("7 - Sair do programa")


# LISTAS PARA ARMAZENAR DADOS
lista_produtos = []                # Guarda todos os produtos cadastrados
lista_registros_de_entrada = []    # Guarda todos os registros de entrada
lista_registros_de_saida = []      # Guarda todos os registros de saída
registro_Id = 0                    # Contador automático para ID

while True:  # LOOP PRINCIPAL DO SISTEMA
    MostrarMenu()  # Mostra o menu
    opcao = int(input("Escolha uma opcao: ex: 1 etc   "))

    # OPÇÃO 1 - CADASTRAR PRODUTO
    if opcao == 1:
        registro_Id += 1   # Aumenta o ID automaticamente

        nomeProduto = input("Digite o nome do produto:  ")
        quantidadeProduto = int(input("Digite a quantidade do produto: "))
        responsavel = input("Digite o nome do responsavel: ")

        # Cria objeto Produto
        produto = Produto(registro_Id, nomeProduto, quantidadeProduto, responsavel)

        # Adiciona na lista
        lista_produtos.append(produto)

        print("Produto cadastrado com sucesso")

    # OPÇÃO 2 - REGISTRAR ENTRADA
    elif opcao == 2:

        nomeProdutoBusca = input("Digite o nome do produto:  ")
        qts = int(input("Digite a quantidade  de entrada do produto: "))
        nomeResponsavel = input("Digite o nome do responsavel:  ")

        for produto in lista_produtos:
            if produto.nomeProduto.lower() == nomeProdutoBusca.lower():
                produto.quantidadeProduto += qts  # Soma quantidade no estoque

                registro_entrada = RegistroEntrada(produto.id_Produto,qts,nomeResponsavel) # Cria registro de entrada
                lista_registros_de_entrada.append(registro_entrada)  # Guarda o registro

                print(f'Entrada registrada com sucesso!')
                print(f'Total disponível agora: {produto.quantidadeProduto}')
                break
            else:
                print("Produto não encontrado.")

    # OPÇÃO 3 - CONSULTAR PRODUTO
    elif opcao == 3:

        nomeBusca = input("Digite o nome do produto que deseja consultar: ").lower()

        for produto in lista_produtos:
            if produto.nomeProduto.lower() == nomeBusca:
                produto.MostrarProduto()
                break
            else:
                print("Produto não encontrado.")

    # OPÇÃO 4 - REGISTRAR SAÍDA
    elif opcao == 4:
        nomeProdutoSaida = input("Digite o nome do produto:")
        qts = int(input("Digite a quantidade de saida do produto:"))
        nomeResponsavelSaida = input("Digite o nome do responsavel da saida: ")

        for produto in lista_produtos:
            if produto.nomeProduto.lower() == nomeProdutoSaida.lower():

                # Verifica se tem estoque suficiente
                if qts <= produto.quantidadeProduto:

                    # Subtrai do estoque
                    produto.quantidadeProduto -= qts

                    # Cria registro de saída
                    registro_saida = RegistroSaida(produto.id_Produto, qts, nomeResponsavelSaida)
                    lista_registros_de_saida.append(registro_saida)  # Guarda registro

                    print(f'Saida registrada com sucesso!')
                    print(f'Total disponível agora: {produto.quantidadeProduto}')
                else:
                    print('Produto não disponível em estoque')

                break
            else:
                print("Produto não encontrado.")

    # OPÇÃO 5 - VER TODAS ENTRADAS
    elif opcao == 5:
        if len(lista_registros_de_entrada) == 0:
            print("Não existe entrada no momento")

        for registro_entrada in lista_registros_de_entrada:
            registro_entrada.MostrarRegistro()

    # OPÇÃO 6 - VER TODAS SAÍDAS
    elif opcao == 6:
        if len(lista_registros_de_saida) == 0:
            print("Não existe saida no momento")

        for registro_saida in lista_registros_de_saida:
            registro_saida.MostrarRegistro()

    # OPÇÃO 7 - SAIR
    elif opcao == 7:
        print("Saindo do programa, muito obrigado volte sempre!")
        break
    else:
        print('opção invalida tenta novamente')










