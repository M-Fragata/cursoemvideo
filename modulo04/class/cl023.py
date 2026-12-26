# Aula 23 - Encapsulamento: Público, Protegido e Privado (Parte 1)
#
# 1. O QUE É ENCAPSULAMENTO?
#    É o pilar da POO que PROTEGE os dados (atributos) de um objeto contra
#    acessos ou alterações indevidas de fora da classe.
#    Exemplo: impedir que alguém faça conta.saldo = -9999 direto, obrigando
#    a passar por métodos como depositar() e sacar() que validam as regras!
#
# 2. OS 3 NÍVEIS DE VISIBILIDADE EM PYTHON (CONVENÇÃO DOS UNDERLINES _)
#
#    - PÚBLICO (sem underline): self.nome
#      Pode ser acessado e alterado livremente de qualquer lugar.
#
#    - PROTEGIDO (1 underline): self._saldo
#      Convenção que avisa outros devs: "use apenas dentro da classe e
#      das subclasses (herança)". O Python NÃO bloqueia, mas não se deve
#      acessar diretamente de fora.
#
#    - PRIVADO (2 underlines): self.__senha
#      O Python aplica "Name Mangling": renomeia internamente para
#      _NomeDaClasse__senha, bloqueando o acesso direto via obj.__senha
#      (gera AttributeError) e evitando colisões em subclasses.
#
# 3. PONTE COM TYPESCRIPT / JAVASCRIPT (QUE VOCÊ JÁ CONHECE!)
#    - Python: self.x        | TypeScript: public x
#    - Python: self._x       | TypeScript: protected x
#    - Python: self.__x      | TypeScript: private x (ou #x no JS moderno)
#
# 4. DICA DE ENTREVISTA ("We are all consenting adults")
#    Em Python, encapsulamento é baseado em convenção e responsabilidade.
#    Mesmo um atributo privado (__senha) ainda existe internamente como
#    obj._NomeDaClasse__senha — o objetivo é evitar acidentes e deixar claro
#    o contrato da classe, não criar criptografia.
#    (Na Parte 2 você verá @property / getters e setters para ler e alterar
#    atributos protegidos de forma limpa e pythônica!)
#
# --- Espaço para os exemplos da aula abaixo ---

class ContaBancaria:
    """
    Cria uma conta bancária e permite fazer saques e depósitos
    """

    def __init__(self, id, nome, saldo = 0):
        self.id = id # Público (+)
        self._titular = nome # Protegido (#)
        self.__saldo = saldo # Privado (-)

    def __str__(self):
        #return f'A conta {self.id} de {self.titular} possui R${self.__saldo:,.2f} de saldo'
        return f"Estado atual da conta: {self.__dict__}"

    def depositar(self, value):
        value = abs(value)
        self.__saldo += value
        print(f'Depósito de {value} autorizado!')

    def sacar(self, value):
        value = abs(value)
        if value > self.__saldo:
            return print(f'Saque de R${value:,.2f} não autorizado! Ultrapassa valor em conta de R${self.__saldo:,.2f}')
        self.__saldo -= value
        print(f'Saque de {value} autorizado!')


def main():
    
    account1 = ContaBancaria(112, "Matheus", 2200)
    account1.depositar(-500)
    account1.sacar(-100)

    account1.saldo = 0

    print(account1)

main()



