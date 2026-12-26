# Crie uma classe que gerencie a hash SHA256 de uma senha.

import hashlib
class Credencial:
    def __init__(self):
        self.__hash = ""
    
    @property
    def senha(self):
        return self.__hash
    
    @senha.setter
    def senha(self, senha):
        self.__hash = hashlib.sha256(senha.encode()).hexdigest()


    def validar(self, senha):
        if hashlib.sha256(senha.encode()).hexdigest() == self.__hash:
            return True
        else:
            return False

def main():
    c1 = Credencial()
    c1.senha = 'samsung'
    print(c1.senha)
    print('Validado com sucesso!') if c1.validar('samsung') else print('Usuário não validado!')

main()