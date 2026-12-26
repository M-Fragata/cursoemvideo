# Aprimore o exercício da ContaBancária, aplicando conceitos de encapsulamento.

from getpass import getpass
from rich import inspect
import hashlib
class ContaBancaria:
    def __init__(self, id, titular, saldo = 0, senha = ""):
        self._id = id
        self._titular = titular
        self.__accounts = {
            'id': self._id, 
            'titular': self._titular, 
            'senha': "", 
            'saldo': saldo
            }
        if senha == "":
            self.pede_senha()
        else:
            self.__accounts['senha'] = hashlib.sha256(senha.encode()).hexdigest()
    
    @property
    def saldo(self):
        return f'R${self.__accounts["saldo"]:.2f}'

    def validar_senha(self, chave):
        return True if hashlib.sha256(chave.encode()).hexdigest() == self.__accounts['senha'] else False
        
    def pede_senha(self):
        self.__accounts['senha'] = hashlib.sha256(((getpass('Senha: ').strip())).encode()).hexdigest()
        print(f'A conta {self._id} foi criada com sucesso. Saldo atual de R${self.__accounts["saldo"]:.2f}.')

    def sacar(self, valor, chave = ""):
        if chave == "":
            chave = getpass('Senha: ').strip()

        if self.validar_senha(chave):
            valor = abs(valor)
            if valor > self.__accounts['saldo']:
                print(f'Valor insuficiente na conta para saque!')
            else:
                self.__accounts['saldo'] -= valor
                print(f'Saque de R${valor:.2f} feito com sucesso!\nSaldo atual: R${self.__accounts["saldo"]:.2f}.')
        else:
            print(f'Senha inválida, tente novamente!')

    def depositar(self, valor):
        valor = abs(valor)
        self.__accounts['saldo'] += valor
        print(f'Depósito de R${valor:.2f} realizado com sucesso!\nSaldo atual: R${self.__accounts["saldo"]:.2f}.')


def main():
    print('Criando a conta...')
    cc = ContaBancaria(101, 'Matheus Fragata de Moraes', 3800)
    
    print('Realizando depósito')
    cc.depositar(1200)

    print('Realizando saque...')
    cc.sacar(550)
main()