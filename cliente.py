from conta import Conta
from transacao import Transacao

class Cliente:
    def __init__(self, endereco: str, contas: list[Conta] | None = None) -> None:
        self.endereco = endereco
        self.contas = contas if contas is not None else []

    ###################################################
    # GETTERS E SETTERS                               #
    ###################################################
    # endereco: getter e setter pythônico
    @property
    def endereco(self) -> str:
        return self._endereco
    
    @endereco.setter
    def endereco(self, endereco: str):
        self._endereco = endereco


    # contas: getter e setter pythônico
    @property
    def contas(self) -> list[Conta]:
        return self._contas
    
    @contas.setter
    def contas(self, contas: list[Conta]):
        self._contas = contas


    ###################################################
    # MÉTODOS REALIZAR_TRANSACAO E ADICIONAR_CONTA    #
    ###################################################
    def realizar_transacao(self, conta: Conta, transacao: Transacao):
        pass

    def adicionar_conta(self, conta: Conta):
        self._contas.append(conta)