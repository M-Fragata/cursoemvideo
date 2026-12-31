# Fazendo exercicio 039 acompanhando a aula

from abc import ABC, abstractmethod
import re


class Validador(ABC):
    @abstractmethod
    def validar(self, valor):
        pass

class Email(Validador):

    def validar(self, valor) -> bool:
        regex = r'^[a-z0-9._%+]+@[a-z0-9.-]+\.[a-z0-9]{2,}$'
        if re.fullmatch(regex, valor):
            return True
        else:
            return False

class Senha(Validador):

    def validar(self, valor) -> bool:
        regex = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*[@!#$%¨&*()_+-]).{8,}$'
        if re.fullmatch(regex,valor):
            return True
        else:
            return False

class Usuario(Validador):
    def validar(self, valor) -> bool:
        regex = r'^[a-z0-9_]{5,20}$'
        if re.fullmatch(regex,valor):
            return True
        else:
            return False

def validar_dado(metodo, valor):
    result = metodo.validar(valor)
    print(f"Valor: {valor} é válido? {'SIM' if result else 'NÃO'}")

def main():
    validando_usuario = validar_dado(Usuario(),'matheus')
    validando_email = validar_dado(Email(),'matheus123@gmail.com')
    validando_senha = validar_dado(Senha(), 'Senha123!')

main()