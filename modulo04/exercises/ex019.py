# Crie uma classe Livro, que vai simular a passagem de páginas de um livro, considerando também se o usuário chegou ao fim da leitura.

from rich import print

class Livro:

    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
        self.atual_page = 1
        print(f"[blue]Você acabou de abrir o livro [red]'{self.title}'[/] que tem [green]{self.pages} páginas[/] no total. Você agora está na página [yellow]{self.atual_page}[/][/]")

    def avancar_paginas(self, jump):

        counter = 0

        if self.atual_page == self.pages:
            print(f'Você chegou no final do livro {self.title} página {self.atual_page}/{self.pages}.')
        elif jump <= 0:
            print(f'[blue]Você NÃO avançou nenhuma página, atualmente está na [/][yellow]página {self.atual_page}/{self.pages}[/] do livro [yellow]{self.title}[/].')
        else:
            for c in range(self.atual_page + 1, self.atual_page + jump + 1):
                if c > self.pages:
                    break
                else:
                    print(f'pág{c - 1}', end=' => ')
                    self.atual_page += 1
                    counter += 1
            print(f'[blue]Você avançou {counter} páginas e agora está na [/][yellow]página {self.atual_page}/{self.pages}' if counter > 0 else '')
            if self.atual_page >= self.pages:
                print()
                print(f"Você chegou ao final do livro '{self.title}'")

    def retornar_paginas(self, jump):

        counter = 0

        if jump <= 0:
            print(f'[blue]Você NÃO retornou nenhuma página, atualmente está na [/][yellow]página {self.atual_page}/{self.pages}[/] do livro [yellow]{self.title}[/].')
        elif self.atual_page == 1:
            print(f'Você está na página {self.atual_page}/{self.pages} do livro {self.title}')
        else:
            for c in range(self.atual_page, self.atual_page - jump, -1):
                if c <= 1:
                    break
                else:    
                    print(f'pág{c}', end=' <= ')
                    self.atual_page -= 1
                    counter += 1
            print(f'[blue]Você retornou {counter} páginas e agora está na [/][yellow]página {self.atual_page}/{self.pages}' if counter > 0 else '')

livro = Livro('Harry Potter 1', 20)

while True:
    print('---------------------------------')
    print('[ 1 ] Avançar Página')
    print('[ 2 ] Voltar Página')
    print('[ 3 ] Sair')
    print('---------------------------------')
    try:
        action = int(input('Informe a ação desejada: '))
        act = 'Avançar' if action == 1 else 'Retroceder'
        if action in (1, 2):
            jump = int(input(f'Informe quantas páginas deseja {act}? '))
    except ValueError:
        print(f"Você não digitou um número inteiro! Tente novamente!")
        continue

    if action == 1:
        livro.avancar_paginas(jump)
    elif action == 2:
        livro.retornar_paginas(jump)
    elif action == 3:
        break
    else:
        print(f"Valor digitado não consta nas opções, tente novamente!")


    