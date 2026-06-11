class Produto:
    contID = 1
    def __init__(self, nome: str, preco: float, estoque: int): # type: ignore
        self.id = Produto.contID
        Produto.contID += 1
        self._nome: str = nome
        self._preco: float = preco
        self._estoque: int = estoque

    @property
    def nome(self):
        return self._nome
        
    @property
    def preco(self):
        return self._preco
    @preco.setter
    def preco(self, novo_preco):
        self._preco = novo_preco

    @property
    def estoque(self):
        return self._estoque
    @estoque.setter
    def estoque(self, novo_estoque):
        self._estoque = novo_estoque

    def __str__(self):
        return f"ID: {self.id} | Nome: {self.nome} | Preço: {self.preco} | Estoque: {self.estoque}."
    
    def tem_estoque(self, quantidade):
        return quantidade <= self.estoque
            
    def diminuir_estoque(self, quant):
        self.estoque -= quant