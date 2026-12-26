#Implemente um termostato orientado a objetos

class Termostato():
    def __init__(self):
        self.__temperatura: float = 24
    
    @property
    def temperatura(self):
        return f'{self.__temperatura}º C'
    
    @temperatura.setter
    def temperatura(self, temperatura):
        if 16 <= temperatura <= 30 and temperatura % 0.5 == 0:
            self.__temperatura = temperatura
        else:
            print("Temperatura não suportada")
            

def main():
  t1 = Termostato()
  t1.temperatura = 24.5
  print(t1.temperatura)

main()