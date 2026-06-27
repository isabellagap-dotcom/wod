# vai/main.py - menu inicial e cena de jogo usando o sistema de cenas do PPlay
from PPlay.window import *
from PPlay.sprite import *
from PPlay.mouse import *
from PPlay.keyboard import *
from PPlay.collision import *
from PPlay.scenemanager import Scene, SceneManager
from PPlay.parallax import ParallaxSystem

janela = Window(400, 700)

teclado = Window.get_keyboard()

player = Sprite("images/Player.png")
capa = Sprite("images/oldpaper.png")

player.x = janela.width//2 - player.width//2
player.y = janela .height - player.height - 10

fundo = ParallaxSystem()
fundo.add_layer("images/oldpaper.png", 0.0)
fundo.add_layer("images/Clouds/cloud1.png", 0.4)

player.set_position((janela.width//2 - player.width//2), (janela.height - player.height - 10))

class Menu(Scene):
    """Cena de menu principal onde o jogador pode iniciar o jogo."""
    def __init__(self):
        super().__init__()
        self.fundo = (0, 0, 0)

    def loop(self):
        # Aguarda ENTER para mudar para a cena de jogo
        if self.teclado.key_down("ENTER"):
            # SceneManager.change_scene(MenuJog())
            pass

    def draw(self):
        self.janela.set_background_color(self.fundo)
        capa.draw()

class MenuJog(Scene):
    """Cena de jogo em que o jogador e o fundo parallax são desenhados."""
    def __init__(self):
        super().__init__()

    def loop(self):
        # Retorna ao menu principal quando ESC é pressionado
        if self.teclado.key_down("ESC"):
            SceneManager.change_scene(Menu())

    def draw(self):
        self.janela.set_background_color(0)
        fundo.draw()
        player.draw()

SceneManager.change_scene(Menu())

while True:
    SceneManager.run()
    janela.update()