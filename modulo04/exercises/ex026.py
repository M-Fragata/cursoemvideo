# Crie uma estrutura capaz de calcular salários de funcionários diferentes.

from abc import ABC, abstractmethod

class Funcionario(ABC):
    def __init__(self, nome):
        self.nome = nome
        self.sal_min = 1612
        self.inss = 0.075
    
    @abstractmethod
    def calc_sal(self):
        pass

    def analisar_sal(self):
        salario = self.calc_sal()
        x = salario / self.sal_min
        print(f'O salário de {self.nome} é de R${salario:.2f} e corresponde a aproximadamente {x:.1f} salários mínimos.')

class Horista(Funcionario):
    def __init__(self, nome, valor_hora, horas_trab):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trab = horas_trab
    
    def calc_sal(self):
        return self.valor_hora * self.horas_trab

class Mensalista(Funcionario):

    def __init__(self, nome, sal_bruto):
        super().__init__(nome)
        self.salario = sal_bruto

    def calc_sal(self):
        return self.salario - self.salario * self.inss

def main():

    f1 = Horista("Matheus Fragata de Moraes", 12, 200)
    f1.analisar_sal()

    f2 = Mensalista("Esther Azevedo de Lima", 9500)
    f2.analisar_sal()

main()