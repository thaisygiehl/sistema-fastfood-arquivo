from cliente import Cliente
import pickle
class GerenciadorCliente:
    def __init__(self, gerenciador_pedido):
        self.clientes :dict = self.carregar_dados_clientes() ##todos os meus clientes (f.objeto) estão aqui e suas respectivas compras
        self.cliente_logado = None  ##guardo o objeto
        self.gerenciador_pedido = gerenciador_pedido  ##injeção de dependência; se eu só usasse "Pedido() - iria criar vários objetos pedido 
        #sem controle, histórico pode ficar separado"


    def salvar_clientes(self):
        with open("clientes.pkl", "wb") as arq:
            pickle.dump(self.clientes, arq)

    def carregar_dados_clientes(self):
        try:
            with open("clientes.pkl", "rb") as arq:
                return pickle.load(arq)
        except FileNotFoundError:
            return {}

    def cadastrar_cliente(self):
        try:
            cpf = int(input("Digite o CPF do cliente: "))
            if cpf in self.clientes:
                print("O CPF já está cadastrado.")
                return
            nome = str(input("Qual o nome do cliente? "))
            telefone = int(input("Qual o telefone do cliente? "))
            
            cliente = Cliente(cpf, nome, telefone) ## criando o objeto
            self.clientes[cpf] = cliente   ## adicionando no dici "dic[chave] = valor"
            self.cliente_logado = cliente  ##cliente logado
            self.salvar_clientes()
            print("Cadastro realizado!")
        except ValueError as erro:
            print(f"Erro: {erro}")

    def fazer_compra(self):
        if self.cliente_logado is None:
            print("Faça login primeiro!")
            return
        self.gerenciador_pedido.comprar_produtos(self.cliente_logado)  ## basicamente chama Pedido e a função comprar com o objeto cliente
        self.salvar_clientes()
        
        
    def mostrar_clientes(self):
        for cliente in self.clientes.values():  ## :object e já tenho str
            print(cliente)


    def logar_cliente(self):
        cpf = int(input("Informe o cpf do cliente: "))
        if cpf not in self.clientes:
            print("CPF inválido ou não cadastrado!")
            return
        cliente = self.clientes.get(cpf) ## :object
        if cliente is None:
            print("CPF inválido ou não cadastrado!")
            return
        print(f"{cliente.nome} está logado(a).")  ##como cliente é o objeto e não mais um dicionário n uso []
        self.cliente_logado = cliente ##retorna o objeto cliente
        self.salvar_clientes()
        

    def excluir_cliente(self):
        cpf = int(input("Digite o CPF da pessoa que deseja excluir: "))
        if cpf in self.clientes:
            del self.clientes[cpf]
            print("Cliente removido!")
            self.salvar_clientes()
        else:
            print("CPF inválido!")

    def historico_compra_cliente(self):
        if self.cliente_logado is None:
            print("Nenhum cliente logado.")
            return
        cliente = self.cliente_logado  ## :object
        if not cliente.lista_pedidos:
            print("Esse cliente ainda não fez compras.")
            return
        
        print(f"------------- Histórico de {cliente.nome} -------------")
        for i, pedido in enumerate(cliente.lista_pedidos, start=1):
            print(f"\nPedido {i} - Total: R${pedido["total"]:.2f}:")
            for produto, quant, subtotal in pedido["itens"]: 
                print(f"{produto.nome} |  Qtd: {quant} | Subtotal: {subtotal:.2f}") ## produto é objeto
        print("-"*60)
