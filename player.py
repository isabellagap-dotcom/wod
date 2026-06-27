# player.py - controla o jogador e seus tiros
# Define o player principal, movimentação, disparo normal e disparo especial high_fire.
from PPlay.sprite import *
from PPlay.sound import *
from tiro_fire_ball import TiroHighFire

class Player:
    """Classe que cria o jogador, seus tiros e seus controles."""
    def __init__(self, window):
        self.window = window
        self.player = Sprite("images/Player.png")
        self.player.x = window.width // 2 - self.player.width // 2
        self.player.y = window.height - self.player.height - 10
        self.speed_x = 6
        self.speed_y = 6
        self.vida = 50

        # sobre o tiro
        self.tiro = Sprite("images/frames_explosao/one.png")
        self.fire_sound = Sound("sounds/dragon_fire.mp3")
        self.fire_sound.set_volume(30)
        self.lista_tiros = []
        self.lista_rastro = []
        self.time_intervalo = 0
        self.cooldown_tiro = 0.3

        # dimensões do high_fire para centralizar o tiro ← CORREÇÃO
        _tmp = TiroHighFire(0, 0)
        self.width_high_fire  = _tmp.width
        self.height_high_fire = _tmp.height

    def intervalo(self, dt):
        self.time_intervalo += dt

    def move(self, keyboard):
        if keyboard.key_pressed("UP") and self.player.y > 0:
            self.player.y -= self.speed_y
        if keyboard.key_pressed("DOWN") and self.player.y < self.window.height - self.player.height:
            self.player.y += self.speed_y
        if keyboard.key_pressed("LEFT") and self.player.x > 0:
            self.player.x -= self.speed_x
        if keyboard.key_pressed("RIGHT") and self.player.x < self.window.width - self.player.width:
            self.player.x += self.speed_x

    def shoot(self, keyboard, dt):
        if keyboard.key_pressed("SPACE") and self.time_intervalo >= self.cooldown_tiro:
            novo_tiro = Sprite("images/frames_explosao/one.png")
            novo_tiro.x = self.player.x + (self.player.width // 2) - (novo_tiro.width // 2)
            novo_tiro.y = self.player.y - novo_tiro.height
            novo_tiro.dano = 1
            self.lista_tiros.append(novo_tiro)
            self.fire_sound.play()
            self.time_intervalo = 0

        for tiro in self.lista_tiros:
            tiro.y -= 400 * dt

        self.lista_tiros = [tiro for tiro in self.lista_tiros if tiro.y > -tiro.height]

    def shoot_high_fire(self, keyboard, dt):
        if keyboard.key_pressed("SPACE") and self.time_intervalo >= self.cooldown_tiro:
            novo_tiro = TiroHighFire(
                x = self.player.x + (self.player.width  // 2) - (self.width_high_fire  // 2),
                y = self.player.y - self.height_high_fire
            )
            self.lista_tiros.append(novo_tiro)
            self.fire_sound.play()
            self.time_intervalo = 0

        for tiro in self.lista_tiros:
            if isinstance(tiro, TiroHighFire):
                tiro.update(dt)
            else:
                tiro.y -= 400 * dt

        self.lista_tiros = [t for t in self.lista_tiros if t.y > -t.height]

    def get_tiros(self):
        return self.lista_tiros

    def draw(self):
        self.player.draw()
        for tiro in self.lista_tiros:
            tiro.draw()