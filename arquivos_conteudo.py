
# info_conteudo.py
# Cada página é um dicionário com "textos" e "imagens".
# dx e dy são relativos ao canto superior esquerdo do retângulo files.png.
# Para imagens, o sprite será carregado no __init__ do Game e passado aqui depois.

PAGINAS = [
    {   # ── Página 1: Focke-Wulf (O Veloz) ─────────────────────────────────────────
        "textos": [
            {"texto": "Focke-Wulf", "dx": 40, "dy": 40, "size": 30, "cor": (0, 0, 0), "bold": True},
            {"texto": "STATUS: INTERCEPTADO | NÍVEL DE AMEAÇA: MÉDIO", "dx": 40, "dy": 90, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "CÓDIGO DE IDENTIFICAÇÃO: FW-190", "dx": 40, "dy": 125, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "VELOCIDADE ESTIMADA: 270 nós (Extremamente Rápido)", "dx": 40, "dy": 160, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "BLINDAGEM: Leve (1 impacto é suficiente)", "dx": 40, "dy": 195, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "PROBABILIDADE DE ATAQUE: Alta (Dano: 1)", "dx": 40, "dy": 230, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "NOTAS DE CAMPO:", "dx": 40, "dy": 265, "size": 20, "cor": (30, 30, 30), "bold": True},
            {"texto": " . Aeronave de interceptação rápida.", "dx": 40, "dy": 300, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": " . Não tente persegui-lo in linha reta.", "dx": 40, "dy": 335, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": " . Derrube-o antes que ele mude de vetor.", "dx": 40, "dy": 370, "size": 20, "cor": (30, 30, 30), "bold": False},
        ],
        "imagens": []  # Preenchido dinamicamente no Game
    },
    {   # ── Página 2: Messerschmitt Bf 109 F (O Equilibrado) ───────────────────────
        "textos": [
            {"texto": "Messerschmitt Bf 109 F", "dx": 40, "dy": 40, "size": 30, "cor": (0, 0, 0), "bold": True},
            {"texto": "STATUS: EM ATIVIDADE | NÍVEL DE AMEAÇA: PADRÃO", "dx": 40, "dy": 90, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "CÓDIGO DE IDENTIFICAÇÃO: MS-109F", "dx": 40, "dy": 125, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "VELOCIDADE ESTIMADA: 200 nós (Moderada)", "dx": 40, "dy": 160, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "BLINDAGEM: Leve (1 impacto é suficiente)", "dx": 40, "dy": 195, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "PROBABILIDADE DE ATAQUE: Padrão (Dano: 1)", "dx": 40, "dy": 230, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "NOTAS DE CAMPO:", "dx": 40, "dy": 265, "size": 20, "cor": (30, 30, 30), "bold": True},
            {"texto": " . O caça mais comum das forças inimigas.", "dx": 40, "dy": 300, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": " . Mantém velocidade constante.", "dx": 40, "dy": 335, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": " . Alvo prioritário padrão para controle de espaço aéreo.", "dx": 40, "dy": 370, "size": 20, "cor": (30, 30, 30), "bold": False},
        ],
        "imagens": []
    },
    {   # ── Página 3: Heinkel He 111 (O Bombardeiro Pesado) ────────────────────────
        "textos": [
            {"texto": "Heinkel He 111", "dx": 40, "dy": 40, "size": 30, "cor": (0, 0, 0), "bold": True},
            {"texto": "STATUS: ALVO CRÍTICO | NÍVEL DE AMEAÇA: LOGÍSTICO", "dx": 40, "dy": 90, "size": 20, "cor": (180, 0, 0), "bold": True},
            {"texto": "CÓDIGO DE IDENTIFICAÇÃO: HE-111", "dx": 40, "dy": 125, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "VELOCIDADE ESTIMADA: 100 nós (Lento)", "dx": 40, "dy": 160, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "BLINDAGEM: Pesada (Requer 3 impactos)", "dx": 40, "dy": 195, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "FUGA META: Crítica (Causa dano direto ao jogador se passar)", "dx": 40, "dy": 230, "size": 20, "cor": (180, 0, 0), "bold": False},
            {"texto": "NOTAS DE CAMPO:", "dx": 40, "dy": 265, "size": 20, "cor": (30, 30, 30), "bold": True},
            {"texto": " . Esta unidade não possui armamento frontal direto.", "dx": 40, "dy": 300, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "  (Dano: 0)", "dx": 40, "dy": 335, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": " . Carregado de explosivos pesados com destino à nossa base.", "dx": 40, "dy": 370, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": " . Bloqueie sua trajetória. NÃO DEIXE ESTE ALVO PASSAR.", "dx": 40, "dy": 405, "size": 20, "cor": (180, 0, 0), "bold": True},
        ],
        "imagens": [] 
    },
    {   # ── Página 4: Big Boss (O Dragão) ──────────────────────────────────────────
        "textos": [
            {"texto": "OBJETO NÃO IDENTIFICADO", "dx": 40, "dy": 40, "size": 30, "cor": (180, 0, 0), "bold": True},
            {"texto": "STATUS: [CENSURADO] | NÍVEL DE AMEAÇA: APOCALÍPTICO", "dx": 40, "dy": 90, "size": 20, "cor": (180, 0, 0), "bold": True},
            {"texto": "CODINOME DE DEFESA: 'A BESTA'", "dx": 40, "dy": 125, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "VELOCIDADE ESTIMADA: 200 nós (Anômala para o tamanho)", "dx": 40, "dy": 160, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "BLINDAGEM: Sobrenatural (Suporta até 5 impactos diretos)", "dx": 40, "dy": 195, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": "POTÊNCIA DE FOGO: Devastadora (Dano: 3)", "dx": 40, "dy": 230, "size": 20, "cor": (180, 0, 0), "bold": True},
            {"texto": "NOTAS DE CAMPO:", "dx": 40, "dy": 265, "size": 20, "cor": (30, 30, 30), "bold": True},
            {"texto": " . Relatórios de pilotos indicam uma criatura alada colossal", "dx": 40, "dy": 300, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": " . Não se trata de engenharia mecânica convencional.", "dx": 40, "dy": 335, "size": 20, "cor": (30, 30, 30), "bold": False},
            {"texto": " . Seus ataques rasgam fuselagens ao meio.", "dx": 40, "dy": 370, "size": 20, "cor": (180, 0, 0), "bold": True},
            {"texto": "   Que Deus nos ajude.", "dx": 40, "dy": 405, "size": 20, "cor": (180, 0, 0), "bold": True},
        ],
        "imagens": []
    }
]
