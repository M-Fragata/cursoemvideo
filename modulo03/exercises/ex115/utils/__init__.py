db_file = './modulo03/exercises/ex115/db.txt'

def lista():
    print('='*30)
    print('PESSOAS CADASTRADAS')
    print('='*30)

    try:
        with open(db_file, 'r') as database:
            for db in database:
                dado = db.replace('\n', '').split(';')
                print(f"{dado[0]:<22} {dado[1]} anos")
    except:
        print('Ainda não há ninguém cadastrado!')

def cadastrar():
    while True:
        try:
            name = input('Nome: ').title().strip()
            age = int(input('Idade: '))
        except:
            print(f'Informação incorreta, tente novamente!')
        else:
            with open(db_file, 'a') as database:
                database.write(f'{name};{age}\n')
                print(f'cadastrando {name}...')
            break

def menu():
    print('='*30)
    print('MENU PRINCIPAL')
    print('='*30)
    print('1 - Ver pessoas cadastradas')
    print('2 - Cadastrar nova pessoa')
    print('3 - Sair do sistema')
    print('='*30)