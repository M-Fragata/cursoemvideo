# Crie a classe Gamer, onde podemos cadastrar nome, nick e os jogos favoritos de uma pessoa. Crie também uim método que permita mostrar a ficha desse gamer.

from time import sleep

db_file = './modulo04/exercises/db020.txt'

class Gamer:
    def __init__(self, nome, nick):
        self.nome = nome
        self.nick = nick

    def adicionar(self, jogo, favorite = False):
        try:
            with open(db_file, 'a') as database:
                database.write(f'{jogo};{favorite}\n')
                print(f'cadastrando o jogo: {jogo}...')
            sleep(1)
            print(f'{jogo} cadastrado com sucesso!')
        except:
            print(f'Falha ao cadastrar {jogo}.')
    
    def favoritar(self):
        jogos = []
        try:
            with open(db_file, 'r') as database:
                linhas = database.readlines()
                for i,linha in enumerate(linhas):
                    dado = linha.replace("\n","").split(";")
                    if dado[1] == "False":
                        jogos.append([i, dado[0]])

            if len(jogos) == 0:
                print(f'Não possui jogos disponíveis para favoritar!')
                return

            print(f'Informe qual jogo abaixo deseja favoritar: ')
            for j in jogos:
                print(f'[{j[0]} - {j[1]}]')
            print('[999 - Sair]')
            jogo = int(input(" "))

            if jogo == 999: return

            status = False
            jogo_fav = []

            for j in jogos:
                if j[0] == jogo:
                    status = True
                    jogo_fav = j

            if status:
                print(f'Favoritando {jogo_fav[1]}...')
                linhas[jogo_fav[0]] = f'{jogo_fav[1]};True\n'
                with open(db_file, 'w') as database:
                    database.writelines(linhas)
            else:
                print(f'Jogo não encontrado!')

        except ValueError:
            print("Erro de digitação!")
        except FileNotFoundError:
            print("Erro ao listar jogos!")
        except:
            print("Erro inesperado! Tente novamente mais tarde!")

    def lista(self):
        print(f'Jogador <{self.nick}>')
        print(f'Nome real: {self.nome}')
        print(f'Jogos favoritos:')
        try:
            with open(db_file, 'r') as database:
                for db in database:
                    dado = db.strip().split(';')
                    fav = "❤️" if dado[1] == "True" else ''
                    print(f'{fav} {dado[0]}')
        except:
            print("Nenhum jogo cadastrado!")
    
gamer = Gamer('Matheus', 'MATH')

while True:
    print('----------------------')
    print('[1] - Adicionar Jogo ')
    print('[2] - Favoritar Jogo ')
    print('[3] - Listar Jogos ')
    print('[4] - Sair ')
    print('----------------------')

    try:
        action = int(input('Informe a ação desejada: '))
        sleep(1)
        if action == 1:
            jogo = str(input('Informe o jogo desejado: ')).strip().title()
            gamer.adicionar(jogo)
        elif action == 2:
            gamer.favoritar()
        elif action == 3:
            gamer.lista()
        elif action == 4:
            break
        else:
            print("Opção não existe, tente novamente!")
    except ValueError:
        print("Precisa inserir um número inteiro! Tente novamente!")
        continue

    sleep(1)