## Crie um código em python que teste se o site pudim.com.br está acessível pelo computador usado. Dica: você pode usar o comando ping do sistema operacional, ou então, acessar a URL com a biblioteca urllib.

from urllib import request, error

def main():

    headers = {'User-Angent': 'Mozilla/5.0'}
    req = request.Request('https://google.com.br', headers=headers)
    try:
        site = request.urlopen(req)
    except error.URLError as erro:
        print("URL não acessível no momento.")
        print(f"Motivo da falha: {erro.reason}")
    else:
        print(f"URL ACESSIVEL!")
        print(site.read())

main()