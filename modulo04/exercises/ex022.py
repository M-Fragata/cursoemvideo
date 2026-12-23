# Crie uma classe ControleRemoto, onde vamos simular o funcionamento de um controle simples (canal, volume e liga/desliga)

import os
from rich import print
from rich.panel import Panel

class ControleRemoto:
    def __init__(self):
        self.ligado = False
        self.canal = 1
        self.volume = 1
    
    def painel_tv(self):
        ligado = f"CANAL  = " 
        for c in range(1, 6):
            if c == self.canal: ligado += f"[black on yellow] {c} [/]"
            else: ligado += f" {c} "
        ligado += "\n"
        ligado += "VOLUME = "
        for c in range(1, 6):
            if c <= self.volume: ligado += "[on cyan] [/]"
            else: ligado += "[on grey37] [/]"

        conteudo = ligado if self.ligado else "[red]:prohibited: A TV está desligada[/]"
        print(Panel(conteudo, title='[ TV ]', width=30))
        print(f"< CH{self.canal} >   - VOL{self.volume} +", end=" ")

    def liga_desliga(self):
        self.ligado = not self.ligado
        
    def canal_mais(self):
        if not self.ligado: return
        if self.canal == 5:
            self.canal = 1
        else:
            self.canal += 1

    def canal_menos(self):
        if not self.ligado: return
        if self.canal == 1:
            self.canal = 5
        else:
            self.canal -= 1
    
    def volume_mais(self):
        if not self.ligado: return
        if self.volume < 5:
            self.volume += 1

    def volume_menos(self):
        if not self.ligado: return
        if self.volume > 1:
            self.volume -= 1


CR1 = ControleRemoto()

while True:
    os.system('cls')
    CR1.painel_tv()
    
    comando = str(input(" ")).strip()
    if comando == "@":
        CR1.liga_desliga()
    elif comando == ">":
        CR1.canal_mais()
    elif comando == "<":
        CR1.canal_menos()
    elif comando == "+":
        CR1.volume_mais()
    elif comando == "-":
        CR1.volume_menos()
    elif comando == "0":
        break
    else:
        continue