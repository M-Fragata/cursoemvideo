# Crie a classe Produto, onde podemos cadastrar nome e o preço. Crie também um método qwue mostre uma etiqueta de preço do produto

from rich import print
from rich.panel import Panel

class Produto:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def etiqueta(self):
        return Panel(f'{self.name}\n{"-"*36}\nR${self.price}',title='Produto', width=40,)

produto = Produto('Lápis', '12,00')
print(produto.etiqueta())
        