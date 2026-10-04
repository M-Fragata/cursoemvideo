## Crie um pequeno sistema modularizado que permita cadastrar pessoas pelo seu nome e idade em um arquivo de texto simples. O sistema só vai ter 2 opções: cadastrar uma nova pessoa e listar todas as pessoas cadastradas.

from time import sleep
from utils import lista, cadastrar

while True:
    print('='*30)
    print('MENU PRINCIPAL')
    print('='*30)
    print('1 - Ver pessoas cadastradas')
    print('2 - Cadastrar nova pessoa')
    print('3 - Sair do sistema')
    print('='*30)

    try:
        option = int(input('Sua Opção: '))
    except:
        print('Opção inválida! Tente novamente!')
    else:
        if option == 1:
            lista()
        elif option == 2:
            cadastrar()
        elif option == 3:
            print('Saindo do sistema, até mais tarde!')
            break
        else:
            print('Opção inválida! Tente novamente!')
    sleep(1)