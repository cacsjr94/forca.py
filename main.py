"""
FORCA - Projeto prático de Programação em Python
================================================

Jogo da forca com interface gráfica feita em Pygame.

Conteúdos obrigatórios: if/elif/else, while, for, listas, tuplas,
dicionários, funções e arquivos (leitura e escrita).
"""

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
MAX_ERROS = 6                    # número de partes do boneco
PONTOS_POR_ACERTO = 10           # pontos por letra correta
BONUS_POR_ERRO_RESTANTE = 5      # bônus ao vencer
LIMITE_HISTORICO = 8             # partidas mostradas na tela
ARQUIVO_HISTORICO = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "historico.txt"
)

# Cores do jogo (tuplas RGB)
COR_FUNDO = (18, 22, 35)
COR_PAINEL = (30, 36, 54)
COR_BOTAO = (44, 52, 76)
COR_BORDA = (70, 82, 116)
COR_TEXTO = (235, 238, 245)
COR_SUAVE = (150, 160, 185)
COR_DESTAQUE = (90, 170, 255)
COR_ACERTO = (80, 200, 130)
COR_ERRO = (235, 90, 100)
COR_AVISO = (245, 190, 90)
COR_BALAO = (248, 244, 232)
COR_BALAO_TEXTO = (30, 34, 50)

# Banco de palavras: lista de dicionários (sem acentos).
PALAVRAS = [
    {"palavra": "PYTHON", "dica": "Linguagem de programação", "categoria": "Tecnologia"},
    {"palavra": "COMPUTADOR", "dica": "Máquina que processa dados", "categoria": "Tecnologia"},
    {"palavra": "TECLADO", "dica": "Dispositivo com letras", "categoria": "Tecnologia"},
    {"palavra": "ELEFANTE", "dica": "Maior animal terrestre", "categoria": "Animais"},
    {"palavra": "GIRAFA", "dica": "Animal de pescoço comprido", "categoria": "Animais"},
    {"palavra": "TARTARUGA", "dica": "Animal lento com casco", "categoria": "Animais"},
    {"palavra": "BANANA", "dica": "Fruta amarela e alongada", "categoria": "Frutas"},
    {"palavra": "MORANGO", "dica": "Fruta vermelha com sementes", "categoria": "Frutas"},
    {"palavra": "ABACAXI", "dica": "Fruta com coroa de folhas", "categoria": "Frutas"},
    {"palavra": "BRASIL", "dica": "País da América do Sul", "categoria": "Países"},
    {"palavra": "JAPAO", "dica": "País asiático do sushi", "categoria": "Países"},
    {"palavra": "CANADA", "dica": "País da folha de bordo", "categoria": "Países"},
    {"palavra": "FUTEBOL", "dica": "Esporte com bola e gol", "categoria": "Esportes"},
    {"palavra": "NATACAO", "dica": "Esporte praticado na piscina", "categoria": "Esportes"},
    {"palavra": "XADREZ", "dica": "Jogo de tabuleiro com reis", "categoria": "Jogos"},
    {"palavra": "VIOLAO", "dica": "Instrumento de cordas", "categoria": "Música"},
    {"palavra": "GUITARRA", "dica": "Instrumento de cordas e amplificador", "categoria": "Música"},
    {"palavra": "MONTANHA", "dica": "Grande elevação de terreno", "categoria": "Natureza"},
    {"palavra": "OCEANO", "dica": "Grande massa de água salgada", "categoria": "Natureza"},
    {"palavra": "BIBLIOTECA", "dica": "Local com muitos livros", "categoria": "Lugares"},
]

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


def desenhar_botao(tela, retangulo, rotulo, fonte, mouse_pos=None):
    """Desenha um botão com borda."""
    pygame.draw.rect(tela, COR_BOTAO, retangulo, border_radius=10)
    pygame.draw.rect(tela, COR_BORDA, retangulo, width=2, border_radius=10)
    desenhar_texto(tela, rotulo, fonte, COR_TEXTO, centro=retangulo.center)


