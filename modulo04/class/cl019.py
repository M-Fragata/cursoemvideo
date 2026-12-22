class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos
    """

    def __init__(self, id, nome, saldo = 0):
        self.id = id
        self.titular = nome
        self.saldo = saldo

    def __str__(self):
        return f'A conta {self.id} de {self.titular} possui R${self.saldo:,.2f} de saldo'

    def depositar(self, value):
        self.saldo += value
        print(f'Depósito de {value} autorizado!')

    def sacar(self, value):
        if value > self.saldo:
            return print(f'Saque de R${value:,.2f} não autorizado! Ultrapassa valor em conta de R${self.saldo:,.2f}')
        self.saldo -= value
        print(f'Saque de {value} autorizado!')


account1 = ContaBancaria(112, "Matheus", 2200)
account1.depositar(500)
account1.sacar(4000)
print(account1.__doc__)
print(account1)


