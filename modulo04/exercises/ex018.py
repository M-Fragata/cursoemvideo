# Crie uma classe Churrasco, onde seja possível informar quantas pessoas vão participar e mostre quanto de carne deve ser comprado, o custo total do churrasco e o preço por pessoa.
#Considere:
#Consumo padrão: 400g por pessoa
# Preço: R$ 82,40/Kg

from rich import print
from rich.panel import Panel
from rich.traceback import install
install()

consumo_pessoa = 0.4 #kg
price_carne = 82.40 #reais

class Churrasco:
    def __init__(self, titulo, pessoas):
        self.titulo = titulo
        self.pessoas = pessoas
        
    def analisar(self):
        total_consumo = self.pessoas * consumo_pessoa
        total_price = total_consumo * price_carne
        price_pessoa = total_price / self.pessoas

        return Panel(f'Analisando [green]{self.titulo}[/] com [blue]{self.pessoas} convidados[/]\nCada participante comerá {consumo_pessoa}Kg e cada Kg custa R${price_carne:.2f}\nRecomendo [blue]comprar {total_consumo:.1f}Kg[/] de carne\nO custo total será de [green]R${total_price:.2f}[/]\nCada pessoa pagará [yellow]R${price_pessoa:.2f}[/] para participar.',title=f'{self.titulo}', width=70)

churrasco = Churrasco('Churras dos amigos', 6)
print(churrasco.analisar())
