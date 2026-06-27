# tiro_high_fire.py - tiro especial com rotação usando GameImage do PPlay
from PPlay.gameimage import GameImage

class TiroHighFire(GameImage):
    """Tiro especial que gira continuamente usando o sistema de rotação do GameImage."""
    def __init__(self, x, y):
        super().__init__("images/frames_explosao/five.png")
        self.x = x
        self.y = y
        self.dano = 999
        self.tipo_tiro = "high_fire"
        self.velocidade_rotacao = 300  # graus por segundo

    def update(self, dt):
        self.y -= 400 * dt
        self.rotation += self.velocidade_rotacao * dt