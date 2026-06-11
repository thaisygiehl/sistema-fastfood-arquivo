from typing import Any  
class Cliente:
    def __init__(self, cpf: int, nome: str, telefone: int) -> None:
        self.__cpf: int = cpf 
        self._nome: str = nome 
        self._telefone: int = telefone
        self.lista_pedidos: list[dict[str, Any]] = []

    def __str__(self):
            return f"Nome: {self._nome} | CPF: {self.__cpf} | Telefone: {self._telefone}."

    @property
    def telefone(self):
         return self._telefone
    @telefone.setter
    def telefone(self, novo_telefone):
        self._telefone = novo_telefone
    
    @property
    def nome(self):
         return self._nome
    
    @property
    def cpf(self):
         return self.__cpf


### verificação nome, cpf, telefone