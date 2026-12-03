"""
FORCA - Projeto prático de Programação em Python
================================================

Jogo da forca com interface gráfica em Pygame, tema noir, animações
leves e três níveis de dificuldade.

Conteúdos obrigatórios: if/elif/else, while, for, listas, tuplas,
dicionários, funções e arquivos (leitura e escrita).
"""

import math
import os
import random
import string
from datetime import datetime

try:
    import pygame
except ImportError:
    raise SystemExit("Pygame não encontrado. Instale com: python -m pip install pygame")

# ---------------------------------------------------------------------------
# CONFIGURAÇÕES (altere aqui para testar mudanças ao vivo)
# ---------------------------------------------------------------------------
LARGURA, ALTURA = 900, 650
FPS = 60
MAX_ERROS = 6                    # limite padrão quando não há nível
PONTOS_POR_ACERTO = 10           # pontos por letra correta
BONUS_POR_ERRO_RESTANTE = 5      # bônus ao vencer
LIMITE_HISTORICO = 8             # partidas mostradas na tela
ERROS_PARA_REVELAR = 3           # erros necessários para liberar a dica
ARQUIVO_HISTORICO = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "historico.txt"
)

# Cores do jogo (tuplas RGB) - tema noir/mistério
COR_FUNDO = (10, 12, 20)
COR_PAINEL = (30, 28, 36)
COR_BOTAO = (48, 44, 58)
COR_BORDA = (128, 104, 72)
COR_TEXTO = (240, 232, 214)
COR_SUAVE = (154, 146, 132)
COR_DESTAQUE = (236, 186, 92)
COR_ACERTO = (110, 200, 140)
COR_ERRO = (224, 88, 88)
COR_AVISO = (244, 196, 104)
COR_BALAO = (244, 236, 214)
COR_BALAO_TEXTO = (32, 28, 24)
COR_MADEIRA = (152, 110, 68)
COR_HOLOFOTE = (54, 48, 42)

# Níveis de dificuldade: limite de erros e tamanho das palavras.
DIFICULDADES = {
    "FACIL": {
        "rotulo": "FÁCIL",
        "max_erros": 6,
        "min_letras": 0,
        "max_letras": 6,
        "descricao": "até 6 letras",
    },
    "MEDIO": {
        "rotulo": "MÉDIO",
        "max_erros": 5,
        "min_letras": 7,
        "max_letras": 8,
        "descricao": "de 7 a 8 letras",
    },
    "DIFICIL": {
        "rotulo": "DIFÍCIL",
        "max_erros": 4,
        "min_letras": 9,
        "max_letras": 99,
        "descricao": "9 letras ou mais",
    },
}
ORDEM_DIFICULDADES = ("FACIL", "MEDIO", "DIFICIL")
DIFICULDADE_ATUAL = "MEDIO"
ESTRELAS = []   # preenchida uma vez por preparar_estrelas()

# Banco de palavras: lista de dicionários (sem acentos).
# A dica exibida no jogo vem da categoria, não da palavra.
PALAVRAS = [
    {"palavra": "PYTHON", "categoria": "Tecnologia"},
    {"palavra": "COMPUTADOR", "categoria": "Tecnologia"},
    {"palavra": "TECLADO", "categoria": "Tecnologia"},
    {"palavra": "ELEFANTE", "categoria": "Animais"},
    {"palavra": "GIRAFA", "categoria": "Animais"},
    {"palavra": "TARTARUGA", "categoria": "Animais"},
    {"palavra": "BANANA", "categoria": "Frutas"},
    {"palavra": "MORANGO", "categoria": "Frutas"},
    {"palavra": "ABACAXI", "categoria": "Frutas"},
    {"palavra": "BRASIL", "categoria": "Países"},
    {"palavra": "JAPAO", "categoria": "Países"},
    {"palavra": "CANADA", "categoria": "Países"},
    {"palavra": "FUTEBOL", "categoria": "Esportes"},
    {"palavra": "NATACAO", "categoria": "Esportes"},
    {"palavra": "XADREZ", "categoria": "Jogos"},
    {"palavra": "VIOLAO", "categoria": "Música"},
    {"palavra": "GUITARRA", "categoria": "Música"},
    {"palavra": "MONTANHA", "categoria": "Natureza"},
    {"palavra": "OCEANO", "categoria": "Natureza"},
    {"palavra": "BIBLIOTECA", "categoria": "Lugares"},
    {"palavra": "ALGORITMO", "categoria": "Tecnologia"},
    {"palavra": "BORBOLETA", "categoria": "Animais"},
    {"palavra": "DINOSSAURO", "categoria": "Animais"},
    {"palavra": "ESQUELETO", "categoria": "Corpo"},
    {"palavra": "GIRASSOL", "categoria": "Natureza"},
    {"palavra": "LABIRINTO", "categoria": "Lugares"},
    {"palavra": "RELOGIO", "categoria": "Objetos"},
    {"palavra": "TEMPESTADE", "categoria": "Natureza"},
    {"palavra": "CHOCOLATE", "categoria": "Comidas"},
    {"palavra": "PIPOCA", "categoria": "Comidas"},
]

