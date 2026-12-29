# cores, emojis, tabelas e objetos mais visual com a biblioteca rich

from rich import print
from rich.panel import Panel
from rich.table import Table
from rich.traceback import install

install()

print("Olá, [red]mundo[/]! :earth_americas:")
print("Olá, [bold black on white]pequeno Gafanhoto[/] :vulcan_salute:")

caixa = Panel("[white]Esse aqui é um painel de exemplo[/]:+1:", title="Mensagem", style="red", width=38)
print(caixa)

tabela = Table(title="Produtos")
tabela.add_column("Produto", justify='left', style='red')
tabela.add_column("Preço", justify='center', style='blue')
tabela.add_row("Lápis","R$1,20")
print(tabela)

def divisao(x, y):
    return result

print(divisao(50,0))