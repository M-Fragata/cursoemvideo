## Melhorando a classe da aula anterior

## Declaração de Classe
class Gafanhoto:

    """
    Essa classe cria um Gafanhoto, que é uma pessoa que tem nome e idade.
    Para criar uma nova pessoa, use
    variavel = Gafanhoto(nome, idade)
    """

    def __init__(self, name = "", age = 0): ## Método Construtor
        ## Atributos de Instância
        self.nome = name
        self.idade = age

    ## Métodos de Instância
    def aniversario(self):
        self.idade += 1

    def __str__(self): ##sobrescrevendo método para saída personalizada
        return f"{self.nome} é Gafanhoto e tem {self.idade} anos de idade"
    def __getstate__(self):
        return f"Estado: nome = {self.nome}; idade = {self.idade}"

## Declaração de Objetos
gafanhoto1 = Gafanhoto("Matheus", 25)
gafanhoto1.aniversario()
print(gafanhoto1)

gafanhoto2 = Gafanhoto("João", 55)
gafanhoto2.aniversario()
print(gafanhoto2)

gafanhoto3 = Gafanhoto("Maria", 35)
gafanhoto3.aniversario()
print(gafanhoto3)

print(gafanhoto1.__doc__) ## Dunder attribute
print(gafanhoto1.__dict__)
print(gafanhoto1.__getstate__())