# Dicas simples: apenas o tema, sem entregar a palavra.
DICAS_CATEGORIA = {
    "Tecnologia": "Pense em algo do mundo da tecnologia.",
    "Animais": "Pense em um animal.",
    "Frutas": "Pense em uma fruta.",
    "Países": "Pense em um país.",
    "Esportes": "Pense em um esporte.",
    "Jogos": "Pense em um jogo.",
    "Música": "Pense em algo da música.",
    "Natureza": "Pense em algo da natureza.",
    "Lugares": "Pense em um lugar.",
    "Corpo": "Pense em uma parte do corpo.",
    "Objetos": "Pense em um objeto do dia a dia.",
    "Comidas": "Pense em uma comida.",
}

# Cada parte do boneco é uma tupla: ("circulo", centro, raio)
# ou ("linha", inicio, fim).
PARTES_CORPO = [
    ("circulo", (330, 230), 30),
    ("linha", (330, 260), (330, 360)),
    ("linha", (330, 290), (290, 330)),
    ("linha", (330, 290), (370, 330)),
    ("linha", (330, 360), (295, 410)),
    ("linha", (330, 360), (365, 410)),
]

# Frases dos balões de fala (tuplas).
# Mantenha as frases curtas: o balão simples não quebra linha.
FRASES_ERRO = (
    "Quer me matar, é amigo?",
    "Ai! Essa doeu.",
    "Calma, carrasco!",
    "Errou de novo?",
    "Isso foi golpe baixo!",
)
FRASES_ACERTO = ("Boa!", "Isso!", "Letra certeira!", "Aí sim!")
FRASES_REPETIDA = ("Essa letra já foi.", "Já tentou essa.")
FRASE_VITORIA = "Obrigado! Você me salvou."
FRASE_DERROTA = "Esperava mais de você... Adeus."

LETRAS = list(string.ascii_uppercase)   # lista com A-Z
BOTOES_LETRAS = {}                      # dicionário letra -> retângulo


# ---------------------------------------------------------------------------
# Funções de desenho
# ---------------------------------------------------------------------------
def criar_fontes():
    """Dicionário com as fontes usadas no jogo."""
    return {
        "titulo": pygame.font.SysFont("arial", 70, bold=True),
        "subtitulo": pygame.font.SysFont("arial", 26),
        "texto": pygame.font.SysFont("arial", 20),
        "pequena": pygame.font.SysFont("arial", 16),
        "palavra": pygame.font.SysFont("arial", 46, bold=True),
        "mono": pygame.font.SysFont("consolas", 19),
    }


def desenhar_texto(tela, texto, fonte, cor, centro=None, topleft=None):
    """Renderiza um texto e devolve o retângulo ocupado."""
    imagem = fonte.render(texto, True, cor)
    retangulo = imagem.get_rect()
    if centro is not None:
        retangulo.center = centro
    elif topleft is not None:
        retangulo.topleft = topleft
    tela.blit(imagem, retangulo)
    return retangulo


def preparar_estrelas():
    """Cria as estrelas do fundo uma única vez (lista de tuplas)."""
    global ESTRELAS
    if ESTRELAS:
        return
    for _ in range(60):
        ESTRELAS.append((
            random.randint(0, LARGURA),
            random.randint(0, ALTURA),
            random.random() * math.tau,
            random.choice((1, 1, 2)),
        ))


def desenhar_fundo(tela, ticks):
    """Desenha o fundo noir: holofote, estrelas piscando e vinheta."""
    preparar_estrelas()
    tela.fill(COR_FUNDO)

    # Holofote: círculos do maior para o menor, ficando mais claro no centro.
    for passo in range(28, 0, -1):
        raio = passo * 21
        fator = (28 - passo) / 28
        cor = (
            int(COR_FUNDO[0] + (COR_HOLOFOTE[0] - COR_FUNDO[0]) * fator),
            int(COR_FUNDO[1] + (COR_HOLOFOTE[1] - COR_FUNDO[1]) * fator),
            int(COR_FUNDO[2] + (COR_HOLOFOTE[2] - COR_FUNDO[2]) * fator),
        )
        pygame.draw.circle(tela, cor, (320, 300), raio)

    # Estrelas: o brilho muda devagar com o tempo.
    for x, y, fase, tamanho in ESTRELAS:
        brilho = 0.35 + 0.65 * (0.5 + 0.5 * math.sin(ticks / 600 + fase))
        cor = (
            int(COR_SUAVE[0] * brilho),
            int(COR_SUAVE[1] * brilho),
            int(COR_SUAVE[2] * brilho),
        )
        pygame.draw.circle(tela, cor, (x, y), tamanho)


def desenhar_botao(tela, retangulo, rotulo, fonte, mouse_pos=None):
    """Desenha um botão e destaca quando o mouse está em cima."""
    sobre = mouse_pos is not None and retangulo.collidepoint(mouse_pos)
    fundo = COR_DESTAQUE if sobre else COR_BOTAO
    borda = COR_TEXTO if sobre else COR_BORDA
    cor_texto = COR_FUNDO if sobre else COR_TEXTO

    pygame.draw.rect(tela, fundo, retangulo, border_radius=10)
    pygame.draw.rect(tela, borda, retangulo, width=3 if sobre else 2,
                     border_radius=10)
    desenhar_texto(tela, rotulo, fonte, cor_texto, centro=retangulo.center)


