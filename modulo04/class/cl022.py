# Aula 22 - Abstração em Python (POO)
#
# 1. O QUE É ABSTRAÇÃO?
#    É o pilar da POO que foca em mostrar apenas o que é ESSENCIAL de um objeto
#    e esconder os detalhes internos de como ele funciona por baixo dos panos.
#    Na prática de código, também significa criar "moldes" (classes abstratas)
#    que definem O QUE as subclasses precisam fazer, sem precisar dizer COMO.
#
# 2. CLASSE ABSTRATA (NÃO PODE SER INSTANCIADA!)
#    É uma classe genérica demais para virar um objeto real sozinha.
#    Exemplos:
#    - Pessoa (você cadastra Aluno, Professor ou Funcionario — não uma "Pessoa" genérica)
#    - FormaGeometrica (você cria Quadrado ou Circulo — não uma "Forma" genérica)
#    - Pagamento (você usa Pix, Cartao ou Boleto — não um "Pagamento" genérico)
#
# 3. COMO CRIAR EM PYTHON (Módulo nativo abc)
#    from abc import ABC, abstractmethod
#
#    class MinhaClasseAbstrata(ABC):
#        @abstractmethod
#        def metodo_obrigatorio(self):
#            pass
#
#    - Herdar de ABC (Abstract Base Class) marca a classe como abstrata.
#    - @abstractmethod cria um CONTRATO: toda classe filha é OBRIGADA
#      a implementar esse método; se esquecer, o Python dá TypeError ao instanciar!
#    - Uma classe abstrata PODE ter métodos normais (concretos) misturados
#      com métodos abstratos.
#
# 4. PONTE COM TYPESCRIPT (QUE VOCÊ JÁ CONHECE!)
#    - Python: class Pagamento(ABC) + @abstractmethod
#    - TypeScript: abstract class Pagamento + abstract pagar(): void (ou interface)
#
# 5. DICA DE ENTREVISTA — ABSTRAÇÃO vs ENCAPSULAMENTO
#    - Abstração: esconde COMPLEXIDADE (foca no "o quê" o objeto faz, via contratos/interfaces).
#    - Encapsulamento: protege DADOS/ESTADO interno (controla o acesso aos atributos).
#
# --- Espaço para os exemplos da aula abaixo ---
from rich import inspect
from abc import ABC, abstractmethod #Abstract Base Classes

class Pessoa(ABC): #Classe Abstrata
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def fazer_aniversario(self):
        self.idade += 1
    
    @abstractmethod
    def estudar(self):
        pass

class Aluno(Pessoa):
    def __init__(self, nome, idade, curso, turma):
        super().__init__(nome, idade)
        self.curso = curso
        self.turma = turma
    
    def fazer_matricula(self):
        print(f'O aluno {self.nome} acabou de fazer matrícula!')

    def estudar(self):
        print(f'{self.nome} está estudando {self.curso} na turma {self.turma}.')

class Professor(Pessoa):
    def __init__(self, nome, idade, especialidade, nivel):
        super().__init__(nome, idade)
        self.especialidade = especialidade
        self.nivel = nivel
    
    def dar_aula(self):
        print(f'{self.nome}, iníciou a aula!')
    
    def estudar(self):
        print(f'{self.nome} é especialista em {self.especialidade} no nível de {self.nivel}.')
    
class Funcionario(Pessoa):
    def __init__(self, nome, idade, cargo, setor):
        super().__init__(nome, idade)
        self.cargo = cargo
        self.setor = setor
    
    def bater_ponto(self):
        print(f'{self.nome}, acabou de bater o ponto!')
    
    def estudar(self):
        print(f'{self.nome} se especializa na área de {self.cargo}.')

a1 = Aluno("Matheus", 25, "Engenharia de Software", "P2")
a1.estudar()
inspect(a1, methods=True)