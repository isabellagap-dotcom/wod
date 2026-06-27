# enemies.py - controle e criação das naves inimigas
# Define tipos de aviões, lógica de spawn, tiros inimigos e comportamento do big boss.
import random
from PPlay.sprite import *
from PPlay.sound import *

avioes = {
  "focke_wulf": {
    "velocidade": 250,
    "dano": 1,
    "vidas": 1,
    "image": "images/avioes/fw.png", 
    "cooldown_tiro": 1
  },
  "MBF": {
    "velocidade": 100,
    "dano": 1,
    "vidas": 2,
    "image": "images/avioes/mbf.png",
    "cooldown_tiro": 0.8
  },
  "he_111": {
    "velocidade": 50,
    "dano": 0, # nao atira
    "vidas": 3,
    "image": "images/avioes/he_111.png",
    "cooldown_tiro": 999999 # Um tempo absurdamente alto para simular que não atira
  },
  "big_boss": {
    "velocidade": 60,
    "dano": 1,
    "vidas": 15,
    "image": "images/avioes/Sprite_final.png",
    "cooldown_tiro": 0.5
  }
  # o "big_boss" de fora da lista comum para ele não spawnar aleatoriamente no meio do jogo comum
}

lista_enemies = ["focke_wulf", "MBF", "he_111", "focke_wulf", "focke_wulf", "focke_wulf", "focke_wulf", "focke_wulf", "focke_wulf"]

class InimigaNave: 
    """Gerencia o spawn, movimentação e disparo de naves inimigas."""
    def __init__(self, window):
        self.window = window
        self.spawn_rate = 3
        self.time = 0
        
        self.naves_passadas = []
        self.lista_tiros = []
        self.big_boss_ativo = False

    def update(self, dt):
        """Atualiza o estado das naves: spawn, movimento, tiros e remoção."""
        self.time += dt

        # 1. SPAWN ALEATÓRIO DE NAVES
        if self.time >= self.spawn_rate:
            tipo_sorteado = random.choice(lista_enemies)
            dados_aviao = avioes[tipo_sorteado]
            
            nova_nave = Sprite(dados_aviao["image"])
            nova_nave.x = random.randint(0, int(self.window.width - nova_nave.width))
            nova_nave.y = -nova_nave.height
            
            nova_nave.tipo = tipo_sorteado
            nova_nave.velocidade = dados_aviao["velocidade"]
            nova_nave.vida = dados_aviao["vidas"]
            nova_nave.dano = dados_aviao["dano"]
            nova_nave.cooldown_tiro = dados_aviao["cooldown_tiro"]
            nova_nave.time_intervalo = 0

            # vel_x sorteado uma única vez no spawn
            if tipo_sorteado == "focke_wulf":
                nova_nave.vel_x = random.choice([-1, -0.5, 0, 0.5, 1]) * nova_nave.velocidade * 0.6
            else:
                nova_nave.vel_x = 0
            
            self.naves_passadas.append(nova_nave)
            self.time = 0

        # 2. MOVIMENTO DAS NAVES
        for nave in self.naves_passadas:
            nave.y += nave.velocidade * dt
            nave.x += getattr(nave, 'vel_x', 0) * dt

            # Se for focke_wulf, rebate nas bordas da tela
            if nave.tipo == "focke_wulf":
                if nave.x < 0:
                    nave.x = 0
                    nave.vel_x *= -1
                elif nave.x > self.window.width - nave.width:
                    nave.x = self.window.width - nave.width
                    nave.vel_x *= -1

            nave.time_intervalo += dt
        
        # 3. LÓGICA DE TIROS
        self.shoot(dt)

        # 4. LÓGICA DE SAÍDA DA TELA
        self.naves_passadas_removidas = [n for n in self.naves_passadas if n.y > self.window.height]
        self.naves_passadas = [n for n in self.naves_passadas if n.y <= self.window.height]
        
        # Se o big boss foi destruído, resetar a flag
        if self.big_boss_ativo and not any(n.tipo == "big_boss" for n in self.naves_passadas):
            self.big_boss_ativo = False
        
        self.lista_tiros = [tiro for tiro in self.lista_tiros if tiro.y < self.window.height + tiro.height]

    def shoot(self, dt):
        for nave in self.naves_passadas:
            if nave.time_intervalo >= nave.cooldown_tiro:
                novo_tiro = Sprite("images/frames_explosao/two.png")
                novo_tiro.x = nave.x + (nave.width // 2) - (novo_tiro.width // 2)
                novo_tiro.y = nave.y + nave.height
                novo_tiro.dano = nave.dano 
                self.lista_tiros.append(novo_tiro)
                nave.time_intervalo = 0

        for tiro in self.lista_tiros:
            tiro.y += 450 * dt  
            
    def get_naves(self):
        return self.naves_passadas

    def get_tiros(self):
        return self.lista_tiros

    def get_naves_passadas_removidas(self):
        return getattr(self, 'naves_passadas_removidas', [])

    def spawn_big_boss(self):
        """Spawna o big boss no meio da tela"""
        if not self.big_boss_ativo:
            dados_aviao = avioes["big_boss"]
            
            nova_nave = Sprite(dados_aviao["image"])
            nova_nave.x = self.window.width // 2 - nova_nave.width // 2
            nova_nave.y = -nova_nave.height
            
            nova_nave.tipo = "big_boss"
            nova_nave.velocidade = dados_aviao["velocidade"]
            nova_nave.vida = dados_aviao["vidas"]
            nova_nave.dano = dados_aviao["dano"]
            nova_nave.cooldown_tiro = dados_aviao["cooldown_tiro"]
            nova_nave.time_intervalo = 0
            # sem vel_x — getattr cuida disso no loop de movimento
            
            self.naves_passadas.append(nova_nave)
            self.big_boss_ativo = True

    def draw(self):
        for nave in self.naves_passadas:
            nave.draw()
        for tiro in self.lista_tiros:
            tiro.draw()