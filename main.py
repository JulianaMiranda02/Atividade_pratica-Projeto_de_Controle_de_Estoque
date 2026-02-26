from datetime import datetime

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
    print("3 - Consultar produto")
    print("4 - Saida do produto")
    print("5 - Deletar produto")
    print("6 - Sair do programa")

lista_produtos = []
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


    elif opcao == 3:
        nomeBusca = input("Digite o nome do produto que deseja consultar: ").lower()

        for i in range(0, len(lista_produtos)):
            if lista_produtos[i].nomeProduto.lower() == nomeBusca:
                lista_produtos[i].MostrarProduto()
                break
            else:
                print("Produto não encontrado.")



    elif opcao == 6:
        print("Saindo do programa, muito obrigado volte sempre!")
        break
    else:
        print('opção invalida tenta novamente')








