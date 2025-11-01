from historico import Historico
from cliente import Cliente

class Conta:
    _AGENCIA = "DIO"

    def __init__(self, 
                 saldo: float, 
                 numero: int, 
                 cliente: Cliente,
                 historico: Historico) -> None:
        self.saldo = saldo
        self.numero = numero
        self.cliente = cliente
        self.historico = historico

    ###################################################
    # MÉTODO FACTORY NOVA_CONTA()                     #
    ###################################################
    @classmethod
    def nova_conta(cls, cliente: Cliente, numero: int) -> Conta:
        historico = Historico()

        return cls(saldo = 0.0,
                   numero = numero,
                   cliente = cliente,
                   historico = historico)


    ###################################################
    # GETTERS E SETTERS                               #
    ###################################################
    # saldo: getter e setter pythônico
    @property
    def saldo(self) -> float:      
        return self._saldo

    @saldo.setter
    def saldo(self, saldo: float):
        if saldo < 0:
            raise ValueError("Saldo não pode ser um número negativo!")
        
        self._saldo = saldo  


    # numero: getter e setter pythônico
    @property
    def numero(self) -> int:
        return self._numero
    
    @numero.setter
    def numero(self, numero: int):
        if numero <= 0:
            raise ValueError("Número não pode ser menor ou igual a zero!")
        
        self._numero = numero


    # agencia: getter pythônico
    @property
    def agencia(self) -> str:
        return self.__class__._AGENCIA
    

    # cliente: getter e setter pythônico
    @property
    def cliente(self) -> Cliente:
        return self._cliente
    
    @cliente.setter
    def cliente(self, cliente: Cliente):
        if not isinstance(cliente, Cliente):
            raise TypeError("Cliente deve ser uma instância da classe Cliente")
        
        self._cliente = cliente


    # historico: getter e setter pythônico
    @property
    def historico(self) -> Historico:
        return self._historico
    
    @historico.setter
    def historico(self, historico: Historico):
        if not isinstance(historico, Historico):
            raise TypeError("Histórico deve ser uma instância da classe Histórico")
        
        self._historico = historico


    ###################################################
    # MÉTODOS SACAR E DEPOSITAR                       #
    ###################################################
    def sacar(self, valor: float) -> bool:
        if valor <= 0 or valor > self.saldo:
            return False
        
        self.saldo -= valor
        return True
    

    def depositar(self, valor: float) -> bool:
        if valor <= 0:
            return False
        
        self.saldo += valor
        return True
