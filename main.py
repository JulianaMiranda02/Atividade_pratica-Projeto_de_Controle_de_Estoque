from datetime import datetime

# Classes de RegistroEntrada e RegistroSaida vao ter os mesmos atributos
# idProduto, quantidade (que entrou ou saiu), data e o responsavel

class RegistroEntrada:
    def __init__(self, id_Produto:int, quantidade:int, responsavel:str):
        self.id_Produto : int = id_Produto
        self.quantidade: int = quantidade
        self.data = datetime.now()
        self.responsavel: str = responsavel

    def MostrarRegistro(self):
        print()
        print("==== REGISTO DE ENTRADA ====")
        print(f'ID: {self.id_Produto}')
        print(f'Quantidade que entrou: {self.quantidade}')
        print(f'Data: {self.data}')
        print(f'Responsavel: {self.responsavel}')

class RegistroSaida:
    def __init__(self, id_Produto:int, quantidade:int, responsavel:str):
        self.id_Produto : int = id_Produto
        self.quantidade: int = quantidade
        self.data = datetime.now()
        self.responsavel: str = responsavel

    def MostrarRegistro(self):
        print()
        print("==== REGISTO DE SAIDA ====")
        print(f'ID: {self.id_Produto}')
        print(f'Quantidade que saiu: {self.quantidade}')
        print(f'Data: {self.data}')
        print(f'Responsavel: {self.responsavel}')


class Produto:
    def __init__(self, id_Produto:int, nomeProduto:str, quantidadeProduto:int, responsavel:str):
        self.id_Produto : int = id_Produto
        self.nomeProduto : str = nomeProduto
        self.quantidadeProduto: int = quantidadeProduto
        self.dataCadastro = datetime.now()
        self.responsavel: str = responsavel

    def MostrarProduto(self):
        print()
        print("==== PRODUTO ====")
        print(f'ID: {self.id_Produto}')
        print(f'Nome do Produto: {self.nomeProduto}')
        print(f'Quantidade disponivel: {self.quantidadeProduto}')
        print(f'Data: {self.dataCadastro}')
        print(f'Responsavel: {self.responsavel}')


def MostrarMenu():
    print("==== MENU ====")
    print("1 - Cadastrar produto")
    print("2 - Registrar entrada do produto")
    print("3 - Consultar produtos")
    print("4 - Registrar saida do produto")
    print("5 - Sair do programa")
    # PRECISO FAZER AS OPÇÕES DE MOSTRAR TODOS OS ITEMS DA LISTA DE ENTRADA E DA LISTA DE SAIDA
    # NESSAS OPCOES EU PRECISO PERCORRER A LISTA E PARA CADA OBJETO DA LISTA EU VOU CHAMAR A FUNCAO MostrarRegistro

lista_produtos = []
lista_registros_de_entrada = []
lista_registros_de_saida = []
registro_Id = 0

while True:
    MostrarMenu()
    opcao = int(input("Escolha uma opcao: ex: 1 etc   "))

    if opcao == 1:
        registro_Id += 1

        nomeProduto = input("Digite o nome do produto:  ")
        quantidadeProduto = int(input("Digite a quantidade do produto: "))
        responsavel = input("Digite o nome do responsavel: ")

        produto = Produto(registro_Id, nomeProduto, quantidadeProduto, responsavel)

        lista_produtos.append(produto)

        print("Produto cadastrado com sucesso")

    elif opcao == 2:

        nomeProdutoBusca = input("Digite o nome do produto:  ")
        qts = int(input("Digite a quantidade  de entrada do produto: "))
        nomeResponsavel = input("Digite o nome do responsavel:  ")

        for produto in lista_produtos:
            if produto.nomeProduto.lower() == nomeProdutoBusca.lower():
                produto.quantidadeProduto += qts

                registro_entrada = RegistroEntrada(produto.id_Produto,qts,nomeResponsavel)
                lista_registros_de_entrada.append(registro_entrada)

                print(f'Entrada registrada com sucesso!')
                print(f'Total disponível agora: {produto.quantidadeProduto}')
                break
            else:
                print("Produto não encontrado.")

    elif opcao == 3:

        nomeBusca = input("Digite o nome do produto que deseja consultar: ").lower()

        for produto in lista_produtos:
            if produto.nomeProduto.lower() == nomeBusca:
                produto.MostrarProduto()
                break
            else:
                print("Produto não encontrado.")

    elif opcao == 4:
        nomeProdutoSaida = input("Digite o nome do produto:")
        qts = int(input("Digite a quantidade de saida do produto:"))
        nomeResponsavelSaida = input("Digite o nome do responsavel da saida: ")

        for produto in lista_produtos:
            if produto.nomeProduto.lower() == nomeProdutoSaida.lower():
                if qts <= produto.quantidadeProduto:
                    produto.quantidadeProduto -= qts

                    registro_saida = RegistroSaida(produto.id_Produto, qts, nomeResponsavelSaida)
                    lista_registros_de_saida.append(registro_saida)

                    print(f'Saida registrada com sucesso!')
                    print(f'Total disponível agora: {produto.quantidadeProduto}')
                else:
                    print('Produto não disponível em estoque')

                break
            else:
                print("Produto não encontrado.")

    elif opcao == 5:
        print("Saindo do programa, muito obrigado volte sempre!")
        break
    else:
        print('opção invalida tenta novamente')








