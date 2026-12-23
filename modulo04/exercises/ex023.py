# Implemente o seguinte diagrama de classes:
# Poligono (abstract)
#qtd_lados
#perimetro() (abstract)
#area() (abstract)

from abc import ABC, abstractmethod

class Poligono(ABC):
    def __init__(self, qtd_lados):
        self.qtd_lados = qtd_lados

    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass

class Quadrado(Poligono):
    def __init__(self, lado):
        super().__init__(4)
        self.lado = lado
    
    def perimetro(self):
        return self.lado * 4
        
    
    def area(self):
        return self.lado ** 2
        
class Circulo(Poligono):
    def __init__(self, raio):
        super().__init__(0)
        self.raio = raio
    
    def perimetro(self):
        return 2 * 3.141516 * self.raio
        

    def area(self):
        return 3.141516 * (self.raio**2)
        

def main():
    q1 = Quadrado(20)
    c1 = Circulo(20)

    print(f'O perímetro do quadrado é {q1.perimetro()} metros.')
    print(f'A área do quadrado é {q1.area()} m².')

    print(f'O perímetro do círculo é {c1.perimetro():.2f} metros.')
    print(f'A área do círculo é {c1.area():.2f} m².')

main()
