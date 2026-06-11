import pickle
from produto import Produto
from cliente import Cliente

class Pedido:
    def __init__(self) -> None:
        self.historico :list = self.carregar_dados_historico()
        self.produtos :dict = self.carregar_dados_produtos() ##todos os meus pordutos estão aqui
        
    def salvar_produtos(self):
        with open("produtos.pkl", "wb") as arq:
            dados = {"produtos": self.produtos, "contID": Produto.contID}
            pickle.dump(dados, arq)
    
    def carregar_dados_produtos(self):
        try:
            with open("produtos.pkl", "rb") as arq:
                dados = pickle.load(arq)
                self.produtos = dados["produtos"]
                Produto.contID = dados["contID"]
                return self.produtos
        except FileNotFoundError:
            return {}

    def salvar_historico(self):
        with open("historico.pkl", "wb") as arq:
            pickle.dump(self.historico, arq)

    def carregar_dados_historico(self):
        try:
            with open("historico.pkl", "rb") as arq:
                return pickle.load(arq)
        except FileNotFoundError:
            return []     
      

    def cadastrar_produto(self):
        try:
            nome = str(input("Nome do produto: ")).strip().lower()
            for produto in self.produtos.values():
                if produto.nome.lower() == nome:
                    print("Já existe um produto com esse nome!")
                    return
    
            preco = float(input("Qual o valor do produto unitário: "))
            estoque = int(input("Quantos tem em estoque: "))
            produto = Produto(nome, preco, estoque) ## criando o objeto
            self.produtos[produto.id] = produto     ## dicionario[chave]=valor
            self.salvar_produtos()
            print("produto cadastrado!")
        except ValueError as erro:
            print(f"Erro: {erro}")

    def alterar_produto(self):
        self.mostrar_produtos()
        try:
            id = int(input("Qual o id do produto que quer alterar? "))
            if id <1 and id > len(self.produtos):
                print(" Esse ID não existe!")
        except ValueError as erro:
            print(erro)
            return
        
        produto = self.produtos.get(id)
        if produto is None:
            print("Código não encontrado.")
            return
        print("Deixe em branco para manter o valor atual.")
        novo_nome = str(input(f"Nome [{produto.nome}]: "))
        if novo_nome:
            produto.nome = novo_nome
        novo_preco = float(input(f"Preço [{produto.preco}]: "))
        if novo_preco:
            produto.preco = novo_preco
        novo_estoque = int(input(f"Estoque [{produto.estoque}]: "))
        if novo_estoque:
            produto.estoque = novo_estoque
        self.salvar_produtos()
        print("Produto atualizado com sucesso!")


    def mostrar_produtos(self):
        for produto in self.produtos.values():
            print(produto)

    def calcular_subtotal(self, produto: Produto, quantidade: int):
        return produto.preco * quantidade


    def comprar_produtos(self, cliente: Cliente):
        print(f"{cliente.nome} está comprando...")
        itens_pedido = []
        total = 0

        while True:
            codigo = int(input("Digite o código do produto comprado [0 para]: "))
            if codigo == 0:
                break
            
            if codigo not in self.produtos:
                print("Produto não existe.")
                continue  ## volta para o começo
            
            produto = self.produtos[codigo]
            quant = int(input("Digite a quantidade desejada: "))

            if not produto.tem_estoque(quant):
                print("Estoque insuficiente.")
                continue
            produto.diminuir_estoque(quant)
            
            subtotal = self.calcular_subtotal(produto, quant)
            total += subtotal

            itens_pedido.append((produto, quant, subtotal)) ## produto = object

            print("Produto escolhido com sucesso.")

            seguir = input("Quer continuar? [S/N] ").upper()
            if seguir != "S":
                break
        itens_formatados = []
        for p, quant, subtotal in itens_pedido:
            itens_formatados.append((p.id, p.nome, p.preco, quant, subtotal))

        pedidoSem = {"itens": itens_pedido, "total": total}
        pedidoCom = {"cpf": cliente.cpf, 
                     "itens": itens_formatados, 
                     "total": total}

        self.historico.append(pedidoCom)
        self.salvar_historico()
        cliente.lista_pedidos.append(pedidoSem)
        self.salvar_produtos()
        print("Compra finalizada!")



    def historico_compra_loja(self, gerenciador_cliente):
        if len(self.historico) == 0:
            print("Não foi realizada nenhuma compra no sistema!")
        else:    
            print("~~~~~~~ HISTÓRICO DE COMPRAS ~~~~~~~")
            for pedido in self.historico:
                cliente = gerenciador_cliente.clientes.get(pedido["cpf"]) # como n uso mais o objeto eu preciso buscar ele em algum lugar
                ### Pega o CPF que está no histórico e procura esse mesmo CPF no dicionário de clientes que está na classe gerenciar_clientes
                print(f"Cliente: {cliente.nome} | Total: {pedido["total"]:.2f}")
                for id_produto, nome, preco, quant, subtotal in pedido["itens"]:
                    print(f"{id_produto} | {nome:<15} | {preco:.2f} | {quant} | R${subtotal:.2f}")
                print("-"*60)   
