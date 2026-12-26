# Crie uma classe que represente um retângulo pelas suas medidas e áreas.

from rich import inspect, print
class Retangulo:
    def __init__(self, base = 1, altura = 1):
        self._base = base
        self._altura = altura
    
    @property
    def area(self):
        return self._base * self._altura

    @property
    def base(self):
        return self._base
    @base.setter
    def base(self, base):
        if base <= 0:
            print(f'Base de {base} é inválido!')
        else:
            self._base = base

    @property
    def altura(self):
        return self._altura
    @altura.setter
    def altura(self, altura):
        if altura <= 0:
            print(f'Base de {altura} é inválido!')
        else:
            self._altura = altura



def main():
    r = Retangulo()
    inspect(r, private=True, methods=True)
    r.altura = 30
    r.base = 20
    inspect(r, private=True, methods=True)
main()