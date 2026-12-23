# Crie classes capazes de calcular fretes de veículos diferentes.

from abc import ABC, abstractmethod

class Transporte(ABC):
    def __init__(self, dist):
        self.dist = dist
    
    @abstractmethod
    def calc_frete(self):
        pass

class Moto(Transporte): # Livre
    def __init__(self, dist):
        super().__init__(dist)
        self.frete = "Moto"
        self.fator = 0.5
    
    def calc_frete(self):
        return f'R${self.fator * self.dist:.2f}'

class Caminhao(Transporte): #Mínimo de 50km
    def __init__(self, dist):
        super().__init__(dist)
        self.frete = "Caminhão"
        self.fator = 1.2
    
    def calc_frete(self):
        d_min = 50
        if self.dist < d_min:
            return f"Distância solicitada é inferior a mínima de {d_min}Km do Caminhão!"
        else:
            return f'R${self.fator * self.dist:.2f}'

class Drone(Transporte): #Máximo de 10km
    def __init__(self, dist):
        super().__init__(dist)
        self.frete = "Drone"
        self.fator = 9.5
    
    def calc_frete(self):
        d_max = 10
        if self.dist > d_max:
            return f"Distância solicitada ultrapassa a máxima de {d_max}Km do Drone!"
        else:
            return f'R${self.fator * self.dist:.2f}'

def main():
    d = 20
    for transporte in [Moto(d), Caminhao(d), Drone(d)]:
        print(f'Frete de {transporte.frete} em {d}Km = {transporte.calc_frete()}')

main()