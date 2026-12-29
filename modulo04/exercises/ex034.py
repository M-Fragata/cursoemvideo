# Crie a seguinte estrutura de classes para calcular bônus salarial.

from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome, salario):
        self.nome = nome
        self._salario = salario
    
    @property
    def salario(self):
        return self._salario

    @salario.setter
    def salario(self, salario):
        if salario > self._salario:
            self._salario = salario
        else:
            print(f'Não é possível alterar o salário')

    @abstractmethod    
    def calcular_bonus(self):
        pass

class Desenvolvedor(Funcionario):

    def calcular_bonus(self): # 10%
        percent = 0.1
        bonus = f'{self._salario * percent:.2f}'
        return {'Nome': self.nome, 'Cargo': 'Desenvolvedor','Salario': f'{self._salario:.2f}','Percent': percent, 'Bonus': bonus}

class Gerente(Funcionario):

    def calcular_bonus(self): # 15%
        percent = 0.15
        bonus = f'{self._salario * percent:.2f}'
        return {'Nome': self.nome, 'Cargo': 'Gerente','Salario': f'{self._salario:.2f}','Percent': percent, 'Bonus': bonus}


class Designer(Funcionario):

    def calcular_bonus(self): # 8%
       percent = 0.08
       bonus = f'{self._salario * percent:.2f}'
       return {'Nome': self.nome, 'Cargo': 'Designer','Salario': f'{self._salario:.2f}','Percent': percent, 'Bonus': bonus}


def main():

    dev = Desenvolvedor('Matheus', 4450)
    ger = Gerente('Daniel', 8200)
    des = Designer('Moises', 1200)

    for funcionario in (dev, ger, des):
        result = funcionario.calcular_bonus()
        print(f'{result["Nome"]} recebe R${result["Salario"]} e atua como {result["Cargo"]}, ganhará um bônus de {result["Percent"] * 100}% equivalente a R${result["Bonus"]}')

main()