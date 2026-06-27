# teste.py - versão de teste do jogo com barra de poder, big boss e reinício
# Contém o layout do jogo, interface, barra de power-up e fluxo de fim de jogo.
from PPlay.window import *
from PPlay.sprite import *
from PPlay.mouse import *
from PPlay.keyboard import *
from PPlay.collision import *
from PPlay.sound import *
from PPlay.uikit import ProgressBar, Button
import random
from player import Player
from clouds import CloudManager
from enemies import InimigaNave 
from explosao import EfeitoExplosao


class BarraPoderVertical:
    """Barra de energia que enche verticalmente e mostra o poder do jogador."""
    """Barra de poder que enche verticalmente de baixo para cima"""
    def __init__(self, largura, altura, x, y, cor_barra=(255, 200, 0), cor_fundo=(50, 50, 50)):
        self.width = largura
        self.height = altura
        self.x = x+30
        self.y = y-altura  # A barra cresce de baixo para cima
        self.cor_barra = cor_barra
        self.cor_fundo = cor_fundo
        self.valor_max = 100
        self.valor_atual = 0
    
    def draw(self):
        """Desenha a barra de poder na tela, com preenchimento de baixo para cima."""
        screen = Window.get_screen()
        # Desenha o fundo
        pygame.draw.rect(screen, self.cor_fundo, (self.x, self.y, self.width, self.height))
        
        # Calcula a altura da barra preenchida (de baixo para cima)
        altura_preenchida = (self.valor_atual / self.valor_max) * self.height
        
        # Desenha o preenchimento na parte inferior
        if altura_preenchida > 0:
            y_preenchido = self.y + self.height - altura_preenchida
            pygame.draw.rect(screen, self.cor_barra, (self.x, y_preenchido, self.width, altura_preenchida))
        
        # Borda
        pygame.draw.rect(screen, (200, 200, 200), (self.x, self.y, self.width, self.height), 1)

class BarraVidaHorizontal:
    """Barra de energia que enche horizontalmente e mostra a vida do jogador."""
    """Barra de poder que enche horizontalmente"""
    #pensar que, conforme a vda do jogador for diminuindo, a barra vai mudando de cor, de verde para amarelo e depois vermelho
    def __init__(self, largura, altura, x, y, cor_barra=(0, 255, 0), cor_fundo=(50, 50, 50)):
        self.width = largura
        self.height = altura
        self.x = x        # ← era fixo em 30
        self.y = y        # ← era fixo em 30
        self.cor_barra = cor_barra
        self.cor_fundo = cor_fundo
        self.valor_max = 50
        self.valor_atual = 50
        
    def draw(self):
        screen = Window.get_screen()
        pygame.draw.rect(screen, self.cor_fundo, (self.x, self.y, self.width, self.height))

        largura_preenchida = (self.valor_atual / self.valor_max) * self.width

        # Cor muda conforme a vida: verde → amarelo → vermelho
        proporcao = self.valor_atual / self.valor_max
        if proporcao > 0.5:
            cor = (0, 255, 0)       # verde
        elif proporcao > 0.25:
            cor = (255, 200, 0)     # amarelo
        else:
            cor = (255, 0, 0)       # vermelho

        if largura_preenchida > 0:
            pygame.draw.rect(screen, cor, (self.x, self.y, largura_preenchida, self.height))

        pygame.draw.rect(screen, (200, 200, 200), (self.x, self.y, self.width, self.height), 1)

