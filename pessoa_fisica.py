from datetime import datetime
from cliente import Cliente
from conta import Conta

class PessoaFisica(Cliente):
    def __init__(self, 
                 endereco: str, 
                 contas: list[Conta],
                 cpf: str,
                 nome: str,
                 data_nascimento: datetime) -> None:
        super().__init__(endereco, contas)
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento


    @property
    def cpf(self) -> str:
        return self._cpf
    
    @cpf.setter
    def cpf(self, cpf: str):
        self._cpf = cpf


    @property
    def nome(self) -> str:
        return self._nome
    
    @nome.setter
    def nome(self, nome: str):
        self._nome = nome


    @property
    def data_nascimento(self) -> datetime:
        return self._data_nascimento
    
    @data_nascimento.setter
    def data_nascimento(self, data_nascimento: datetime):
        if not isinstance(data_nascimento, datetime):
            raise TypeError("Data de Nascimento deve ser uma instância da classe datetime")
        
        self._data_nascimento = data_nascimento
