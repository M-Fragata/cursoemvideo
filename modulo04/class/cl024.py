# Aula 24 - Encapsulamento: Getters, Setters e @property (Parte 2)
#
# 1. O QUE SÃO GETTERS E SETTERS?
#    São métodos criados para controlar a LEITURA (get) e a ALTERAÇÃO (set)
#    de atributos protegidos (_) ou privados (__).
#    - Estilo clássico (Java/C++): conta.get_saldo() / conta.set_saldo(500)
#    - Estilo Pythônico: @property e @atributo.setter!
#
# 2. @property (GETTER PYTHÔNICO — LEITURA)
#    O decorador @property permite acessar um método COMO SE FOSSE um atributo
#    normal (sem parênteses!):
#
#    @property
#    def saldo(self):
#        return self.__saldo
#
#    -> Uso: print(conta.saldo)   # chama o método por baixo dos panos!
#    -> DICA: Se você criar SÓ @property (sem setter), o atributo vira
#       SOMENTE LEITURA! Tentar fazer conta.saldo = 0 dá AttributeError!
#
# 3. @nome.setter (SETTER PYTHÔNICO — ALTERAÇÃO COM VALIDAÇÃO)
#    Permite interceptar o sinal de "=" (conta.saldo = 500) para validar
#    o valor antes de gravar no atributo interno:
#
#    @saldo.setter
#    def saldo(self, valor):
#        if valor < 0:
#            raise ValueError("Saldo não pode ser negativo!")
#        self.__saldo = valor
#
# 4. PEGADINHA CLÁSSICA (CUIDADO COM LOOP INFINITO!)
#    Dentro do @property e do @setter, SEMPRE use o atributo interno
#    (self._saldo ou self.__saldo), NUNCA self.saldo — senão ele chama
#    a si mesmo infinitamente e dá RecursionError!
#
# 5. PONTE COM JAVASCRIPT / TYPESCRIPT (QUE VOCÊ JÁ CONHECE!)
#    - Python:     @property def saldo(self)   / @saldo.setter def saldo(self, v)
#    - JS / TS:    get saldo()                 / set saldo(v)
#
# --- Espaço para os exemplos da aula abaixo ---

from rich import print, inspect


class Avaliacao:
    def __init__(self, nome, disciplina, nota):
        self.nome = nome
        self.disciplina = disciplina
        self._nota = nota
    
    #Getter e Setter utilizando @property
    # Criando atributo validável
    @property
    def nota(self): #getter
        return self._nota
    
    @nota.setter
    def nota(self, valor): #setter
        if 0 <= valor <= 10:
            self._nota = valor
        else:
            print('Nota inválida!')

    #Getter e Setter utilizando métodos
    #Métodos acessores
#   def get_nota(self): #Método Getter
#       return self._nota

#   def set_nota(self, valor): #Método Setter
#       if 0 <= valor <= 10:
#           self._nota = valor
#       else:
#           print('Nota inválida!')

def main():
    av1 = Avaliacao("Matheus", "Matemática", 9.8)
    av1.nota = 12
    inspect(av1, private=True)

if __name__ == "__main__":
    main()