class BarraVidaBoss:
    """Barra de vida do big boss, exibida na parte inferior central da tela."""
    def __init__(self, largura, altura, janela):
        self.width = largura
        self.height = altura
        self.janela = janela
        self.x = janela.width // 2 - largura // 2
        self.y = janela.height - altura - 20
        self.cor_fundo = (50, 50, 50)
        self.valor_max = 30   # deve bater com o "vidas" do big_boss no dicionário
        self.valor_atual = 30

    def draw(self):
        screen = Window.get_screen()

        # Fundo
        pygame.draw.rect(screen, self.cor_fundo, (self.x, self.y, self.width, self.height))

        # Preenchimento com cor que muda conforme a vida
        proporcao = self.valor_atual / self.valor_max
        if proporcao > 0.5:
            cor = (200, 0, 0)       # vermelho escuro
        elif proporcao > 0.25:
            cor = (255, 100, 0)     # laranja
        else:
            cor = (255, 220, 0)     # amarelo — boss quase morto!

        largura_preenchida = proporcao * self.width
        if largura_preenchida > 0:
            pygame.draw.rect(screen, cor, (self.x, self.y, largura_preenchida, self.height))

        # Borda
        pygame.draw.rect(screen, (200, 200, 200), (self.x, self.y, self.width, self.height), 2)

        # Rótulo acima da barra
        self.janela.draw_text(
            f"BIG BOSS  {int(self.valor_atual)} / {self.valor_max}",
            self.x, self.y - 25,
            size=18, color=(255, 50, 50), font_name='Consolas', bold=True)

class GerenciadorMensagens:
    """Exibe mensagens temporárias empilhadas na tela por um tempo determinado."""
    def __init__(self, janela, duracao=2.0):
        self.janela = janela
        self.duracao = duracao
        self.mensagens = []  # lista de [texto, tempo_restante]

    def adicionar(self, texto):
        self.mensagens.append([texto, self.duracao])

    def update(self, dt):
        for msg in self.mensagens:
            msg[1] -= dt
        self.mensagens = [m for m in self.mensagens if m[1] > 0]

    def draw(self, x, y):
        for i, (texto, tempo) in enumerate(self.mensagens):
            # Fade: fica transparente no último 0.5s
            alpha = min(1.0, tempo / 0.5)
            r = int(255 * alpha)
            g = int(255 * alpha)
            cor = (255, 255, r)  # amarelo que esmaece para branco
            self.janela.draw_text(texto, x, y + i * 30, size=22, color=cor, font_name='Consolas', bold=True)



