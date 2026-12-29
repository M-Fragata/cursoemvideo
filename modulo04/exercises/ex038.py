# Implemente a seguinte estrutura com agregação, incluindo sobrecarga do operador + para adicionar produtos ao carrinho de compras.

class Carrinho:
    def __init__(self):
        self.carrinho = []

    def __str__(self):
        produtos_carrinho = f'{len(self.carrinho)} produto(s) encontrado(s)!\nValor total no carrinho de R${self.total:.2f}.\n'
        for p in self.carrinho:
            produtos_carrinho += f'{p}\n'

        return produtos_carrinho.strip()

    @property
    def total(self):
        tot = 0
        for p in self.carrinho:
            tot += p.preco
        return tot

    def __add__(self, produto):
        if isinstance(produto, Produto):
            self.carrinho.append(produto) 
        return self

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
    
    def __str__(self):
        return f"{self.nome} (R$ {self.preco:.2f})"
    
def main():

    p1 = Produto('Mouse', 150)
    p2 = Produto('Teclado', 250)
    p3 = Produto('Headset', 99.90)
    c1 = Carrinho()
    for p in (p1, p2, p3):
        c1 + p
    
    print(c1)

main()