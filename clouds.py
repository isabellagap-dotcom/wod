# clouds.py - gerencia nuvens de fundo que aparecem e descem na tela
from PPlay.sprite import *
import random


class CloudManager:
    """Controla o spawn, movimentação e desenho das nuvens do cenário."""
    def __init__(self, window):
        self.window = window
        self.nuvens_passadas = []
        self.nuvens_arquivos = [
            "images/Clouds/cloud1.png",
            "images/Clouds/cloud2.png",
            "images/Clouds/cloud3.png",
            "images/Clouds/cloud4.png",
            "images/Clouds/cloud5.png",
        ]
        self.time_fundo = 0
        self.spawn_rate = 1.0 # Tempo em segundos para nascer uma nova nuvem
        self.speed = 150 # Velocidade das nuvens

    def update(self, dt):
        """Atualiza o estado das nuvens: nova criação e movimentação."""
        self.time_fundo += dt
        
        # Criação de nuvens
        if self.time_fundo >= self.spawn_rate:
            nuvem = Sprite(random.choice(self.nuvens_arquivos))
            nuvem.x = random.randint(-50, self.window.width+50)#int(self.window.width - nuvem.width))
            nuvem.y = -nuvem.height
            self.nuvens_passadas.append(nuvem)
            self.time_fundo = 0

        # Atualiza posições
        for nuvem in self.nuvens_passadas:
            nuvem.y += self.speed * dt

        # Filtra apenas as nuvens que ainda estão na tela
        self.nuvens_passadas = [n for n in self.nuvens_passadas if n.y <= self.window.height]

    def draw(self):
        for nuvem in self.nuvens_passadas:
            nuvem.draw()