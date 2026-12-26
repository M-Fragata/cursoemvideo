# Implemente a seguinte estrutura de diagrama de classes

from rich import inspect
from datetime import date
from abc import ABC
class Pessoa(ABC):
    def __init__(self, nome, nascimento):
        self._nome = nome
        self._nascimento = nascimento
    
    @property
    def idade(self):
        return date.today().year - self._nascimento
    @idade.setter
    def idade(self, valor):
        print(f'Altere o atributo através do nascimento!')

    @property
    def nascimento(self):
        return self._nascimento
    @nascimento.setter
    def nascimento(self, nascimento):
        hoje = date.today().year
        nasc = abs(nascimento)
        if nasc > hoje or hoje - nasc > 100:
            print(f'Ano {nasc} de nascimento é inválido!')
        else:
            self._nascimento = nasc

class Aluno(Pessoa):
    def __init__(self, nome, nascimento, curso):
        super().__init__(nome, nascimento)
        
        if curso not in self.cursos_oficiais:
            raise ValueError(f'O curso {curso} não está na lista de cursos oficiais')
        self._curso = curso 
        
    cursos_oficiais = ['ADM', 'ADS', 'ENG', 'CONT']
    
    @property
    def curso(self):
        return self._curso
    
    @curso.setter
    def curso(self, curso):
        if curso not in self.cursos_oficiais:
            raise ValueError(f'O curso {curso} não está na lista de cursos oficiais')
        else:
            self._curso = curso

    def add_curso(self, curso):
        if curso not in self.cursos_oficiais:
            self.cursos_oficiais.append(curso)
            print(f'Curso de {curso} foi adicionado com sucesso aos cursos oficiais!')
        else:
            print(f'Curso de {curso} já está listado nos cursos oficiais!')


def main():
    try:
        a1 = Aluno('Matheus', 2001, 'ADM')
        inspect(a1)
        a1.nascimento = 2010
        inspect(a1)
    except ValueError as erro:
        print(erro)
main()