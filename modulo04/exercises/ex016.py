# Crie a classe Funcionario, onde podemos cadastrar nome, setor e cargo. Crie também um método que permita ao funcionário se apresentar.

from rich import print

class Funcionario():
    def __init__(self, nome, cargo, setor, empresa = "Curso em Vídeo"):
        self.nome = nome
        self.cargo = cargo
        self.setor = setor
        self.empresa = empresa

    def apresentacao(self):
        return f'Olá:wave:! Sou [bold blue]{self.nome}[/] e sou {self.cargo} do setor de {self.setor} da empresa {self.empresa}'

c1 = Funcionario('Matheus', 'Programador', 'Movimentação')
print(c1.apresentacao())