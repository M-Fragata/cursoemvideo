# Implemente a seguinte estrutura com agregação, incluindo sobrecarga do operador + para adicionar produtos ao carrinho de compras.

class Carrinho:
    def __init__(self):
        self.carrinho = []

    def __str__(self):
        produtos_carrinho = f'---------------------------\n{len(self.carrinho)} produto(s) encontrado(s)!\n---------------------------\n'
        for p in self.carrinho:
            produtos_carrinho += f'{p}\n'
        produtos_carrinho += f'---------------------------\nValor total R${self.total:.2f}'
        return produtos_carrinho.strip()

    @property
    def total(self):
        tot = 0
        for p in self.carrinho:
            tot += p.preco
        return tot

    def __add__(self, produto_ou_carrinho):
        if isinstance(produto_ou_carrinho, Produto):
            self.carrinho.append(produto_ou_carrinho)
        elif isinstance(produto_ou_carrinho, Carrinho):
            self.carrinho.extend(produto_ou_carrinho.carrinho)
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

    p4 = Produto('Monitor', 750)
    p5 = Produto('Placa de Vídeo', 2550)
    p6 = Produto('Roteador', 199.90)
    c2 = Carrinho()
    for p in (p4, p5, p6):
        c2 + p
    
    c3 = c1 + c2
    print(c3)

main()