def desenhar_balao(tela, texto, fonte, x, y, largura, ancora, lado, cor,
                   inicio=None):
    """Desenha um balão de fala; se `inicio` for informado, faz um pop."""
    altura = 52
    escala = 1.0
    if inicio is not None:
        decorrido = pygame.time.get_ticks() - inicio
        escala = 0.88 + 0.12 * min(1.0, max(0.0, decorrido / 180))

    largura_anim = int(largura * escala)
    altura_anim = int(altura * escala)
    retangulo = pygame.Rect(x, y, largura_anim, altura_anim)

    if lado == "esquerda":
        base1 = (x, y + 18)
        base2 = (x, y + 36)
    else:  # lado == "baixo"
        base1 = (x + 30, y + altura_anim)
        base2 = (x + 60, y + altura_anim)

    pygame.draw.polygon(tela, COR_BALAO, (base1, base2, ancora))
    pygame.draw.line(tela, cor, base1, ancora, 2)
    pygame.draw.line(tela, cor, base2, ancora, 2)
    pygame.draw.rect(tela, COR_BALAO, retangulo, border_radius=12)
    pygame.draw.rect(tela, cor, retangulo, width=2, border_radius=12)
    desenhar_texto(tela, texto, fonte, COR_BALAO_TEXTO,
                   centro=retangulo.center)


# ---------------------------------------------------------------------------
# Posição dos botões
# ---------------------------------------------------------------------------
def obter_botoes_menu():
    """Dicionário com os cinco botões do menu inicial."""
    x = LARGURA // 2 - 130
    return {
        "jogar": pygame.Rect(x, 275, 260, 52),
        "instrucoes": pygame.Rect(x, 339, 260, 52),
        "historico": pygame.Rect(x, 403, 260, 52),
        "dificuldade": pygame.Rect(x, 467, 260, 52),
        "sair": pygame.Rect(x, 531, 260, 52),
    }


def alternar_dificuldade():
    """Passa para o próximo nível: FÁCIL -> MÉDIO -> DIFÍCIL."""
    global DIFICULDADE_ATUAL
    posicao = ORDEM_DIFICULDADES.index(DIFICULDADE_ATUAL)
    DIFICULDADE_ATUAL = ORDEM_DIFICULDADES[
        (posicao + 1) % len(ORDEM_DIFICULDADES)
    ]


