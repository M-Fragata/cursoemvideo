## Reescreva a função leiaInt() que fizemos no desafio 104, incluindo agora a possibilidade da digitação de um número de tipo inválido. Aproveite e crie também uma função leiaFloat() com a mesma funcionalidade.

def leiaInt(msg):
    while True:
        try:   
            num = int(input(msg))
        except:
            print(f"Valor digitado inválido, tente novamente!")
        else:
            return num

n = leiaInt('Digite um número: ')
print(f"Você acabou de digitar o número {n}")