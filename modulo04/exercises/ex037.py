# Implemente um sistema de mensagens padronizadas usando orientação a objetos.

from rich import print
from rich.panel import Panel

class Mensagem():
    def __init__(self, texto):
        self.mensagem = texto
        self._tipo = "AVISO"
        self._icone = "speech_balloon"

    @property
    def tipo(self):
        return self._tipo
    
    @property
    def icone(self):
        return self._icone

    def mostrar(self):
        print(Panel(f"{self.mensagem}", title=f" :{self._icone}: {self._tipo} :{self._icone}: "))


class Erro(Mensagem):
    def __init__(self, texto):
        super().__init__(texto)
        self._tipo = 'ERRO'
        self._icone = 'loudspeaker'


class Alerta(Mensagem):
    def __init__(self, texto):
        super().__init__(texto)
        self._tipo = 'ALERTA'
        self._icone = 'lock'
    pass


def main():

    Mensagem('Olá, Gafanhoto!').mostrar()
    Alerta('Exibindo Alerta').mostrar()
    Erro('Olá, Gafanhoto!').mostrar()

main()