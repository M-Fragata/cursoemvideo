# Crie a classe Caneta, que simula o funcionamento de uma caneta colorida, podendo escrever frases na cor relativa.

from rich import print

class Caneta:

    cores = {
    'azul': 'blue',
    'vermelho': 'red',
    'amarelo': 'yellow',
    'verde': 'green',
    'branco': 'white'
    }

    def __init__(self, cor):
        self.cor = cor.strip().lower()
        self.tampado = True
    
    def destampar(self):
        self.tampado = False
    
    def escrever(self, texto):
        if self.tampado:
            print(f'A caneta está tampada!')
        else:
            print(f'[{self.cores.get(self.cor, "white")}]{texto}[/]')
    
    def quebrar_linha(self, linha = 1):
        for c in range(0, linha):
            print() 


c1 = Caneta("azul")
c1.destampar()
c1.escrever("Hello, world!")
c1.quebrar_linha(5)
c1.escrever("Hellow, world!")