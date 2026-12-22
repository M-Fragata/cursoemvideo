## Declaração de Classe
class Gafanhoto:
    def __init__(self): ## Método Construtor
        ## Atributos de Instância
        self.nome = ""
        self.idade = 0

    ## Métodos de Instância
    def aniversario(self):
        self.idade += 1

    def mensagem(self):
        return f"{self.nome} é Gafanhoto e tem {self.idade} anos de idade"

## Declaração de Objetos
gafanhoto1 = Gafanhoto()
gafanhoto1.nome = "Matheus"
gafanhoto1.idade = 25
gafanhoto1.aniversario()
print(gafanhoto1.mensagem())

gafanhoto2 = Gafanhoto()
gafanhoto2.nome = "João"
gafanhoto2.idade = 55
gafanhoto2.aniversario()
print(gafanhoto2.mensagem())

gafanhoto3 = Gafanhoto()
gafanhoto3.nome = "Maria"
gafanhoto3.idade = 35
gafanhoto3.aniversario()
print(gafanhoto3.mensagem())