def desenhar_balao(tela, texto, fonte, x, y, largura, ancora, lado, cor):
    """Desenha um balão de fala simples, sem animação."""
    altura = 52
    retangulo = pygame.Rect(x, y, largura, altura)

    if lado == "esquerda":
        base1 = (x, y + 18)
        base2 = (x, y + 36)
    else:  # lado == "baixo"
        base1 = (x + 30, y + altura)
        base2 = (x + 60, y + altura)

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
    """Dicionário com os quatro botões do menu inicial."""
    x = LARGURA // 2 - 130
    return {
        "jogar": pygame.Rect(x, 310, 260, 56),
        "instrucoes": pygame.Rect(x, 382, 260, 56),
        "historico": pygame.Rect(x, 454, 260, 56),
        "sair": pygame.Rect(x, 526, 260, 56),
    }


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
def iniciar_partida():
    """Cria o dicionário que guarda o estado de uma partida."""
    return {
        "palavra": random.choice(PALAVRAS),
        "letras": [],
        "erros": 0,
        "pontos": 0,
        "mensagem": "Escolha uma letra para começar.",
        "mensagem_cor": COR_SUAVE,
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
        return

    partida["letras"].append(letra)
    palavra = partida["palavra"]["palavra"]

    if letra in palavra:
        partida["pontos"] += PONTOS_POR_ACERTO
        partida["mensagem"] = random.choice(FRASES_ACERTO)
        partida["mensagem_cor"] = COR_ACERTO
    else:
        partida["erros"] += 1
        partida["mensagem"] = random.choice(FRASES_ERRO)
        partida["mensagem_cor"] = COR_ERRO

    # Verificar se a partida terminou.
    palavra = partida["palavra"]["palavra"]
    if all(letra in partida["letras"] for letra in set(palavra)):
        partida["resultado"] = "VITORIA"
        partida["pontos"] += (MAX_ERROS - partida["erros"]) * BONUS_POR_ERRO_RESTANTE
        partida["salvo"] = salvar_resultado(partida)
    elif partida["erros"] >= MAX_ERROS:
        partida["resultado"] = "DERROTA"
        partida["salvo"] = salvar_resultado(partida)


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
                    return "jogo", iniciar_partida()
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

    elif estado == "fim" and partida is not None:
        for nome, retangulo in obter_botoes_fim().items():
            if retangulo.collidepoint(posicao):
                if nome == "novamente":
                    return "jogo", iniciar_partida()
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
    """Desenha o menu inicial com o título e os quatro botões."""
    desenhar_texto(tela, "FORCA", fontes["titulo"], COR_DESTAQUE,
                   centro=(LARGURA // 2, 130))
    desenhar_texto(tela, "Descubra a palavra antes que o boneco fique completo",
                   fontes["subtitulo"], COR_SUAVE, centro=(LARGURA // 2, 195))

    rotulos = {
        "jogar": "JOGAR",
        "instrucoes": "INSTRUÇÕES",
        "historico": "HISTÓRICO",
        "sair": "SAIR",
    }
    for nome, retangulo in obter_botoes_menu().items():
        desenhar_botao(tela, retangulo, rotulos[nome],
                       fontes["subtitulo"], mouse_pos)

    desenhar_texto(tela, "Projeto de Programação em Python",
                   fontes["pequena"], COR_SUAVE, centro=(LARGURA // 2, 620))


def desenhar_instrucoes(tela, fontes, mouse_pos):
    """Desenha a tela de instruções com as regras e o botão de voltar."""
    desenhar_texto(tela, "COMO JOGAR", fontes["subtitulo"], COR_DESTAQUE,
                   centro=(LARGURA // 2, 70))

    linhas = [
        ("OBJETIVO", True),
        ("Descubra a palavra secreta antes de completar o boneco.", False),
        ("", False),
        ("COMO JOGAR", True),
        ("Clique nas letras da tela ou use o teclado do computador.", False),
        (f"Cada letra certa vale {PONTOS_POR_ACERTO} pontos.", False),
        (f"Cada letra errada desenha uma parte do boneco (máximo de {MAX_ERROS}).", False),
        (f"Ao vencer, você ganha {BONUS_POR_ERRO_RESTANTE} pontos por erro restante.", False),
        ("Letras repetidas não contam como erro.", False),
        ("", False),
        ("ATALHOS", True),
        ("ESC volta ao menu.", False),
        ("Feche a janela para encerrar o jogo.", False),
    ]

    y = 125
    for texto, destaque in linhas:
        if texto:
            fonte = fontes["texto"] if destaque else fontes["pequena"]
            cor = COR_AVISO if destaque else COR_TEXTO
            desenhar_texto(tela, texto, fonte, cor, topleft=(80, y))
        y += 34 if destaque else 28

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
    desenhar_texto(tela, "erros = letras erradas (0 a 6)  |  pontos = total",
                   fontes["pequena"], COR_SUAVE, topleft=(60, 536))

    desenhar_botao(tela, obter_botao_voltar(), "VOLTAR AO MENU",
                   fontes["subtitulo"], mouse_pos)


def desenhar_rosto(tela, expressao):
    """Desenha os olhos e a boca do boneco."""
    cor = COR_ERRO if expressao == "morto" else COR_TEXTO

    if expressao == "morto":
        pygame.draw.line(tela, cor, (315, 217), (325, 227), 2)
        pygame.draw.line(tela, cor, (315, 227), (325, 217), 2)
        pygame.draw.line(tela, cor, (335, 217), (345, 227), 2)
        pygame.draw.line(tela, cor, (335, 227), (345, 217), 2)
    elif expressao == "feliz":
        pygame.draw.lines(tela, cor, False,
                          [(315, 223), (320, 218), (325, 223)], 2)
        pygame.draw.lines(tela, cor, False,
                          [(335, 223), (340, 218), (345, 223)], 2)
    else:
        pygame.draw.circle(tela, cor, (320, 222), 3)
        pygame.draw.circle(tela, cor, (340, 222), 3)

    if expressao == "feliz":
        pygame.draw.lines(tela, cor, False,
                          [(320, 242), (325, 247), (330, 248),
                           (335, 247), (340, 242)], 2)
    elif expressao == "morto":
        pygame.draw.lines(tela, cor, False,
                          [(320, 248), (325, 243), (330, 242),
                           (335, 243), (340, 248)], 2)
    elif expressao == "preocupado":
        pygame.draw.lines(tela, cor, False,
                          [(322, 245), (327, 242), (333, 242), (338, 245)], 2)
    else:
        pygame.draw.line(tela, cor, (322, 244), (338, 244), 2)


def desenhar_forca(tela, erros, expressao="normal", garantir_cabeca=False):
    """Desenha a estrutura, as partes do boneco e o rosto."""
    pygame.draw.line(tela, COR_SUAVE, (90, 500), (360, 500), 6)
    pygame.draw.line(tela, COR_SUAVE, (150, 500), (150, 170), 6)
    pygame.draw.line(tela, COR_SUAVE, (150, 170), (330, 170), 6)
    pygame.draw.line(tela, COR_SUAVE, (330, 170), (330, 200), 4)

    for parte in PARTES_CORPO[:erros]:
        if parte[0] == "circulo":
            pygame.draw.circle(tela, COR_ERRO, parte[1], parte[2], 4)
        else:
            pygame.draw.line(tela, COR_ERRO, parte[1], parte[2], 4)

    if erros >= 1 or garantir_cabeca:
        if erros == 0:
            pygame.draw.circle(tela, COR_ERRO, (330, 230), 30, 4)
        desenhar_rosto(tela, expressao)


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
        else:
            fundo, cor_texto = COR_BOTAO, COR_TEXTO

        pygame.draw.rect(tela, fundo, retangulo, border_radius=8)
        desenhar_texto(tela, letra, fontes["texto"], cor_texto,
                       centro=retangulo.center)


def desenhar_jogo(tela, partida, fontes, mouse_pos):
    """Desenha a tela de jogo: palavra, forca, teclado e balão de fala."""
    expressao = "preocupado" if partida["erros"] >= max(1, MAX_ERROS - 1) else "normal"

    desenhar_texto(tela, f"Categoria: {partida['palavra']['categoria']}",
                   fontes["pequena"], COR_SUAVE, centro=(LARGURA // 2, 30))
    desenhar_texto(tela, f"Dica: {partida['palavra']['dica']}",
                   fontes["texto"], COR_AVISO, centro=(LARGURA // 2, 62))

    desenhar_palavra(tela, partida, fontes)
    desenhar_forca(tela, partida["erros"], expressao)

    # Caixas com erros e pontos.
    caixas = (
        ("ERROS", f"{partida['erros']} / {MAX_ERROS}", COR_ERRO),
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
                   (365, 245), "esquerda", partida["mensagem_cor"])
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

    # Boneco no estado em que terminou a partida.
    desenhar_texto(tela, "O BONECO", fontes["pequena"], COR_SUAVE,
                   centro=(230, 100))
    desenhar_forca(tela, partida["erros"], expressao, garantir_cabeca=True)
    desenhar_balao(tela, frase, fontes["texto"], 400, 80, 430,
                   (365, 220), "baixo", cor)

    # Painel com o resultado.
    painel = pygame.Rect(400, 230, 460, 380)
    pygame.draw.rect(tela, COR_PAINEL, painel, border_radius=14)
    pygame.draw.rect(tela, COR_BORDA, painel, width=2, border_radius=14)

    desenhar_texto(tela, titulo, fontes["palavra"], cor, centro=(630, 275))
    desenhar_texto(tela, f"A palavra era: {partida['palavra']['palavra']}",
                   fontes["texto"], COR_TEXTO, centro=(630, 340))
    desenhar_texto(tela, f"Pontuação: {partida['pontos']} pontos",
                   fontes["texto"], COR_DESTAQUE, centro=(630, 385))
    desenhar_texto(tela, f"Erros cometidos: {partida['erros']} de {MAX_ERROS}",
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
    tela.fill(COR_FUNDO)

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
    pygame.display.set_caption("Forca - Projeto de Python")
    tela = pygame.display.set_mode((LARGURA, ALTURA))
    relogio = pygame.time.Clock()

    fontes = criar_fontes()
    criar_botoes_letras()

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
