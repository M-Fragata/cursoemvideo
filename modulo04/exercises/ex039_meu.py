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
        whitelist = 'abcdefghijklmnopqrstuvwxyz0123456789_'
        message = f'O nome {valor} é válido!'
        
        if not 5 < len(valor) < 20:
            valido = False
            message = f'O nome {valor} possui tamanho diferente do solicitado!'

        elif any(letra.isupper() for letra in valor):
            valido = False
            message = f'O nome {valor} possui letra maiúscula!'
        
        elif not all(n in whitelist for n in valor):
            message = f'O nome {valor} possui um caractere inválido!'
        
        print(message)

class Email(Validador):
#Deve conter um único @
#Pode conter letras, números e alguns símbolos
#Domínios contem pontos
#TLD encerra com ponto a pelo menos 2 letras
    def validar(self, valor):
        message = f'Email {valor} está correto!'
        
        counter = valor.count('@')
        if ' ' in valor:
            message = f'Email "{valor}" não pode conter espaços!'
        elif counter != 1:
            message = f'Email {valor} deve possuir um "@"'
        else:
            dominio = valor.split('@')[1]
            usuario = valor.split('@')[0]
            if len(usuario) <= 3:
                message = f'Usuário deve possuir mais caracteres!'
            elif dominio.count('.') < 1:
                message = f"Domínio deve possuir ao menos um '.'"
            else:
                dom1 = dominio.split('.')[-1]
                dom2 = dominio.split('.')[0]
                numbers = '0123456789'
                if len(dom2) == 0:
                    message = f"Entre @ e o . não pode ficar vazio"
                elif len(dom1) < 2 or not dom1.isalpha():
                    message = f"TLD deve possuir apenas letras encerrar com pelo menos 2!"

        print(message)


class Senha(Validador):
#Pelo menos 8 caracteres
#Pelo menos uma maiúscula
#Pelo menos um símbolo
#Pelo menos um digito
    def validar(self, senha):
        symbol = '!@#$%¨&*()-_=+^~.,;:?\/|'
        letras = 'abcdefghijklmnopqrstuvwxyz'
        numeros = '0123456789'

        message = f'Senha válida!'
        if len(senha) < 8:
            message = 'Senha inválida! Possui menos do que 8 caracteres.'
        elif not any(s in symbol for s in senha):
            message = 'Senha inválida! Deve possuir ao menos um símbolo.'
        elif not any(letras.isupper() for letras in senha):
            message = 'Senha inválida! Deve possuir ao menos uma letra maiúscula.'
        elif not any(n in numeros for n in senha):
            message = 'Senha inválida! Deve possuir ao menos um número.'
        
        print(message)

def validar_dado(validar, valor):
    if isinstance(validar, Validador):
        validar.validar(valor)

def main():

    validar_dado(Usuario(), "matheus")
    validar_dado(Email(),'matheus@cursoemvideo.com.br')
    validar_dado(Senha(),'Marcosssss14!')

main()

