# Crie um simulador que gerencia pagamentos em diferentes tipos.

from abc import ABC, abstractmethod
class Pagamento(ABC):
    @abstractmethod
    def pagar(self, v):
        pass

class Boleto(Pagamento):
    def pagar(self, v):
        print(f'Pagamento CONFIRMADO de R$ {v:.2f} via Boleto.')

class Credito(Pagamento):
    def pagar(self, v):
        print(f'Pagamento CONFIRMADO de R$ {v:.2f} via Crédito.')

class Pix(Pagamento):
    def pagar(self, v):
        print(f'Pagamento CONFIRMADO de R$ {v:.2f} via Pix.')

def finalizar_compra(pagamento, valor):
    pagamento.pagar(valor) if isinstance(pagamento, Pagamento) else print('Método de pagamento não reconhecido')

def main():

    finalizar_compra(Pix(), 8500)

main()