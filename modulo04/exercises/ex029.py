# Simule um diário secreto orientado a objetos

class Diario:
    def __init__(self, senha):
        self.__segredos = []
        self.__senha = senha

    def escrever(self, msg):
        self.__segredos.append(msg.strip())
    
    def ler(self, senha):
        if senha == self.__senha:
            if len(self.__segredos) == 0:
                print(f'Nenhum segredo registrado!')
            else:    
                for i, segredo in enumerate(self.__segredos):
                    print(f'{i+1} - {segredo}')
        else:
            print('Senha inválida, tente novamente!')

def main():

    d = Diario(12345)
    d.escrever('Hoje acordei às 7 horas e comecei os exercícios de python!')
    d.__senha = 123
    d.ler(123)
    d.ler(12345)

main()
