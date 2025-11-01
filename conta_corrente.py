from cliente import Cliente
from conta import Conta
from historico import Historico

class ContaCorrente(Conta):
    def __init__(self, 
                 saldo: float, 
                 numero: int, 
                 cliente: Cliente, 
                 historico: Historico,
                 limite: float,
                 limite_saques: int) -> None:
        super().__init__(saldo, numero, cliente, historico)
        self.limite = limite
        self.limite_saques = limite_saques

    
    @property
    def limite(self) -> float:
        return self._limite
    
    @limite.setter
    def limite(self, limite: float):
        if limite < 0:
            raise ValueError("Limite não pode ser um número negativo!")        
        self._limite = limite


    @property
    def limite_saques(self) -> int:
        return self._limite_saques
    
    @limite_saques.setter
    def limite_saques(self, limite_saques: int):
        if limite_saques < 0:
            raise ValueError("Limite não pode ser um número negativo!")        
        self._limite_saques = limite_saques