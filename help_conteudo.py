# info_conteudo.py
# Cada página é um dicionário com "textos" e "imagens".
# dx e dy são relativos ao canto superior esquerdo do retângulo files.png.
# Para imagens, o sprite será carregado no __init__ do Game e passado aqui depois.

PAGINAS = [
    {   # ── Página 1: Início do arquivo ─────────────────────────────────────────
        "textos": [
            {"texto": "CONTROLES",               "dx": 50, "dy": 40,  "size": 30, "cor": (0, 0, 0),    "bold": True},
            {"texto": "← → : mover para os lados","dx": 50, "dy": 90,  "size": 20, "cor": (30,30,30),  "bold": False},
            {"texto": "↑ ↓  : mover para cima/baixo","dx": 50, "dy": 125,"size": 20,"cor": (30,30,30), "bold": False},
            {"texto": "ESPAÇO : atirar",          "dx": 50, "dy": 160, "size": 20, "cor": (30,30,30),   "bold": False},
        ],
        "imagens": [],
    },
    {   # ── Página 2: Barra de poder ─────────────────────────────────────
        "textos": [
            {"texto": "BARRA DE PODER",           "dx": 50, "dy": 40,  "size": 30, "cor": (180,120,0),  "bold": True},
            {"texto": "Enche automaticamente.",   "dx": 50, "dy": 90,  "size": 20, "cor": (30,30,30),   "bold": False},
            {"texto": "Quando cheia, disparo especial", "dx": 50, "dy": 125,"size": 20,"cor":(30,30,30),"bold": False},
            {"texto": "é ativado automaticamente.","dx": 50, "dy": 160, "size": 20, "cor": (30,30,30),   "bold": False},
            {"texto": "Congela quando o Boss aparece.","dx":50,"dy":195,"size": 20, "cor": (180,0,0),    "bold": False},
        ],
        "imagens": [],
    },
    {   # ── Página 3: Inimigos ───────────────────────────────────────────
        "textos": [
            {"texto": "INIMIGOS",                 "dx": 50, "dy": 40,  "size": 30, "cor": (160,0,0),    "bold": True},
            {"texto": "He-111: passa pelo mapa,", "dx": 50, "dy": 90,  "size": 20, "cor": (30,30,30),   "bold": False},
            {"texto": "  tira 1 de vida se não abatido.","dx":50,"dy":125,"size":20,"cor":(30,30,30),    "bold": False},
            {"texto": "Outros: atiram no jogador.","dx": 50, "dy": 160, "size": 20, "cor": (30,30,30),   "bold": False},
            {"texto": "10 aviões perdidos = derrota.","dx":50,"dy":195, "size": 20, "cor": (180,0,0),    "bold": True},
        ],
        "imagens": [],
    },
    {   # ── Página 4: Big Boss ───────────────────────────────────────────
        "textos": [
            {"texto": "BIG BOSS",                 "dx": 50, "dy": 40,  "size": 30, "cor": (200,0,0),    "bold": True},
            {"texto": "Aparece aos 2 minutos.",   "dx": 50, "dy": 90,  "size": 20, "cor": (30,30,30),   "bold": False},
            {"texto": "Possui 30 pontos de vida.","dx": 50, "dy": 125, "size": 20, "cor": (30,30,30),   "bold": False},
            {"texto": "Derrote-o para VENCER.",   "dx": 50, "dy": 160, "size": 20, "cor": (200,0,0),    "bold": True},
            {"texto": "Se ele te derrotar: DERROTA.","dx":50,"dy":195, "size": 20, "cor": (200,0,0),    "bold": False},
        ],
        "imagens": [],
    },
    {   # ── Página 5: Dicas ──────────────────────────────────────────────
        "textos": [
            {"texto": "DICAS",                    "dx": 50, "dy": 40,  "size": 30, "cor": (0,100,0),    "bold": True},
            {"texto": "Guarde o poder para o Boss.","dx":50, "dy": 90,  "size": 20, "cor": (30,30,30),  "bold": False},
            {"texto": "Priorize os He-111.",       "dx": 50, "dy": 125, "size": 20, "cor": (30,30,30),  "bold": False},
            {"texto": "A música avisa quando o",  "dx": 50, "dy": 160, "size": 20, "cor": (30,30,30),   "bold": False},
            {"texto": "Boss está chegando!",       "dx": 50, "dy": 195, "size": 20, "cor": (30,30,30),  "bold": False},
        ],
        "imagens": [],
    },
]