def obter_botao_voltar():
    """Retângulo do botão 'Voltar ao menu', usado nas telas de instruções e histórico."""
    return pygame.Rect(LARGURA // 2 - 140, 588, 280, 48)


def obter_botoes_fim():
    """Retângulos dos botões 'Jogar novamente' e 'Menu' da tela de resultado."""
    return {
        "novamente": pygame.Rect(480, 480, 300, 50),
        "menu": pygame.Rect(480, 540, 300, 50),
    }


def criar_botoes_letras():
    """Monta o dicionário letra -> retângulo do teclado na tela."""
    global BOTOES_LETRAS
    BOTOES_LETRAS = {}
    for indice, letra in enumerate(LETRAS):
        linha = indice // 7
        coluna = indice % 7
        x = 430 + coluna * 60
        y = 365 + linha * 60
        BOTOES_LETRAS[letra] = pygame.Rect(x, y, 52, 52)


# ---------------------------------------------------------------------------
# Lógica da partida
# ---------------------------------------------------------------------------
def iniciar_partida(dificuldade=None):
    """Cria o dicionário que guarda o estado de uma partida.

    Sem argumento, usa MAX_ERROS e todas as palavras (modo compatível
    com os testes). Com um nível, filtra as palavras pelo tamanho e
    define o limite de erros daquele nível.
    """
    if dificuldade is None:
        max_erros = MAX_ERROS
        candidatas = PALAVRAS
        nivel = "PERSONALIZADO"
    else:
        config = DIFICULDADES[dificuldade]
        max_erros = config["max_erros"]
        candidatas = [
            palavra for palavra in PALAVRAS
            if config["min_letras"] <= len(palavra["palavra"])
            <= config["max_letras"]
        ]
        if not candidatas:
            candidatas = PALAVRAS
        nivel = dificuldade

    return {
        "palavra": random.choice(candidatas),
        "letras": [],
        "erros": 0,
        "max_erros": max_erros,
        "dificuldade": nivel,
        "pontos": 0,
        "mensagem": "Escolha uma letra para começar.",
        "mensagem_cor": COR_SUAVE,
        "balao_inicio": pygame.time.get_ticks(),
        "anim_erro": -1,
        "anim_inicio": 0,
        "fim_inicio": 0,     # marca o começo da animação final
        "resultado": None,   # None, "VITORIA" ou "DERROTA"
        "salvo": True,
    }


def salvar_resultado(partida):
    """Grava o resultado da partida no historico.txt.

    Devolve True se deu certo e False em caso de erro de arquivo.
    """
    linha = ";".join((
        datetime.now().strftime("%d/%m/%Y %H:%M"),
        partida["palavra"]["palavra"],
        partida["resultado"],
        str(partida["erros"]),
        str(partida["pontos"]),
    ))
    try:
        with open(ARQUIVO_HISTORICO, "a", encoding="utf-8") as arquivo:
            arquivo.write(linha + "\n")
        return True
    except OSError:
        return False


def jogar_letra(partida, letra):
    """Processa uma letra escolhida pelo jogador.

    Atualiza a lista de letras, a pontuação e a mensagem. Se a partida
    já terminou, não faz nada (evita salvar o histórico duas vezes).
    """
    if partida["resultado"] is not None:
        return  # partida encerrada: não altera nada

    letra = letra.upper()
    if letra in partida["letras"]:
        partida["mensagem"] = random.choice(FRASES_REPETIDA)
        partida["mensagem_cor"] = COR_AVISO
        partida["balao_inicio"] = pygame.time.get_ticks()
        return

    partida["letras"].append(letra)
    palavra = partida["palavra"]["palavra"]

    if letra in palavra:
        partida["pontos"] += PONTOS_POR_ACERTO
        partida["mensagem"] = random.choice(FRASES_ACERTO)
        partida["mensagem_cor"] = COR_ACERTO
    else:
        partida["erros"] += 1
        partida["anim_erro"] = partida["erros"] - 1
        partida["anim_inicio"] = pygame.time.get_ticks()
        partida["mensagem"] = random.choice(FRASES_ERRO)
        partida["mensagem_cor"] = COR_ERRO

    partida["balao_inicio"] = pygame.time.get_ticks()

    # Verificar se a partida terminou.
    palavra = partida["palavra"]["palavra"]
    if all(letra in partida["letras"] for letra in set(palavra)):
        partida["resultado"] = "VITORIA"
        restantes = partida["max_erros"] - partida["erros"]
        partida["pontos"] += restantes * BONUS_POR_ERRO_RESTANTE
        partida["salvo"] = salvar_resultado(partida)
        partida["fim_inicio"] = pygame.time.get_ticks()
    elif partida["erros"] >= partida["max_erros"]:
        partida["resultado"] = "DERROTA"
        partida["salvo"] = salvar_resultado(partida)
        partida["fim_inicio"] = pygame.time.get_ticks()


def carregar_historico():
    """Lê o historico.txt e devolve a lista de linhas válidas.

    Se o arquivo não existir ou tiver erro, devolve uma lista vazia.
    """
    try:
        with open(ARQUIVO_HISTORICO, "r", encoding="utf-8") as arquivo:
            return [linha.strip().lstrip("\ufeff")
                    for linha in arquivo if linha.strip()]
    except (OSError, UnicodeDecodeError):
        return []


def interpretar_linha(linha):
    """Converte uma linha do arquivo em dicionário.

    Devolve None se a linha não tiver exatamente 5 campos separados por ';'.
    """
    partes = linha.split(";")
    if len(partes) != 5:
        return None
    return {
        "data": partes[0],
        "palavra": partes[1],
        "resultado": partes[2],
        "erros": partes[3],
        "pontos": partes[4],
    }


# ---------------------------------------------------------------------------
# Tratamento de cliques e teclas
# ---------------------------------------------------------------------------
def tratar_clique(posicao, estado, partida):
    """Atualiza o estado do jogo a partir de um clique do mouse.

    Recebe a posição (x, y), o estado atual e a partida. Devolve o novo
    estado e a partida (que pode ser uma partida nova, no caso de 'JOGAR').
    """
    if estado == "menu":
        for nome, retangulo in obter_botoes_menu().items():
            if retangulo.collidepoint(posicao):
                if nome == "jogar":
                    return "jogo", iniciar_partida(DIFICULDADE_ATUAL)
                elif nome == "dificuldade":
                    alternar_dificuldade()
                    return "menu", partida
                elif nome == "sair":
                    return "sair", partida
                return nome, partida

    elif estado in ("instrucoes", "historico"):
        if obter_botao_voltar().collidepoint(posicao):
            return "menu", partida

    elif estado == "jogo" and partida is not None:
        for letra, retangulo in BOTOES_LETRAS.items():
            if retangulo.collidepoint(posicao):
                jogar_letra(partida, letra)
                if partida["resultado"] is not None:
                    return "fim", partida
                return "jogo", partida
        partida["mensagem"] = "Clique em uma letra do teclado, por favor."
        partida["mensagem_cor"] = COR_AVISO
        partida["balao_inicio"] = pygame.time.get_ticks()

    elif estado == "fim" and partida is not None:
        for nome, retangulo in obter_botoes_fim().items():
            if retangulo.collidepoint(posicao):
                if nome == "novamente":
                    return "jogo", iniciar_partida(DIFICULDADE_ATUAL)
                return "menu", partida

    return estado, partida


def tratar_tecla(evento, estado, partida):
    """Atualiza o estado do jogo a partir do teclado do computador.

    Trata ESC (voltar/sair) e letras de A a Z. Ignora teclas que não
    são letras.
    """
    if evento.key == pygame.K_ESCAPE:
        if estado == "menu":
            return "sair", partida
        return "menu", partida

    if estado == "jogo" and partida is not None:
        nome = pygame.key.name(evento.key)
        if len(nome) == 1 and nome.upper() in LETRAS:
            jogar_letra(partida, nome)
            if partida["resultado"] is not None:
                return "fim", partida

    return estado, partida


# ---------------------------------------------------------------------------
# Telas
# ---------------------------------------------------------------------------
def desenhar_menu(tela, fontes, mouse_pos):
    """Desenha o menu inicial com o título, o nível e os cinco botões."""
    desenhar_texto(tela, "FORCA", fontes["titulo"], COR_DESTAQUE,
                   centro=(LARGURA // 2, 125))
    desenhar_texto(tela, "Descubra a palavra antes que o boneco fique completo",
                   fontes["subtitulo"], COR_SUAVE, centro=(LARGURA // 2, 205))

    config = DIFICULDADES[DIFICULDADE_ATUAL]
    rotulos = {
        "jogar": "JOGAR",
        "instrucoes": "INSTRUÇÕES",
        "historico": "HISTÓRICO",
        "dificuldade": f"NÍVEL: {config['rotulo']}",
        "sair": "SAIR",
    }
    for nome, retangulo in obter_botoes_menu().items():
        fonte = fontes["texto"] if nome == "dificuldade" else fontes["subtitulo"]
        desenhar_botao(tela, retangulo, rotulos[nome], fonte, mouse_pos)

    desenhar_texto(tela, "Clique em NÍVEL para mudar a dificuldade",
                   fontes["pequena"], COR_SUAVE, centro=(LARGURA // 2, 600))
    desenhar_texto(tela, "Projeto de Programação em Python",
                   fontes["pequena"], COR_SUAVE, centro=(LARGURA // 2, 625))


def desenhar_instrucoes(tela, fontes, mouse_pos):
    """Desenha a tela de instruções com as regras e o botão de voltar."""
    desenhar_texto(tela, "COMO JOGAR", fontes["subtitulo"], COR_DESTAQUE,
                   centro=(LARGURA // 2, 70))

    config = DIFICULDADES[DIFICULDADE_ATUAL]

    esquerda = [
        ("OBJETIVO", True),
        ("Descubra a palavra antes de completar o boneco.", False),
        ("Se o boneco completar, a partida termina.", False),
        ("", False),
        ("COMO JOGAR", True),
        ("Clique nas letras ou use o teclado.", False),
        ("Letra errada: desenha uma parte do boneco.", False),
        ("Letras repetidas não contam como erro.", False),
        ("", False),
        ("HISTÓRICO", True),
        ("Cada partida é salva em historico.txt.", False),
        ("Consulte no menu HISTÓRICO.", False),
    ]
    direita = [
        ("NÍVEIS", True),
        (f"Nível atual: {config['rotulo']}.", False),
        ("Troque no botão NÍVEL do menu.", False),
        ("Fácil: até 6 letras, 6 erros.", False),
        ("Médio: 7 a 8 letras, 5 erros.", False),
        ("Difícil: 9+ letras, 4 erros.", False),
        ("", False),
        ("DICA", True),
        ("Fácil: categoria e dica desde o início.", False),
        ("Médio/Difícil: liberadas após 3 erros.", False),
        ("", False),
        ("PONTUAÇÃO", True),
        (f"Letra certa: +{PONTOS_POR_ACERTO} pontos.", False),
        (f"Vitória: +{BONUS_POR_ERRO_RESTANTE} por erro restante.", False),
        ("", False),
        ("ATALHOS", True),
        ("ESC volta ao menu.", False),
    ]

    for coluna, x in ((esquerda, 70), (direita, 480)):
        y = 118
        for texto, destaque in coluna:
            if texto:
                fonte = fontes["texto"] if destaque else fontes["pequena"]
                cor = COR_AVISO if destaque else COR_TEXTO
                desenhar_texto(tela, texto, fonte, cor, topleft=(x, y))
            y += 29 if destaque else 23

    desenhar_botao(tela, obter_botao_voltar(), "VOLTAR AO MENU",
                   fontes["subtitulo"], mouse_pos)


def desenhar_historico(tela, fontes, mouse_pos):
    """Desenha a tela de histórico lendo as partidas do arquivo."""
    desenhar_texto(tela, "HISTÓRICO", fontes["subtitulo"], COR_DESTAQUE,
                   centro=(LARGURA // 2, 60))

    registros = carregar_historico()
    if not registros:
        desenhar_texto(tela, "Nenhuma partida registrada ainda.",
                       fontes["texto"], COR_SUAVE, centro=(LARGURA // 2, 250))
    else:
        total = len(registros)
        mostrando = min(total, LIMITE_HISTORICO)
        desenhar_texto(tela, f"Mostrando as últimas {mostrando} de {total} partidas",
                       fontes["pequena"], COR_SUAVE, centro=(LARGURA // 2, 100))

        colunas = (
            ("DATA/HORA", 60),
            ("PALAVRA", 260),
            ("RESULTADO", 470),
            ("ERROS", 650),
            ("PONTUAÇÃO", 740),
        )
        for titulo, x in colunas:
            desenhar_texto(tela, titulo, fontes["pequena"], COR_SUAVE,
                           topleft=(x, 130))
        pygame.draw.line(tela, COR_BOTAO, (60, 162), (840, 162), 2)

        y = 185
        for linha in registros[-LIMITE_HISTORICO:]:
            dados = interpretar_linha(linha)
            if dados is None:
                continue
            venceu = dados["resultado"] == "VITORIA"
            desenhar_texto(tela, dados["data"], fontes["mono"], COR_SUAVE,
                           topleft=(60, y))
            desenhar_texto(tela, dados["palavra"], fontes["mono"], COR_TEXTO,
                           topleft=(260, y))
            desenhar_texto(tela, "VITÓRIA" if venceu else "DERROTA",
                           fontes["mono"], COR_ACERTO if venceu else COR_ERRO,
                           topleft=(470, y))
            desenhar_texto(tela, dados["erros"], fontes["mono"], COR_TEXTO,
                           topleft=(650, y))
            desenhar_texto(tela, dados["pontos"], fontes["mono"], COR_DESTAQUE,
                           topleft=(750, y))
            y += 36

    # Legenda explicando cada campo do histórico.
    pygame.draw.line(tela, COR_BOTAO, (60, 482), (840, 482), 1)
    desenhar_texto(tela, "Campos separados por ;  |  data/hora = fim da partida",
                   fontes["pequena"], COR_SUAVE, topleft=(60, 492))
    desenhar_texto(tela, "palavra = secreta  |  resultado = VITÓRIA ou DERROTA",
                   fontes["pequena"], COR_SUAVE, topleft=(60, 514))
    desenhar_texto(tela, "erros = letras erradas (limite do nível)  |  pontos = total",
                   fontes["pequena"], COR_SUAVE, topleft=(60, 536))

    desenhar_botao(tela, obter_botao_voltar(), "VOLTAR AO MENU",
                   fontes["subtitulo"], mouse_pos)


def desenhar_rosto(tela, expressao, deslocamento=(0, 0)):
    """Desenha os olhos e a boca do boneco, com deslocamento opcional."""
    dx, dy = deslocamento

    def p(x, y):
        """Aplica o deslocamento a um ponto do rosto."""
        return (x + dx, y + dy)

    cor = COR_ERRO if expressao == "morto" else COR_TEXTO

    if expressao == "morto":
        pygame.draw.line(tela, cor, p(315, 217), p(325, 227), 2)
        pygame.draw.line(tela, cor, p(315, 227), p(325, 217), 2)
        pygame.draw.line(tela, cor, p(335, 217), p(345, 227), 2)
        pygame.draw.line(tela, cor, p(335, 227), p(345, 217), 2)
    elif expressao == "feliz":
        pygame.draw.lines(tela, cor, False,
                          [p(315, 223), p(320, 218), p(325, 223)], 2)
        pygame.draw.lines(tela, cor, False,
                          [p(335, 223), p(340, 218), p(345, 223)], 2)
    else:
        pygame.draw.circle(tela, cor, p(320, 222), 3)
        pygame.draw.circle(tela, cor, p(340, 222), 3)

    if expressao == "feliz":
        pygame.draw.lines(tela, cor, False,
                          [p(320, 242), p(325, 247), p(330, 248),
                           p(335, 247), p(340, 242)], 2)
    elif expressao == "morto":
        pygame.draw.lines(tela, cor, False,
                          [p(320, 248), p(325, 243), p(330, 242),
                           p(335, 243), p(340, 248)], 2)
    elif expressao == "preocupado":
        pygame.draw.lines(tela, cor, False,
                          [p(322, 245), p(327, 242), p(333, 242),
                           p(338, 245)], 2)
    else:
        pygame.draw.line(tela, cor, p(322, 244), p(338, 244), 2)


def desenhar_parte(tela, parte, progresso=1.0, deslocamento=(0, 0)):
    """Desenha uma parte do boneco; `progresso` de 0 a 1 anima o traço."""
    dx, dy = deslocamento
    if parte[0] == "circulo":
        raio = max(1, int(parte[2] * progresso))
        centro = (parte[1][0] + dx, parte[1][1] + dy)
        pygame.draw.circle(tela, COR_ERRO, centro, raio, 4)
    else:
        inicio = (parte[1][0] + dx, parte[1][1] + dy)
        fim = (parte[2][0] + dx, parte[2][1] + dy)
        x = inicio[0] + (fim[0] - inicio[0]) * progresso
        y = inicio[1] + (fim[1] - inicio[1]) * progresso
        pygame.draw.line(tela, COR_ERRO, inicio, (x, y), 4)


def desenhar_forca(tela, erros, expressao="normal", garantir_cabeca=False,
                   animacao=None, deslocamento=(0, 0)):
    """Desenha a estrutura, as partes do boneco e o rosto.

    `animacao` é uma tupla (indice_da_parte, ticks_iniciais) usada para
    animar a última parte desenhada. `deslocamento` move o boneco na
    animação final de enforcamento.
    """
    dx, dy = deslocamento
    pygame.draw.line(tela, COR_MADEIRA, (90, 500), (360, 500), 8)
    pygame.draw.line(tela, COR_MADEIRA, (150, 500), (150, 170), 8)
    pygame.draw.line(tela, COR_MADEIRA, (150, 170), (330, 170), 8)
    pygame.draw.line(tela, COR_MADEIRA, (330, 170), (330 + dx, 200 + dy), 5)

    mostrar_rosto = True
    for indice, parte in enumerate(PARTES_CORPO[:erros]):
        progresso = 1.0
        if animacao is not None and indice == animacao[0]:
            decorrido = pygame.time.get_ticks() - animacao[1]
            progresso = min(1.0, max(0.0, decorrido / 220))
            if indice == 0 and progresso < 0.65:
                mostrar_rosto = False
        desenhar_parte(tela, parte, progresso, deslocamento)

    if erros >= 1 or garantir_cabeca:
        if erros == 0:
            pygame.draw.circle(tela, COR_ERRO, (330 + dx, 230 + dy), 30, 4)
        if mostrar_rosto:
            desenhar_rosto(tela, expressao, deslocamento)


def calcular_enforcamento(partida):
    """Calcula o balanço do boneco na tela de derrota.

    Primeiro o corpo cai alguns pixels; depois balança como um pêndulo,
    perdendo força com o tempo. Devolve uma tupla (dx, dy).
    """
    if partida.get("resultado") != "DERROTA":
        return (0, 0)
    inicio = partida.get("fim_inicio", 0)
    if not inicio:
        return (0, 0)

    decorrido = pygame.time.get_ticks() - inicio
    queda = min(1.0, decorrido / 450)
    dy = int(22 * queda)
    if decorrido <= 450:
        return (0, dy)

    tempo = (decorrido - 450) / 1000
    amortecimento = max(0.0, 1 - tempo / 3)
    dx = int(math.sin(tempo * 6) * 9 * amortecimento)
    return (dx, dy)


def desenhar_palavra(tela, partida, fontes):
    """Mostra as letras descobertas e os espaços das ocultas."""
    palavra = partida["palavra"]["palavra"]
    largura_slot = 44
    inicio_x = LARGURA // 2 - (len(palavra) * largura_slot) // 2
    y = 105

    for indice, letra in enumerate(palavra):
        x = inicio_x + indice * largura_slot + largura_slot // 2
        if letra in partida["letras"]:
            desenhar_texto(tela, letra, fontes["palavra"], COR_TEXTO,
                           centro=(x, y))
        elif partida["resultado"] == "DERROTA":
            desenhar_texto(tela, letra, fontes["palavra"], COR_ERRO,
                           centro=(x, y))
        else:
            pygame.draw.line(tela, COR_SUAVE, (x - 14, y + 16),
                             (x + 14, y + 16), 3)


def desenhar_teclado(tela, partida, fontes, mouse_pos):
    """Desenha as 26 letras e colore as que já foram tentadas."""
    palavra = partida["palavra"]["palavra"]
    for letra, retangulo in BOTOES_LETRAS.items():
        if letra in partida["letras"]:
            if letra in palavra:
                fundo, cor_texto = (32, 84, 60), COR_ACERTO
            else:
                fundo, cor_texto = (80, 36, 44), COR_ERRO
        elif retangulo.collidepoint(mouse_pos):
            fundo, cor_texto = COR_DESTAQUE, COR_FUNDO
        else:
            fundo, cor_texto = COR_BOTAO, COR_TEXTO

        pygame.draw.rect(tela, fundo, retangulo, border_radius=8)
        if letra not in partida["letras"] and retangulo.collidepoint(mouse_pos):
            pygame.draw.rect(tela, COR_TEXTO, retangulo, width=2,
                             border_radius=8)
        desenhar_texto(tela, letra, fontes["texto"], cor_texto,
                       centro=retangulo.center)


def montar_dica(partida):
    """Devolve o texto de tema e dica conforme o nível e os erros.

    No modo fácil (e sem nível), a dica aparece desde o início.
    No médio e no difícil, ela só é liberada após ERROS_PARA_REVELAR erros.
    """
    categoria = partida["palavra"]["categoria"]
    nivel = partida.get("dificuldade")
    bloqueada = (
        nivel in ("MEDIO", "DIFICIL")
        and partida["erros"] < ERROS_PARA_REVELAR
    )

    if bloqueada:
        faltam = ERROS_PARA_REVELAR - partida["erros"]
        plural = "letra" if faltam == 1 else "letras"
        return "Categoria: ???", f"??? — erre mais {faltam} {plural} para liberar."

    return (
        f"Categoria: {categoria}",
        DICAS_CATEGORIA.get(categoria, "Pense no tema da palavra."),
    )


def desenhar_jogo(tela, partida, fontes, mouse_pos):
    """Desenha a tela de jogo: palavra, forca, teclado e balão de fala."""
    max_erros = partida["max_erros"]
    nivel = partida.get("dificuldade")
    if nivel in DIFICULDADES:
        rotulo_nivel = DIFICULDADES[nivel]["rotulo"]
    else:
        rotulo_nivel = "PERSONALIZADO"
    expressao = (
        "preocupado" if partida["erros"] >= max(1, max_erros - 1) else "normal"
    )

    tema, dica = montar_dica(partida)
    desenhar_texto(
        tela,
        f"{tema}  |  Nível: {rotulo_nivel}",
        fontes["pequena"], COR_SUAVE, centro=(LARGURA // 2, 30),
    )
    desenhar_texto(tela, f"Dica: {dica}",
                   fontes["texto"], COR_AVISO, centro=(LARGURA // 2, 62))

    desenhar_palavra(tela, partida, fontes)

    animacao = None
    if partida.get("anim_erro", -1) >= 0:
        animacao = (partida["anim_erro"], partida["anim_inicio"])
    desenhar_forca(tela, partida["erros"], expressao, animacao=animacao)

    # Caixas com erros e pontos.
    caixas = (
        ("ERROS", f"{partida['erros']} / {max_erros}", COR_ERRO),
        ("PONTOS", str(partida["pontos"]), COR_ACERTO),
    )
    for indice, (rotulo, valor, cor) in enumerate(caixas):
        caixa = pygame.Rect(430 + indice * 212, 145, 200, 62)
        pygame.draw.rect(tela, COR_PAINEL, caixa, border_radius=8)
        desenhar_texto(tela, rotulo, fontes["pequena"], COR_SUAVE,
                       topleft=(caixa.x + 14, caixa.y + 8))
        desenhar_texto(tela, valor, fontes["texto"], cor,
                       topleft=(caixa.x + 14, caixa.y + 28))

    desenhar_balao(tela, partida["mensagem"], fontes["texto"], 400, 215, 430,
                   (365, 245), "esquerda", partida["mensagem_cor"],
                   inicio=partida.get("balao_inicio"))
    desenhar_teclado(tela, partida, fontes, mouse_pos)

    desenhar_texto(tela, "ESC volta ao menu", fontes["pequena"],
                   COR_SUAVE, centro=(636, 625))


def desenhar_fim(tela, partida, fontes, mouse_pos):
    """Desenha a tela final com o boneco, a fala e o resultado da partida."""
    venceu = partida["resultado"] == "VITORIA"
    cor = COR_ACERTO if venceu else COR_ERRO
    titulo = "VOCÊ VENCEU!" if venceu else "FIM DE JOGO"
    expressao = "feliz" if venceu else "morto"
    frase = FRASE_VITORIA if venceu else FRASE_DERROTA
    max_erros = partida["max_erros"]

    # Boneco no estado em que terminou a partida.
    # Na derrota ele cai e balança enforcado.
    desenhar_texto(tela, "O BONECO", fontes["pequena"], COR_SUAVE,
                   centro=(230, 100))
    deslocamento = calcular_enforcamento(partida)
    desenhar_forca(tela, partida["erros"], expressao, garantir_cabeca=True,
                   deslocamento=deslocamento)
    desenhar_balao(tela, frase, fontes["texto"], 400, 80, 430,
                   (365, 220), "baixo", cor,
                   inicio=partida.get("balao_inicio"))

    # Painel com o resultado.
    painel = pygame.Rect(400, 230, 460, 380)
    pygame.draw.rect(tela, COR_PAINEL, painel, border_radius=14)
    pygame.draw.rect(tela, COR_BORDA, painel, width=2, border_radius=14)

    desenhar_texto(tela, titulo, fontes["palavra"], cor, centro=(630, 275))
    desenhar_texto(tela, f"A palavra era: {partida['palavra']['palavra']}",
                   fontes["texto"], COR_TEXTO, centro=(630, 340))
    desenhar_texto(tela, f"Pontuação: {partida['pontos']} pontos",
                   fontes["texto"], COR_DESTAQUE, centro=(630, 385))
    desenhar_texto(tela, f"Erros cometidos: {partida['erros']} de {max_erros}",
                   fontes["texto"], COR_SUAVE, centro=(630, 425))

    if not partida["salvo"]:
        desenhar_texto(tela, "Não foi possível salvar o histórico.",
                       fontes["pequena"], COR_AVISO, centro=(630, 455))

    rotulos = {"novamente": "JOGAR NOVAMENTE", "menu": "MENU"}
    for nome, retangulo in obter_botoes_fim().items():
        desenhar_botao(tela, retangulo, rotulos[nome], fontes["texto"],
                       mouse_pos)

    desenhar_texto(tela, "Pressione ESC para voltar ao menu",
                   fontes["pequena"], COR_SUAVE, centro=(630, 630))


def desenhar_tela(tela, estado, partida, fontes, mouse_pos):
    """Escolhe qual tela desenhar de acordo com o estado atual."""
    desenhar_fundo(tela, pygame.time.get_ticks())

    if estado == "menu":
        desenhar_menu(tela, fontes, mouse_pos)
    elif estado == "instrucoes":
        desenhar_instrucoes(tela, fontes, mouse_pos)
    elif estado == "historico":
        desenhar_historico(tela, fontes, mouse_pos)
    elif estado == "jogo" and partida is not None:
        desenhar_jogo(tela, partida, fontes, mouse_pos)
    elif estado == "fim" and partida is not None:
        desenhar_fim(tela, partida, fontes, mouse_pos)


# ---------------------------------------------------------------------------
# Loop principal
# ---------------------------------------------------------------------------
def main():
    """Laço principal do jogo: inicializa o Pygame e roda até o jogador sair."""
    pygame.init()
    pygame.display.set_caption("Forca Noir - Projeto de Python")
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    relogio = pygame.time.Clock()

    fontes = criar_fontes()
    criar_botoes_letras()
    preparar_estrelas()

    estado = "menu"
    partida = None
    rodando = True

    while rodando:
        mouse_pos = pygame.mouse.get_pos()

        # Trata os eventos (fechar, clique, tecla).
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                rodando = False
            elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                estado, partida = tratar_clique(evento.pos, estado, partida)
            elif evento.type == pygame.KEYDOWN:
                estado, partida = tratar_tecla(evento, estado, partida)

        # Se o jogador escolheu sair, encerra.
        if estado == "sair":
            rodando = False
            continue

        # Desenha a tela do estado atual e atualiza a janela.
        desenhar_tela(tela, estado, partida, fontes, mouse_pos)
        pygame.display.flip()
        relogio.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
