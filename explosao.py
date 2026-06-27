# explosao.py - gerencia animações de explosão e som quando uma nave é destruída
from PPlay.sound import *
from PPlay.sprite import *


class EfeitoExplosao:
    """Representa uma explosão animada que toca som ao ser criada."""
    def __init__(self, x, y):
        self.frames = ["images/frames_explosao/one.png", "images/frames_explosao/two.png", "images/frames_explosao/three.png", "images/frames_explosao/four.png", "images/frames_explosao/five.png"]
        self.frame_atual = 0
        self.tempo_acumulado = 0
        self.intervalo = 0.1
        self.ativa = True
        self.som = Sound("explosao_bomba.mp3")
        self.som.set_volume(30)
        self.som.play()

        #pegar primeiro frame para colocar na posicao correta
        self.sprite = Sprite(self.frames[self.frame_atual])
        self.sprite.x = x-(self.sprite.width/2) #depois colocar posicoes certinhas da nave atingida
        self.sprite.y = y-(self.sprite.height/2)

    def update(self, dt):
        """Avança o frame da animação de explosão e desativa ao terminar."""
        self.tempo_acumulado += dt
        if self.tempo_acumulado >=self.intervalo:
            self.tempo_acumulado = 0
            self.frame_atual += 1

            if self.frame_atual <len(self.frames):
                x_atual = self.sprite.x
                y_atual = self.sprite.y
                self.sprite = Sprite(self.frames[self.frame_atual]) 
                self.sprite.x = x_atual
                self.sprite.y = y_atual
            else:
                self.ativa = False
    def draw(self):
        if self.ativa:
            self.sprite.draw()
