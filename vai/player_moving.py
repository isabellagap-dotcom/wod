# vai/player_moving.py - pequena demo de movimentação do jogador e nuvens de fundo
from PPlay.window import *
from PPlay.sprite import *
from PPlay.mouse import *
from PPlay.keyboard import *
from PPlay.collision import *
import random

janela = Window(1500, 1000)
teclado = Window.get_keyboard()


jx = janela.width
jy = janela.height

player = Sprite("images/Player.png")
fundo = Sprite("images/oldpaper.png")
retangulo = Sprite("images/oldpaper.png")
ret_menor = Sprite("images/oldpaper.png")

nuvens_passadas = []
# Lista com os caminhos das imagens
    nuvens_arquivos = [
        "images/Clouds/cloud1.png",
        "images/Clouds/cloud2.png",
        "images/Clouds/cloud3.png",
        "images/Clouds/cloud4.png",
        "images/Clouds/cloud5.png",
    ]

player.x = janela.width//2 - player.width//2
player.y = janela.height - player.height - 10
time_fundo = 0

retangulo.x = jx/2 - retangulo.width/2
retangulo.y = janela.height-retangulo.height - 10

ret_menor.x = retangulo.width + retangulo.x + 70
ret_menor.y = retangulo.y

while True:
    dt = janela.delta_time()
    time_fundo += dt
    
    # Controles do jogador
    if teclado.key_pressed("UP") and player.y > 0:
        player.y -= 5
    if teclado.key_pressed("DOWN") and player.y < janela.height - player.height:
        player.y += 5
    if teclado.key_pressed("LEFT") and player.x > 0:
        player.x -= 2
    if teclado.key_pressed("RIGHT") and player.x < janela.width - player.width:
        player.x += 2

    # Criando nuvens periodicamente
    if time_fundo >= 1:
        nuvem = Sprite(random.choice(nuvens_arquivos))
        # Ajuste na lógica do random para evitar erros de limites matemáticos
        nuvem.x = random.randint(0, int(janela.width - nuvem.width))
        nuvem.y = -nuvem.height
        nuvens_passadas.append(nuvem)
        time_fundo = 0

    # Atualizando a posição das nuvens
    for nuvem in nuvens_passadas:
        nuvem.y += 150 * dt

    # Removendo nuvens que saíram da tela
    nuvens_passadas = [nuvem for nuvem in nuvens_passadas if nuvem.y <= janela.height]

    # --- PARTE CORRIGIDA: ORDEM DO DESENHO (Z-INDEX) ---
    # 1. Limpa a janela
    janela.set_background_color((100, 230, 255)) # PPlay costuma pedir uma tupla RGB, ex: (0,0,0) para preto
    
    # 2. Desenha o fundo primeiro
    fundo.draw()
    
    # 3. Desenha as nuvens por cima do fundo
    for nuvem in nuvens_passadas:
        nuvem.draw()
        
    # 4. Desenha o jogador por cima das nuvens e do fundo
    player.draw()

    
    retangulo.draw()
    ret_menor.draw()

    # 5. Atualiza a tela de uma vez só
    janela.update()