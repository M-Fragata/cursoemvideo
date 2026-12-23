# Aula 21 - Herança em Python (POO)
#
# 1. O QUE É HERANÇA?
#    É o mecanismo de POO que permite criar uma nova classe (subclasse / classe filha)
#    reaproveitando atributos e métodos de uma classe já existente (superclasse / classe mãe).
#    Objetivo: evitar repetição de código e organizar classes que compartilham características.
#
# 2. REGRA DO "É UM" (QUANDO USAR HERANÇA)
#    Use herança quando fizer sentido dizer que a filha "É UM(A)" mãe:
#    - Aluno É UMA Pessoa  -> class Aluno(Pessoa):
#    - Professor É UMA Pessoa -> class Professor(Pessoa):
#    - Carro É UM Veiculo -> class Carro(Veiculo):
#
# 3. SINTAXE BÁSICA
#    class ClasseMae:
#        ...
#
#    class ClasseFilha(ClasseMae):
#        ...
#
# 4. USANDO super()
#    Quando a classe filha cria o próprio __init__ (ou sobrescreve um método),
#    usamos super() para chamar a versão da classe mãe e reaproveitar a lógica dela:
#    - super().__init__(parametros_da_mae)
#
# 5. SOBRESCRITA DE MÉTODOS (OVERRIDE)
#    A classe filha pode reescrever um método com o mesmo nome da classe mãe
#    para mudar ou especializar o comportamento (base do Polimorfismo).
#
# 6. TIPOS DE HERANÇA EM PYTHON
#    - Simples: Filha herda de 1 Mãe -> class B(A)
#    - Multinível: C herda de B, que herda de A -> A -> B -> C
#    - Múltipla: Filha herda de várias Mães -> class C(A, B)  (Python permite!)
#
# 7. FUNÇÕES ÚTEIS PARA TESTAR HERANÇA
#    - isinstance(obj, Classe) -> verifica se o objeto é instância da classe (ou de uma filha)
#    - issubclass(Filha, Mae)  -> verifica se uma classe herda de outra
#
# --- Espaço para os exemplos da aula abaixo ---

from rich import inspect

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def fazer_aniversario(self):
        self.idade += 1

class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma
    
    def fazer_matricula(self):
        print(f'O aluno {self.nome} acabou de fazer matrícula!')

class Professor(Pessoa):
    def __init__(self, nome, idade, especialidade, nivel):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel
    
    def dar_aula(self):
        print(f'{self.nome}, iníciou a aula!')
    
class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor
    
    def bater_ponto(self):
        print(f'{self.nome}, acabou de bater o ponto!')

#Aluno
a1 = Aluno("Matheus Fragata de Moraes", 25, "Engenharia de Software", "2P")
a1.fazer_aniversario()
inspect(a1, methods=True)

#Professor
p1 = Professor("Gustavo", 55, "Nuvem", "Mestre")
p1.fazer_aniversario()
inspect(p1, methods=True)

#Funcionário
f1 = Funcionario("Sônia", 60, "Copeira", "Copa")
inspect(f1, methods=True)