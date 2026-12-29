# Crie um simulador que gerencia a abertura de diferentes tipos de arquivos.

from abc import ABC, abstractmethod

class Arquivo(ABC):
    def __init__(self, nome, tamanho):
        self.nome = nome
        self.tamanho = tamanho
    
    @property
    def extensao(self):
        return self._extensao

    @property
    def nome_completo(self):
        return f"'{self.nome}.{self._extensao}'({self.tamanho/1000000:.2f} MB)"

    @abstractmethod
    def abrir(self):
        pass

class PDF(Arquivo):
    def __init__(self, nome, tamanho):
        super().__init__(nome, tamanho)
        self._extensao = 'PDF'

    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no Adobe Reader.")

class DOC(Arquivo):

    def __init__(self, nome, tamanho):
        super().__init__(nome, tamanho)
        self._extensao = 'DOCX'

    def abrir(self):
        print(f"Abrindo o arquivo {self.nome_completo} no Microsoft Word.")

def main():

    doc = DOC('Prova', 250000)
    pdf = PDF('Contrato', 100000)

    doc.abrir()
    pdf.abrir()

main()