class Game:
    """Classe principal do jogo: controla a janela, lógica, renderização e estado de fim de jogo."""
    def __init__(self):
        # 1. Inicialização da janela
        self.janela = Window(1500, 1000)
        self.teclado = Window.get_keyboard()
        self.run_game = True
        self.tempo_total = 0
        self.segundos, self.minutos = 0, 0
        self.v = 1
        
        # Botão de pausa
        self.img_pausa = Sprite("images/icones/pausa.png")
        self.img_continue = Sprite("images/icones/continue.png")
        self.btn_pausa = self.img_pausa
        self.btn_pausa.x = 10
        self.btn_pausa.y = 10
        self.pausado = False
        self.pausa_clicado = False

        #file aberto e fechado
        self.ico_info_fechado = Sprite("images/icones/file_close.png")
        self.ico_info_aberto  = Sprite("images/icones/file_open.png")
        self.ico_info         = self.ico_info_fechado  # começa fechado
        
        
        # Controle de fim de jogo
        self.motivo_fim = None  # "vitoria", "derrota" ou "avioes_perdidos"
        self.avioes_perdidos = 0  # Contador de aviões que passaram sem serem abatidos
        self.game_over = False
        
        # Botão de reinicio
        self.btn_reinicio = Button(150, 50, texto="REINICIAR", cor_base="green", cor_hover="lightgreen")
        self.btn_reinicio.x = self.janela.width // 2 - 75
        self.btn_reinicio.y = self.janela.height // 2 + 150

        # 2. barra de poder vertical
        self.barra_poder = BarraPoderVertical(30, 300, self.janela.width - 100, self.janela.height - 350)
        self.barra_poder.valor_max = 100
        self.barra_poder.valor_atual = 0  # Começa vazio
        self.velocidade_enchimento = 15  # velocidade de enchimento em unidades/segundo
        self.velocidade_depleção = 35  # velocidade de esvaziamento quando poder ativo
        self.poder_ativo = False  # flag para saber se o poder está ativado
        
        #barra de vida horizontal
        self.barra_vida = BarraVidaHorizontal(200, 30, 30, 30)
        self.barra_vida.valor_max = 50
        self.barra_vida.valor_atual = 50  # Começa cheia
        self.velocidade_depleção_vida = 5  # velocidade de depleção da vida em unidades/segundo
        #self.velocidade_recuperacao_vida = 2  # velocidade de recuperação da vida em unidades/segundo

        #barra de vida do big boss
        self.barra_vida_boss = BarraVidaBoss(400, 28, self.janela)

        # Controle do big boss
        self.tempo_big_boss = 120  # Big boss aparece após 2 minutos (120 segundos)
        self.spawn_rate_normal = 3  # Spawn rate normal
        self.spawn_rate_boss_ativo = 1  # Spawn rate reduzido quando boss está ativo
        self.big_boss_apareceu = False  # Flag para saber se já foi disparado o spawn

        # trilha sonora interna
        self.soundtrack = Sound("sounds/Trilha.ogg")
        #self.soundtrack.set_repeat(True)
        self.vol = 60
        self.soundtrack.set_volume(self.vol)  # Ajuste o volume conforme necessário
        self.soundtrack.play(-1)
        self.som_gameover = Sound("sounds/gameover.mp3")
        self.som_gameover.set_volume(100)
        self.gameover_tocando = False



        # Cenário estático
        self.barra = Sprite("images/barra_04.png")

        #pygame.draw.rect(screen, self.cor_fundo, (self.x, self.y, self.width, self.height))
        self.posicionar_cenario()

        # Instanciando as entidades do jogo
        self.player = Player(self.janela)
        self.cloud_manager = CloudManager(self.janela)
        
        # instancia o novo gerenciador de inimigos dinâmico
        self.enemies = InimigaNave(self.janela)
        
        self.lista_explosoes = [] # p gerenciar o tanto de explosões

        self.mensagens = GerenciadorMensagens(self.janela, duracao=2.0)

        # Ícones da barra superior
        self.ico_vida     = Sprite("images/icones/lives.png")
        self.ico_escapou  = Sprite("images/icones/down.png")
        self.ico_abatido  = Sprite("images/icones/dead.png")

        # Contador de aviões abatidos (ainda não existia)
        self.avioes_abatidos = 0
        
        self.info_aberta = False
        self.info_clicado = False
        self.img_files = Sprite("images/oldpaper.png")
        self.img_files.x = 0
        self.img_files.y = self.barra.height//2#self.janela.height//2-self.img_files.height//2

        #parte dos arquivos
        from arquivos import InfoMenu
        self.info_menu = InfoMenu(
            self.janela,
            fundo_path    = "images/oldpaper.png",
            seta_dir_path = "images/icones/seta.png",
            seta_esq_path = "images/icones/seta_esq.png",
        )
        self.info_menu.img_files.y = self.barra.height // 2

        # Adicione as páginas — textos e imagens com dx/dy relativos ao fundo
        from arquivos_conteudo import PAGINAS
        # substitui os vários adicionar_pagina() manuais:
        for pagina in PAGINAS:
            self.info_menu.adicionar_pagina(
                textos  = pagina["textos"],
                imagens = pagina["imagens"],
            )
        # para colocar imagens depois exemplo: colocar o ícone de vida na página 1 (índice 0)
        '''self.info_menu.paginas[0]["imagens"].append(
            {"sprite": self.ico_vida, "dx": 350, "dy": 100}
        )'''

            
    def posicionar_cenario(self):
        self.barra.x = 0
        self.barra.y = -self.barra.height//2
                

    def explosao(self, x, y):
        nova_explosao = EfeitoExplosao(x, y)
        self.lista_explosoes.append(nova_explosao)

    def restart(self):
        """Reinicia o estado do jogo para uma nova partida."""
        self.tempo_total = 0
        self.segundos, self.minutos = 0, 0
        self.v = 1
        self.pausado = False
        self.motivo_fim = None
        self.avioes_perdidos = 0
        self.big_boss_apareceu = False
        self.game_over = False
        self.avioes_abatidos = 0
        
        self.barra_poder.valor_atual = 0
        self.poder_ativo = False
        
        self.player = Player(self.janela)
        self.cloud_manager = CloudManager(self.janela)
        self.enemies = InimigaNave(self.janela)
        self.lista_explosoes = []
        self.barra_vida_boss.valor_atual = self.barra_vida_boss.valor_max

        #modificando questoes sonoras
        self.gameover_tocando = False
        self.som_gameover.stop()
        self.soundtrack.set_volume(self.vol)  # volta ao volume original
        self.soundtrack.play(-1)



    def end_game(self, motivo):
        """Define o estado de fim de jogo e guarda o motivo da derrota/ vitória."""
        self.game_over = True
        self.motivo_fim = motivo
        self.soundtrack.stop()
        if motivo != "vitoria":
            self.som_gameover.play()
            self.gameover_tocando = True

    def checar_colisoes(self):
        tiros_player = self.player.get_tiros()
        naves_inimigas = self.enemies.get_naves()
        tiros_inimigos = self.enemies.get_tiros()

        # TIRO PLAYER VS NAVES INIMIGAS

        for tiro in tiros_player[:]: 
            for nave in naves_inimigas[:]:
                if Collision.collided(tiro, nave):
                    # Verificar se é tiro high_fire (poder)
                    dano = getattr(tiro, 'dano', 1)  # 1 de dano padrão, ou o dano especificado->pegue o atributo dano do tiro — se ele não existir, retorne 1". Isso evita um erro caso algum tiro não tenha o atributo dano definido.
                    nave.vida -= dano
                    if tiro in tiros_player:        # ← verifica antes de remover
                        tiros_player.remove(tiro)

                    if nave.vida <= 0:
                        pos_x = nave.x + (nave.width / 2)
                        pos_y = nave.y + (nave.height / 2)
                        naves_inimigas.remove(nave)
                        self.explosao(pos_x, pos_y)
                        
                        # Se foi o big boss que morreu, o jogo termina em VITÓRIA
                        if nave.tipo == "big_boss":
                            print("BIG BOSS DERROTADO! VITÓRIA!")
                            self.end_game("vitoria")
                        else:
                            self.mensagens.adicionar(f"Nave {nave.tipo} abatida!")
                            self.avioes_abatidos += 1  
                    break
                            

        # COLISÃO TIRO INIMIGO VS PLAYER
        for tiro_inimigo in tiros_inimigos[:]:
            if Collision.collided(tiro_inimigo, self.player.player):
                tiros_inimigos.remove(tiro_inimigo)
                # O dano recebido agora varia de acordo com o tipo de tiro da nave
                self.player.vida -= tiro_inimigo.dano
                self.player.player.y+=50
                self.mensagens.adicionar(f"Você foi atingido!")  # ← aqui
                print(f"Jogador leva dano! Vidas restantes: {self.player.vida}")
                
                if self.player.vida <= 0:
                    # Se o big boss estava ativo quando o player morreu, é DERROTA
                    if self.enemies.big_boss_ativo:
                        print("DERROTADO PELO BIG BOSS!")
                        self.end_game("derrota")
                    else:
                        print("GAME OVER")
                        self.end_game("derrota")

        # REGRA: Se o he_111 passar direto pelo mapa, tira vida do jogador
        # O processamento de aviões que passam agora ocorre após a atualização do gerenciador de inimigos
        # (e não aqui, pois a remoção das naves acontece primeiro no gerenciador)
        
    def process_passed_naves(self, naves_passadas):
        for nave in naves_passadas:
            if nave.tipo == "he_111":
                self.player.vida -= 1
            self.mensagens.adicionar(f"He-111 passou! -1 de vida")
            if nave.tipo != "big_boss":
                self.avioes_perdidos += 1
                self.mensagens.adicionar(f"Avião perdido!")
                if self.avioes_perdidos >= 10:
                    print("10 AVIÕES PASSARAM! GAME OVER!")
                    self.end_game("avioes_perdidos")
            if self.player.vida <= 0 and not self.game_over:
                if self.enemies.big_boss_ativo:
                    print("DERROTADO PELO BIG BOSS!")
                    self.end_game("derrota")
                else:
                    print("GAME OVER")
                    self.end_game("derrota")


    def run(self):
        while self.run_game:
            dt = self.janela.delta_time()
            

            mouse = Window.get_mouse()
            mx, my = mouse.get_position()
            
            # Detectar clique na imagem de pausa
            clique_pausa = (mouse.is_button_pressed(1) and
                self.btn_pausa.x <= mx <= self.btn_pausa.x + self.btn_pausa.width and
                self.btn_pausa.y <= my <= self.btn_pausa.y + self.btn_pausa.height)

            if clique_pausa and not self.pausa_clicado:
                self.pausado = not self.pausado
                if self.pausado:
                    self.soundtrack.stop()
                    self.btn_pausa = self.img_continue
                else:
                    self.soundtrack.play(-1)
                    self.btn_pausa = self.img_pausa
                # Manter a posição
                self.btn_pausa.x = 10
                self.btn_pausa.y = 10

            self.pausa_clicado = clique_pausa
                        
            # Atualizar botão de reinicio se o jogo tiver terminado
            if self.game_over:
                #self.btn_reinicio.update()
                if self.btn_reinicio.is_clicked():
                    self.restart()
             
            
            # Se o jogo não está pausado e não acabou, atualizar a lógica
            if not self.pausado and not self.game_over:
                self.tempo_total+= dt
                self.minutos = int(self.tempo_total // 60)
                self.segundos = int(self.tempo_total % 60)
                # Sincronizar barra de vida com a vida real do player
                self.barra_vida.valor_atual = self.player.vida

                self.mensagens.update(dt)
                
                # Atualizar barra de poder e controlar tiros
                self.player.intervalo(dt)
                
                # Verificar se o poder está cheio
                if self.barra_poder.valor_atual >= self.barra_poder.valor_max:
                    self.poder_ativo = True
                
                # Se poder está ativo, disparar high_fire e descarregar barra
                if self.poder_ativo:
                    self.player.shoot_high_fire(self.teclado, dt)
                    self.barra_poder.valor_atual -= self.velocidade_depleção * dt
                    
                    # Se descarregou completamente, desativar poder
                    if self.barra_poder.valor_atual <= 0:
                        self.barra_poder.valor_atual = 0
                        self.poder_ativo = False
                else:
                    # Disparar tiro normal
                    self.player.shoot(self.teclado, dt)
                    
                    # Encher a barra de poder (congelada quando big boss está ativo)
                    if not self.enemies.big_boss_ativo:
                        if self.barra_poder.valor_atual < self.barra_poder.valor_max:
                            self.barra_poder.valor_atual += self.velocidade_enchimento * dt
                            if self.barra_poder.valor_atual > self.barra_poder.valor_max:
                                self.barra_poder.valor_atual = self.barra_poder.valor_max
                
                # Controlar o big boss
                tempo_segundos = int(self.tempo_total)
                
                # Spawnar big boss no tempo determinado
                if tempo_segundos >= self.tempo_big_boss and not self.big_boss_apareceu:
                    self.enemies.spawn_big_boss()
                    self.big_boss_apareceu = True
                    self.soundtrack.set_volume(self.vol+40)
                 
                # Ajustar spawn rate conforme o big boss está ativo
                if self.enemies.big_boss_ativo:
                    self.enemies.spawn_rate = self.spawn_rate_boss_ativo
                else:
                    self.enemies.spawn_rate = self.spawn_rate_normal
                
                #aumentando o surgimento de naves conforme o tempo passa
                if(self.minutos==self.v):
                    self.enemies.spawn_rate-= 0.2
                    self.v+=1

                self.player.move(self.teclado)
                self.cloud_manager.update(dt)
                self.enemies.update(dt)

                self.process_passed_naves(self.enemies.get_naves_passadas_removidas())
                self.checar_colisoes()

                for explosao in self.lista_explosoes:
                    explosao.update(dt)

                self.lista_explosoes = [exp for exp in self.lista_explosoes if exp.ativa]

            # Posição do ícone de info (ajuste x conforme a barra)

            INFO_X, INFO_Y, INFO_W, INFO_H = 70, 20, 60, 60  # adapte ao x real do ícone

            clique_info = (mouse.is_button_pressed(1) and
                INFO_X <= mx <= INFO_X + INFO_W and
                INFO_Y <= my <= INFO_Y + INFO_H)

            if clique_info and not self.info_clicado:
                self.info_menu.resetar()
                self.info_aberta = not self.info_aberta
                self.pausado = self.info_aberta          # pausa junto
                if self.pausado:
                    self.soundtrack.stop()
                    self.ico_info = self.ico_info_aberto
                    self.btn_pausa = self.img_continue
                else:
                    self.soundtrack.play(-1)
                    self.ico_info = self.ico_info_fechado
                    self.btn_pausa = self.img_pausa
                self.btn_pausa.x = 10
                self.btn_pausa.y = 10

            self.info_clicado = clique_info
            if self.teclado.key_pressed("ESC") and self.info_aberta:
                self.info_aberta = False
                self.info_menu.resetar()
                self.pausado = False
                self.ico_info = self.ico_info_fechado
                self.soundtrack.play(-1)
                self.btn_pausa = self.img_pausa
                self.btn_pausa.x = 10
                self.btn_pausa.y = 10
                
                    
            #desenhos
            #1. fundo
            self.janela.set_background_color((128, 128, 130))
            #2. cenario e nuvens
            
            self.cloud_manager.draw()
            #3. entidades do jogo
            self.player.draw()
            self.enemies.draw()
            self.barra.draw()

            # ── BARRA SUPERIOR ──────────────────────────────────────────────
            BAR_Y   = 20    # margem vertical dos ícones
            ICON_H  = 60   # altura padrão para escalar os ícones
            GAP     = 12   # espaço entre elementos
            x = 10         # cursor horizontal
            espacamento_extra = 30
            def draw_icon(sprite, cx, height=ICON_H):
                """Desenha o ícone escalado mantendo proporção."""
                escala = height / sprite.height
                w = int(sprite.width * escala)
                img = pygame.transform.scale(
                    sprite.image, (w, height)          # PPlay expõe .image (Surface)
                )
                Window.get_screen().blit(img, (cx, BAR_Y))
                return w  # retorna a largura usada

            # 1. Botão pausa/continue
            draw_icon(self.btn_pausa, x)
            x += int(self.btn_pausa.width * (ICON_H / self.btn_pausa.height)) + GAP

            # 2. Botão informações
            Window.get_screen().blit(self.ico_info.image, (x, BAR_Y))
            x += self.ico_info.width + GAP * 3
            
            # 3. Ícone de vida + barra
            x += int(self.ico_vida.width * (ICON_H / self.ico_vida.height)) + GAP + espacamento_extra

            self.barra_vida.x = x+5
            self.barra_vida.y = BAR_Y + (ICON_H - self.barra_vida.height) // 2
            self.barra_vida.draw()
            x += self.barra_vida.width + GAP * 3+espacamento_extra
            

            # 4. Ícone de escapados + contagem
            draw_icon(self.ico_escapou, x)
            x += int(self.ico_escapou.width * (ICON_H / self.ico_escapou.height)) + GAP + espacamento_extra - 20

            self.janela.draw_text(
                f"{self.avioes_perdidos}/10",
                x-15, BAR_Y + 12, size=40, color=(255,255,255), font_name='Consolas', bold=True
            )
            x += 80 + GAP * 3

            # 5. Ícone de abatidos + contagem
            draw_icon(self.ico_abatido, x)
            x += int(self.ico_abatido.width * (ICON_H / self.ico_abatido.height)) + GAP + espacamento_extra

            self.janela.draw_text(
                f"{self.avioes_abatidos}",
                x-30, BAR_Y + 12, size=40, color=(255,255,255), font_name='Consolas', bold=True
            )
            x += 70 + GAP * 3

            # 6. Relógio
            self.janela.draw_text(
                f"{self.minutos:02d}:{self.segundos:02d}",
                x+espacamento_extra+100, BAR_Y + 8, size=50, color=(255,255,255), font_name='Consolas', bold=True
            )
             


            #4. explosoes
            for explosao in self.lista_explosoes:
                explosao.draw()
            #5.barras e mensagens
            self.barra_poder.draw()
            self.mensagens.draw(20, 130)
            #6.
            #self.barra.draw()

            if self.info_aberta:
                self.info_menu.update_e_draw(mx, my)
    
            

            percentual = int((self.barra_poder.valor_atual / self.barra_poder.valor_max) * 100)
            cor_texto = (255, 100, 0) if self.poder_ativo else (0, 0, 0)
            self.barra_vida.draw()
            draw_icon(self.ico_vida, 250)
            # Barra do boss: sincroniza e desenha apenas enquanto ele estiver ativo
            if self.enemies.big_boss_ativo:
                boss = next((n for n in self.enemies.get_naves() if n.tipo == "big_boss"), None)
                if boss:
                    self.barra_vida_boss.valor_atual = boss.vida
                self.barra_vida_boss.draw()
            
            # botões especiais após game over
            if self.game_over:
                self.btn_reinicio.draw()

            # Mostrar aviso quando big boss aparecer
            if self.enemies.big_boss_ativo and not self.game_over:
                self.janela.draw_text("BIG BOSS APARECEU!", self.janela.width // 2 - 150, 100, size=32, color=(255, 0, 0), font_name='Consolas', bold=True)
            
            # Se pausado, mostrar overlay com texto
            if self.pausado and not self.info_aberta:
                # Desenhar um overlay semi-transparente
                overlay = pygame.Surface((self.janela.width, self.janela.height))
                overlay.set_alpha(100)
                overlay.fill((0, 0, 0))
                self.janela.get_screen().blit(overlay, (0, 0))
                
                # Texto "PAUSADO"
                self.janela.draw_text("PAUSADO", self.janela.width // 2 - 80, self.janela.height // 2 - 50, size=60, color=(255, 255, 255), font_name='Consolas', bold=True)
                self.janela.draw_text("Clique em PAUSA para continuar", self.janela.width // 2 - 150, self.janela.height // 2 + 50, size=20, color=(255, 255, 255), font_name='Consolas', bold=True)


            # Se o jogo terminou, mostrar mensagem de vitória ou derrota
            elif self.game_over:
                overlay = pygame.Surface((self.janela.width, self.janela.height))
                overlay.set_alpha(150)
                overlay.fill((0, 0, 0))
                self.janela.get_screen().blit(overlay, (0, 0))
                
                if self.motivo_fim == "vitoria":
                    self.janela.draw_text("VITÓRIA!", self.janela.width // 2 - 150, self.janela.height // 2 - 100, size=80, color=(0, 255, 0), font_name='Consolas', bold=True)
                    self.janela.draw_text("Você derrotou o BIG BOSS!", self.janela.width // 2 - 200, self.janela.height // 2 + 50, size=40, color=(0, 255, 0), font_name='Consolas', bold=True)
                elif self.motivo_fim == "avioes_perdidos":
                    self.janela.draw_text("GAME OVER!", self.janela.width // 2 - 200, self.janela.height // 2 - 100, size=80, color=(255, 0, 0), font_name='Consolas', bold=True)
                    self.janela.draw_text("10 aviões passaram sem serem abatidos!", self.janela.width // 2 - 300, self.janela.height // 2 + 50, size=40, color=(255, 0, 0), font_name='Consolas', bold=True)
                else:  # derrota
                    self.janela.draw_text("DERROTA!", self.janela.width // 2 - 150, self.janela.height // 2 - 100, size=80, color=(255, 0, 0), font_name='Consolas', bold=True)
                    self.janela.draw_text("O BIG BOSS venceu...", self.janela.width // 2 - 200, self.janela.height // 2 + 50, size=40, color=(255, 0, 0), font_name='Consolas', bold=True)
                # Desenhar botão de reinicio
                self.btn_reinicio.draw()
            
            self.janela.update()

if __name__ == "__main__":
    jogo = Game()
    jogo.run()