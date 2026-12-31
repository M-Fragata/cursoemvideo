from functools import singledispatchmethod

class Analisador:

    @singledispatchmethod
    def analisar(self, valor):
        print(f'Não foi possível identificar o valor {valor}')

    @analisar.register
    def _(self, valor: int):
        print(f'{valor} é um número inteiro!')

    @analisar.register
    def _(self, valor: float):
        print(f'{valor} é um número com ponto flutuante (real)!')

    @analisar.register
    def _(self, valor: str):
        print(f'{valor} é um texto!')

    @analisar.register
    def _(self, valor: tuple|list|dict):
        print(f'{valor} é uma coleção de dados!')

def main():
    x = Analisador()
    for i in [10, 'olá', 10.5, [1,2,3]]:
        x.analisar(i)

#main()

class Carteira:
    def __init__(self, valor:int|float = 0):
        self.__saldo = valor

    def __str__(self):
        return f'Você tem R${self.__saldo:.2f} na carteira.'

    @property
    def saldo(self, valor):
        return self.__saldo

    @saldo.setter
    def saldo(self, saldo):
        raise PermissionError("Você não tem autorização para alterar o saldo!")

    def __eq__(self, outro):
        if self.__saldo == outro.__saldo:
            return True
        else:
            return False

    def __iadd__(self, valor:int|float):
        self.__saldo += valor
        return self
    
    def __isub__(self, valor:int|float):
        self.__saldo -= valor
        return self

    def __le__(self, other):
        return True if self.__saldo <= other.__saldo else False

def secondary():
    c1 = Carteira(100)
    c1+= 300
    c1-= 100
    print(c1)
    try:
        c1.saldo = 500
    except PermissionError as erro:
        print(erro)
    
    c2 = Carteira(300)
    print(c1 == c2)
    print(c1 <= c2)
    #print(c1.__eq__(c2)) # ==
    #print(c1.__ne__(c2)) # !=
    #print(c1.__lt__(c2)) # <
    #print(c1.__le__(c2)) # <=
    #print(c1.__gt__(c2)) # >
    #print(c1.__ge__(c2)) # >=
    #print(c1.__iadd__(c2)) # +=
    #print(c1.__isub__(c2)) # -=
secondary()