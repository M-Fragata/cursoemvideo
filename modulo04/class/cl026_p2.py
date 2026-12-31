class Porta:
    def abrir(self):
        print(f'Girar a maçaneta e empurrar/puxar a porta.')

class Empresa:
    def abrir(self):
        print(f'Vá ao portal do empreendedor com toda a documentação e abra seu CNPJ.')

class Ovo:
    def abrir(self):
        print(f'Quebre a casca com um garfo e separe as partes sobre uma frigideira.')
    
class Pedra:
    pass

def main():

    porta = Porta()
    empresa = Empresa()
    ovo = Ovo()
    pedra = Pedra()

main()