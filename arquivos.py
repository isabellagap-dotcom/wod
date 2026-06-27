# info_menu.py
import pygame
from PPlay.window import Window
from PPlay.sprite import Sprite


class InfoMenu:
    """Menu de informações paginado, exibido sobre o jogo quando o ícone de info é clicado."""

    def __init__(self, janela, fundo_path, seta_dir_path, seta_esq_path):
        self.janela = janela
        self.img_files = Sprite(fundo_path)
        self.img_files.x = 0
        self.img_files.y = 0  # ajuste conforme necessário

        self.seta_dir = Sprite(seta_dir_path)
        self.seta_esq = Sprite(seta_esq_path)

        self.pagina_atual = 0
        self.seta_clicado = False

        # Cada página: lista de textos e lista de imagens
        # textos: {texto, dx, dy, size, cor, bold}
        # imagens: {sprite, dx, dy}
        self.paginas = []

    def adicionar_pagina(self, textos=None, imagens=None):
        """Adiciona uma nova página ao menu."""
        self.paginas.append({
            "textos":  textos  or [],
            "imagens": imagens or [],
        })

    def resetar(self):
        """Volta para a primeira página. Chamar ao fechar o menu."""
        self.pagina_atual = 0

    def update_e_draw(self, mx, my):
        """Desenha o menu e processa cliques nas setas. Retorna True se uma seta foi clicada."""
        if not self.paginas:
            return False

        self.img_files.draw()

        pagina = self.paginas[self.pagina_atual]
        ox = self.img_files.x
        oy = self.img_files.y

        # ── Textos ────────────────────────────────────────────────────────
        for t in pagina["textos"]:
            self.janela.draw_text(
                t["texto"],
                ox + t["dx"], oy + t["dy"],
                size=t.get("size", 20),
                color=t.get("cor", (0, 0, 0)),
                font_name="Consolas",
                bold=t.get("bold", False),
            )

        # ── Imagens ───────────────────────────────────────────────────────
        for img_info in pagina["imagens"]:
            spr = img_info["sprite"]
            spr.x = ox + img_info["dx"]
            spr.y = oy + img_info["dy"]
            spr.draw()

        # ── Setas ─────────────────────────────────────────────────────────
        SETA_H       = 50
        ultima       = len(self.paginas) - 1
        mouse_pressionado = pygame.mouse.get_pressed()[0]
        clique_dir   = False
        clique_esq   = False

        if self.pagina_atual < ultima:
            escala      = SETA_H / self.seta_dir.height
            w           = int(self.seta_dir.width * escala)
            sx          = ox + self.img_files.width  - w -20
            sy          = oy + self.img_files.height - SETA_H - 180
            img         = pygame.transform.scale(self.seta_dir.image, (w, SETA_H))
            Window.get_screen().blit(img, (sx, sy))

            if mouse_pressionado and sx <= mx <= sx + w and sy <= my <= sy + SETA_H:
                clique_dir = True

        if self.pagina_atual > 0:
            escala      = SETA_H / self.seta_esq.height
            w           = int(self.seta_esq.width * escala)
            sx          = ox + 20
            sy          = oy + self.img_files.height - SETA_H - 180
            img         = pygame.transform.scale(self.seta_esq.image, (w, SETA_H))
            Window.get_screen().blit(img, (sx, sy))

            if mouse_pressionado and sx <= mx <= sx + w and sy <= my <= sy + SETA_H:
                clique_esq = True

        # Debounce: só muda de página no primeiro frame do clique
        if not self.seta_clicado:
            if clique_dir:
                self.pagina_atual += 1
            elif clique_esq:
                self.pagina_atual -= 1

        self.seta_clicado = clique_dir or clique_esq

        # ── Rodapé ────────────────────────────────────────────────────────
        self.janela.draw_text(
            f"Página {self.pagina_atual + 1}/{len(self.paginas)}  —  ESC para fechar",
            ox + 20, oy + self.img_files.height - 25,
            size=14, color=(80, 80, 80), font_name="Consolas",
        )

        return clique_dir or clique_esq