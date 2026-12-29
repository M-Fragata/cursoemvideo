# Crie classes para validadores de dados, com os exemplos a seguir:
#
#

from abc import ABC, abstractmethod
class Validador(ABC):
    def __init__(self):
        pass

    @abstractmethod
    def validar(self):
        pass

class Usuario(Validador):
#5 a 20 caracteres
#Letras minúsculas
#Números
#Símbolos de sublinhado
    def validar(self, valor):
        valido = True
        
        # TODO (erro 1): usar <= para incluir 5 e 20 caracteres
        if not 5 < len(valor) < 20:
            valido = False

        if any(letra.isupper() for letra in valor):
            valido = False
        
        # TODO (erro 2): '_' foi colocado como proibido e listar proibidos deixa passar espacos/acentos; trocar por lista de permitidos com all()
        caracteres = '!@#$%¨&*()-=_+'
        if any(n in valor for n in caracteres):
            valido = False
        
        print(f'O nome {valor} é VÁLIDO!') if valido else print(f'O nome {valor} NÃO é VÁLIDO!')

        

class Email(Validador):
#Deve conter um único @
#Pode conter letras, números e alguns símbolos
#Domínios contem pontos
#TLD encerra com ponto a pelo menos 2 letras
    def validar(self):
        pass

class Senha(Validador):
#Pelo menos 8 caracteres
#Pelo menos uma maiúscula
#Pelo menos um símbolo
    def validar(self):
        pass

def validar_dado(validar, valor):
    if isinstance(validar, Validador):
        validar.validar(valor)

def main():

    validar_dado(Usuario(), "matheus")

main()

