## Validações de erro

while True:
    try:
        a = int(input('Numerador: '))
        b = int(input('Denominador: '))
        r = a / b
    ##except Exception as err:
        ##print(f'Problema encontrado foi {err.__class__}')
    except (ValueError, TypeError):
        print(f'Tivemos um problema com os tipos de dados que você digitou.')
    except (ZeroDivisionError):
        print(f'Não é possível dividir um número por zero!')
    except (KeyboardInterrupt):
        print(f'O usuário preferiu não informar os dados!')
    else: ## se deu certo
        print(f'O resultado é {r}')
        break
    finally: ## aparece tanto no erro quanto no acerto
        print(f'Volte sempre!')