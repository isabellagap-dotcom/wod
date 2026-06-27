# player.py - controla o jogador e seus tiros
# Define o player principal, movimentação, disparo normal e disparo especial high_fire.
from PPlay.sprite import *
from PPlay.sound import *

class Player:
    """Classe que cria o jogador, seus tiros e seus controles."""
    def __init__(self, window):
        self.window = window
        self.player = Sprite("images/Player.png")
        # Centraliza o player na base da tela
        self.player.x = window.width // 2 - self.player.width // 2
        self.player.y = window.height - self.player.height - 10
        self.speed_x = 4
        self.speed_y = 4
        self.vida = 50

        #sobre o tiro
        self.tiro = Sprite("images/frames_explosao/one.png")
        self.fire_sound = Sound("sounds/dragon_fire.mp3")
        self.fire_sound.set_volume(30)  # carrega o som do tiro
        self.lista_tiros = []
        self.lista_rastro = []
        self.time_intervalo = 0
        self.cooldown_tiro = 0.3 # delay de 0.3 segundos entre os tiros
    
    def intervalo(self, dt):
        """Atualiza o temporizador de cooldown do tiro do jogador."""
        self.time_intervalo += dt  # Controla o tempo entre um tiro e outro
        
    
    def move(self, keyboard):
        """Move o jogador conforme as teclas de direção pressionadas."""
        if keyboard.key_pressed("UP") and self.player.y > 0:
            self.player.y -= self.speed_y
        if keyboard.key_pressed("DOWN") and self.player.y < self.window.height - self.player.height:
            self.player.y += self.speed_y
        if keyboard.key_pressed("LEFT") and self.player.x > 0:
            self.player.x -= self.speed_x
        if keyboard.key_pressed("RIGHT") and self.player.x < self.window.width - self.player.width:
            self.player.x += self.speed_x
    def shoot(self, keyboard, dt):
            """Faz o jogador atirar com projéteis normais quando aperta ESPAÇO."""
            # 1. CRIAÇÃO DO TIRO: Só acontece quando aperta ESPAÇO e o cooldown resetou
            if keyboard.key_pressed("SPACE") and self.time_intervalo >= self.cooldown_tiro:
                # IMPORTANTE: Criar um NOVO Sprite para cada tiro, senão você moverá o mesmo objeto sempre
                novo_tiro = Sprite("images/frames_explosao/one.png")
                novo_tiro.x = self.player.x + (self.player.width // 2) - (novo_tiro.width // 2)
                novo_tiro.y = self.player.y - novo_tiro.height
                novo_tiro.dano = 1  # Dano padrão
                
                self.lista_tiros.append(novo_tiro)
                self.fire_sound.play()  # Toca o som do tiro
                self.time_intervalo = 0 # Reseta o cooldown

           
            for tiro in self.lista_tiros:
                tiro.y -= 400 * dt  # Move todos os tiros existentes para cima

            # Remove da lista os tiros que já sumiram pelo topo da tela
            self.lista_tiros = [tiro for tiro in self.lista_tiros if tiro.y > -tiro.height]

    def shoot_high_fire(self, keyboard, dt):
            """Dispara um tiro especial de alto dano quando espaço é pressionado."""
            # Dispara fogo com poder (high_fire)
            if keyboard.key_pressed("SPACE") and self.time_intervalo >= self.cooldown_tiro:
                # Criar tiro com sprite especial
                novo_tiro = Sprite("images/frames_explosao/five.png")
                novo_tiro.x = self.player.x + (self.player.width // 2) - (novo_tiro.width // 2)
                novo_tiro.y = self.player.y - novo_tiro.height
                novo_tiro.dano = 999  # Dano massivo (derruba qualquer nave com um tiro)
                novo_tiro.tipo_tiro = "high_fire"
                
                self.lista_tiros.append(novo_tiro)
                self.fire_sound.play()  # Toca o som do tiro
                self.time_intervalo = 0 # Reseta o cooldown

           
            for tiro in self.lista_tiros:
                tiro.y -= 400 * dt  # Move todos os tiros existentes para cima

            # Remove da lista os tiros que já sumiram pelo topo da tela
            self.lista_tiros = [tiro for tiro in self.lista_tiros if tiro.y > -tiro.height]

    def get_tiros(self):
        return self.lista_tiros

    def draw(self):
        self.player.draw()
        for tiro in self.lista_tiros:
            tiro.draw()