# Simule o sistema de batalha entre personagens de um RPG. 22:16

from time import sleep
from rich import inspect
from random import randint
from abc import ABC, abstractmethod

class Personagem(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        self.vida_atual = vida
        #self.golpes = golpes

    def atacar(self, alvo, força):

        escolhendo_ataque = randint(0, len(self.golpes) - 1)
        ataque = self.golpes[escolhendo_ataque]
        ataque_nome = ataque['Nome']
        base_damage = ataque['Base_damage']

        porcentagem_damage = randint(base_damage[0], base_damage[1]) / 100
        damage = força * porcentagem_damage
        alvo_nome = alvo.nome
        alvo_vida = alvo.vida
        alvo.receber_dano(damage)
        print(f"{self.nome} atacou o {alvo_nome} com {ataque_nome} causando {damage:.0f} de dano - ❤️  {alvo.vida_atual:.0f}/{alvo_vida}")
        if alvo.vida_atual == 0:
            print(f'{self.nome} ganhou a batalha, {alvo_nome} desmaiou!')
            return False
        else:
            self.curar(damage)
            return True
        
    def receber_dano(self, dano):
        if self.vida_atual <= 0:
            print(f'{self.nome} está desmaiado!')
        else:
            if self.vida_atual < dano:
                self.vida_atual = 0
                
            else:
                self.vida_atual -= dano

    @abstractmethod
    def curar(self, damage):
        pass

class Guerreiro(Personagem):

    def curar(self, damage):
        opcoes_curas = randint(0, len(self.curas) - 1)
        cura = self.curas[opcoes_curas]
        cura_nome = cura['Nome']
        cura_percent = cura['Base_health']
        cura_total = randint(cura_percent[0], cura_percent[1])
        cura_real = cura_total * damage

        if self.vida_atual == self.vida:
            pass
        elif cura_real + self.vida_atual > self.vida:
            self.vida_atual = self.vida
            print(f'{self.nome} restaurou a vida máxima com a {cura_nome}, ❤️  {self.vida_atual}/{self.vida}')
        else:
            self.vida_atual += cura_real
            print(f'{self.nome} se curou +{cura_real:.1f} com a {cura_nome}, ❤️  {self.vida_atual}/{self.vida}')

    golpes = {
            'Nome': 'golpe rápido',
            'Base_damage': [1,14]
            },{
            'Nome': 'golpe pesado',
            'Base_damage': [13, 20]
    }
    curas = {
        'Nome': 'cura rápida',
        'Base_health': [1, 2]
        },{
        'Nome': 'cura do anjo',
        'Base_health': [3, 5]
    }

class Mago(Personagem):

    def curar(self, damage):
        opcoes_curas = randint(0, len(self.curas) - 1)
        cura = self.curas[opcoes_curas]
        cura_nome = cura['Nome']
        cura_percent = cura['Base_health']
        cura_total = randint(cura_percent[0], cura_percent[1])
        cura_real = cura_total * damage / 10

        if self.vida_atual == self.vida:
            pass
        elif cura_real + self.vida_atual > self.vida:
            self.vida_atual = self.vida
            print(f'{self.nome} restaurou a vida máxima com a {cura_nome}, ❤️  {self.vida_atual}/{self.vida}')
        else:
            self.vida_atual += cura_real
            print(f'{self.nome} se curou +{cura_real:.1f} com a {cura_nome}, ❤️  {self.vida_atual}/{self.vida}')

    golpes = {
            'Nome': 'bola de fogo',
            'Base_damage': [1,15]
            },{
            'Nome': 'meteóro de fogo',
            'Base_damage':[15, 25]
            }

    curas = {
        'Nome': 'cura rápida',
        'Base_health': [1, 2]
    },{
        'Nome': 'cura do anjo',
        'Base_health': [3, 5]
    }

def main():

    p1 = Guerreiro("Guereiro Bon", 1250)
    p2 = Mago("Merlyn", 650)

    while True:
        if not p2.atacar(p1, 2500):
            break
        sleep(1)
        if not p1.atacar(p2, 1250):
            break
        sleep(1)
        
    
main()
