# Aula 25 - Polimorfismo em Python (POO)
#
# 1. O QUE É POLIMORFISMO? ("Muitas formas")
#    É o pilar da POO que permite que o MESMO método (mesmo nome / mesma chamada)
#    tenha comportamentos diferentes dependendo do objeto que o executa.
#    Você JÁ aplicou isso sem perceber nos exercícios anteriores:
#    - for bebida in [Cafe(), Cha(), Leite()]: bebida.preparar()       (ex024)
#    - for t in [Moto(d), Caminhao(d), Drone(d)]: t.calc_frete()       (ex025)
#    Quem chama o método NÃO precisa saber qual é a classe exata (zero if/elif!).
#
# 2. FORMAS DE POLIMORFISMO EM PYTHON
#
#    a) SOBRESCRITA DE MÉTODOS (Override via Herança):
#       A classe filha reescreve um método da classe mãe com sua própria lógica.
#       Ex: Animal.emitir_som() -> Cachorro late, Gato mia, Pato faz quack.
#
#    b) DUCK TYPING ("Se anda como pato e faz quack como pato, é um pato"):
#       Como Python tem tipagem dinâmica, objetos de classes TOTALMENTE diferentes
#       (sem herança em comum!) podem ser usados juntos, desde que tenham
#       o mesmo método (ex: todos implementam .falar() ou .pagar()).
#
#    c) POLIMORFISMO DE OPERADORES (Métodos Mágicos / Dunder Methods):
#       O mesmo operador faz coisas diferentes conforme o tipo:
#       - 2 + 3        -> 5 (soma)
#       - "Oi " + "!"  -> "Oi !" (concatenação)
#       - [1] + [2]    -> [1, 2] (junção de listas)
#       Nas suas classes, você pode ensinar como +, ==, len() ou str() funcionam
#       usando __add__, __eq__, __len__, __str__!
#
# 3. PEGADINHA DE ENTREVISTA (PYTHON vs JAVA/C# — OVERLOAD)
#    - Sobrescrita (Override): mesmo nome em classes DIFERENTES (mãe e filha). -> Python TEM!
#    - Sobrecarga (Overload): criar 2 métodos com o MESMO nome na MESMA classe
#      mudando os parâmetros. -> Python NÃO tem (o 2º apaga o 1º!).
#      Em Python, resolvemos isso usando parâmetros padrão (c=0) ou *args/**kwargs.
#
# 4. PONTE COM TYPESCRIPT
#    Em TS, polimorfismo geralmente usa `interface` / `implements` ou `extends`
#    com métodos sobrescritos — o mesmo princípio: programar voltado à interface,
#    não à implementação concreta!
#
# --- Espaço para os exemplos da aula abaixo ---

#print(len("Matheus")) #7
#print(len(['Curso', 'Python'])) #2
#print(len({'Nome': 'Matheus', 'Idade': 26})) #2
#print(+12) #retorna 12 positivo
#print(5+12) # retorna 7
#print("Poli"+"morfismo")
#print([1, 10] + [12, 15])


from abc import ABC, abstractmethod
class Animal(ABC):
    def __init__(self, nome):
        self.nome = nome
        
    @abstractmethod
    def emitir_som(self):
        pass

class Pato(Animal):
    def emitir_som(self):
        print(f'{self.nome} acabou de quackejar "QUACK! QUACK! QUACK!"')

class Galinha(Animal):
    def emitir_som(self):
        print(f'{self.nome} acabou de poquejar "PÓ! PÓ! PÓ!"')
# ----------------------------------------------------------------
# CLASS DE CACHORROS
class Cachorro(Animal):
    def emitir_som(self):
        print(f'{self.nome} acabou de latir "AU! AU! AU!"')

class PitBull(Cachorro):
    def emitir_som(self):
        print(f'{self.nome} acabou de latir "RUF! RUF! RUF!"')

class Spitz(Cachorro):
    def emitir_som(self):
        print(f'{self.nome} acabou de latir "au!au!au!au!au!au!au!au!"')

# ----------------------------------------------------------------

class Gato(Animal):
    def emitir_som(self):
        print(f'{self.nome} acabou de miar "MEOW! MEOW! MEOW!"')

def main():
    cachorro = Cachorro('Bandit')
    gato = Gato('Frajola')
    pato = Pato('Donald')
    galinha = Galinha('Pintadinha')
    pitbull = PitBull('Thor')
    spitz = Spitz('Brisa')


    cachorro.emitir_som()
    gato.emitir_som()
    pato.emitir_som()
    galinha.emitir_som()
    pitbull.emitir_som()
    spitz.emitir_som()

#main()

class Mae:
    def __init__(self, nome:str = 'Mamãe'):
        self.nome = nome

    def fazer_pudim(self):
        print(f'{self.nome} faz PUDIM com leite condensado e calda.')

    def fritar_coxinha(self):
        print(f'{self.nome} frita COXINHA no óleo de soja.')

class Filha(Mae):
    def fazer_pudim(self):
        print(f'{self.nome} faz PUDIM de Leite Ninho com nutela.')

class Filho(Mae):
    def fritar_coxinha(self):
        print(f'{self.nome} frita COXINHA na airfryer.')

def second():
    mae = Mae('Cidália')
    filho = Filho('Matheus')
    filha = Filha('Raiane')

    mae.fazer_pudim()
    mae.fritar_coxinha()

    filho.fazer_pudim()
    filho.fritar_coxinha()

    filha.fazer_pudim()
    filha.fritar_coxinha()

second()