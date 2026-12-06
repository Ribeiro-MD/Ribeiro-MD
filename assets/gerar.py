"""Gera os GIFs pixel-art do README do perfil.

Correr a partir da raiz do repo:  python assets/gerar.py   (precisa de Pillow)
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

PASTA = Path(__file__).parent

# Paleta rosa/ameixa do portefólio
FUNDO = (26, 0, 22)
AMEIXA = (43, 16, 37)
ROSA = (168, 69, 106)
ROSA_CLARO = (201, 119, 154)
ROSA_PALIDO = (217, 160, 180)
BRANCO = (250, 230, 238)
AMARELO = (255, 214, 102)
LARANJA = (255, 140, 90)

# Letra 5x7 desenhada à mão: "#" é um píxel aceso
GLIFOS = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "C": [".###.", "#...#", "#....", "#....", "#....", "#...#", ".###."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "b": ["#....", "#....", "####.", "#...#", "#...#", "#...#", "####."],
    "e": [".....", ".....", ".###.", "#...#", "#####", "#....", ".####"],
    "i": ["..#..", ".....", ".##..", "..#..", "..#..", "..#..", ".###."],
    "o": [".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."],
    "r": [".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."],
    "!": ["..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."],
    " ": ["....."] * 7,
}


def largura_texto(texto, escala):
    return len(texto) * 6 * escala - escala


def escrever(draw, texto, x, y, escala, cor):
    """Desenha o texto e devolve as posições dos píxeis acesos (para efeitos)."""
    pixeis = []
    for i, letra in enumerate(texto):
        for linha, fila in enumerate(GLIFOS[letra]):
            for coluna, c in enumerate(fila):
                if c == "#":
                    px = x + (i * 6 + coluna) * escala
                    py = y + linha * escala
                    cor_px = cor(px, py) if callable(cor) else cor
                    draw.rectangle([px, py, px + escala - 1, py + escala - 1], fill=cor_px)
                    pixeis.append((px, py))
    return pixeis


def misturar(a, b, t):
    return tuple(round(a[k] + (b[k] - a[k]) * t) for k in range(3))


def guardar(nome, frames, ms):
    frames[0].save(
        PASTA / nome, save_all=True, append_images=frames[1:],
        duration=ms, loop=0, optimize=False, disposal=2,
    )


def estrela(draw, x, y, tamanho, cor):
    draw.point((x, y), fill=cor)
    if tamanho > 1:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            draw.point((x + dx, y + dy), fill=cor)
    if tamanho > 2:
        for dx, dy in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            draw.point((x + dx, y + dy), fill=misturar(cor, AMEIXA, 0.5))


def cabecalho():
    """RibeiroMD em letras grandes, com um brilho a passar e estrelas a piscar."""
    texto, escala = "RibeiroMD", 8
    w, h = 560, 120
    x0 = (w - largura_texto(texto, escala)) // 2
    y0 = (h - 7 * escala) // 2
    random.seed(7)
    estrelas = [(random.randrange(4, w - 4), random.randrange(4, h - 4), random.random())
                for _ in range(40)]
    estrelas = [e for e in estrelas
                if not (x0 - 12 < e[0] < w - x0 + 12 and y0 - 10 < e[1] < y0 + 7 * escala + 10)]
    n = 16
    frames = []
    for f in range(n):
        img = Image.new("RGB", (w, h), FUNDO)
        d = ImageDraw.Draw(img)
        d.rectangle([3, 3, w - 4, h - 4], outline=AMEIXA, width=3)
        for sx, sy, fase in estrelas:
            brilho = (math.sin((f / n + fase) * 2 * math.pi) + 1) / 2
            estrela(d, sx, sy, 1 + round(brilho * 2), misturar(AMEIXA, ROSA_PALIDO, brilho))
        brilho_x = -80 + (w + 160) * f / (n - 1)

        def cor(px, py):
            base = misturar(ROSA_CLARO, ROSA, (py - y0) / (7 * escala))
            perto = max(0.0, 1 - abs((px + (py - y0)) - brilho_x) / 40)
            return misturar(base, BRANCO, perto)

        escrever(d, texto, x0 + escala, y0 + escala, escala, AMEIXA)  # sombra
        escrever(d, texto, x0, y0, escala, cor)
        frames.append(img)
    guardar("ribeiromd.gif", frames, 90)


def terminal():
    """Pequena janela de terminal com o cursor a piscar."""
    w, h = 48, 32
    frames = []
    for f in range(2):
        img = Image.new("RGB", (w, h), FUNDO)
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, w - 1, h - 1], fill=AMEIXA)
        d.rectangle([0, 0, w - 1, 6], fill=ROSA)
        for i, c in enumerate((BRANCO, ROSA_PALIDO, ROSA_CLARO)):
            d.rectangle([3 + i * 5, 2, 5 + i * 5, 4], fill=c)
        d.rectangle([2, 8, w - 3, h - 3], fill=FUNDO)
        # prompt ">"
        for k in range(3):
            d.point((6 + k, 13 + k), fill=ROSA_CLARO)
            d.point((6 + k, 17 - k), fill=ROSA_CLARO)
        d.line([12, 17, 22, 17], fill=ROSA_PALIDO)
        d.line([6, 23, 16, 23], fill=ROSA)
        if f == 0:
            d.rectangle([19, 20, 22, 24], fill=BRANCO)
        frames.append(img.resize((w * 2, h * 2), Image.NEAREST))
    guardar("terminal.gif", frames, 500)


def em_construcao():
    """Faixa às riscas a andar com UNDER CONSTRUCTION por cima."""
    texto, escala = "UNDER CONSTRUCTION", 2
    w, h = 260, 36
    tw = largura_texto(texto, escala)
    n = 8
    frames = []
    for f in range(n):
        img = Image.new("RGB", (w, h), FUNDO)
        d = ImageDraw.Draw(img)
        for x in range(-h, w + h, 16):
            xs = x + f * 2
            d.polygon([(xs, 0), (xs + 8, 0), (xs + 8 - h, h), (xs - h, h)], fill=AMARELO)
        caixa = [(w - tw) // 2 - 6, (h - 7 * escala) // 2 - 4,
                 (w + tw) // 2 + 5, (h + 7 * escala) // 2 + 3]
        d.rectangle(caixa, fill=FUNDO)
        cor = BRANCO if f < n // 2 else ROSA_CLARO
        escrever(d, texto, (w - tw) // 2, (h - 7 * escala) // 2, escala, cor)
        frames.append(img)
    guardar("under-construction.gif", frames, 120)


def chama(d, cx, base, altura, largura, t):
    """Uma língua de fogo feita de faixas horizontais que ondulam."""
    for y in range(altura):
        frac = y / altura
        meia = largura * (1 - frac) ** 0.8 / 2
        desvio = math.sin(t + frac * 5) * 2 * frac
        if frac < 0.35:
            cor = AMARELO
        elif frac < 0.7:
            cor = LARANJA
        else:
            cor = ROSA
        d.line([cx - meia + desvio, base - y, cx + meia + desvio, base - y], fill=cor)


def hot():
    """HOT! com chamas por baixo, ao estilo dos sites antigos."""
    w, h = 34, 16
    n = 6
    frames = []
    for f in range(n):
        img = Image.new("RGB", (w, h), FUNDO)
        d = ImageDraw.Draw(img)
        for i, cx in enumerate(range(3, w, 5)):
            chama(d, cx, h - 1, 6 + (i + f) % 3 * 2, 6, f + i)
        cor = BRANCO if f % 2 else AMARELO
        escrever(d, "HOT!", 4, 2, 1, (0, 0, 0))
        escrever(d, "HOT!", 3, 1, 1, cor)
        frames.append(img.resize((w * 2, h * 2), Image.NEAREST))
    guardar("hot.gif", frames, 110)


def botao(nome, texto, fundo, letra, borda):
    """Botão 88x31 como os de antigamente."""
    img = Image.new("RGB", (88, 31), borda)
    d = ImageDraw.Draw(img)
    d.rectangle([1, 1, 86, 29], fill=fundo)
    d.line([1, 1, 86, 1], fill=misturar(fundo, BRANCO, 0.4))
    d.line([1, 1, 1, 29], fill=misturar(fundo, BRANCO, 0.4))
    linhas = texto.split("\n")
    y = (31 - (len(linhas) * 9 - 2)) // 2
    for linha in linhas:
        escrever(d, linha, (88 - largura_texto(linha, 1)) // 2, y, 1, letra)
        y += 9
    img.save(PASTA / nome)


def chamas():
    """Faixa larga de chamas para fechar a página."""
    w, h = 560, 40
    n = 8
    random.seed(3)
    linguas = [(x, random.randint(18, 38), random.random() * 6) for x in range(0, w + 8, 7)]
    frames = []
    for f in range(n):
        img = Image.new("RGB", (w, h), FUNDO)
        d = ImageDraw.Draw(img)
        for x, alt, fase in linguas:
            a = alt + math.sin(f / n * 2 * math.pi + fase) * 5
            chama(d, x, h - 1, int(a), 12, f / n * 2 * math.pi + fase)
        frames.append(img)
    guardar("flames.gif", frames, 90)


if __name__ == "__main__":
    cabecalho()
    terminal()
    em_construcao()
    hot()
    chamas()
    botao("made-with-java.png", "MADE WITH\nJAVA", AMEIXA, ROSA_PALIDO, ROSA)
    botao("fabric.png", "FABRIC\nMODS", (219, 208, 180), FUNDO, ROSA)
    botao("linux.png", "LINUX\nNOW!", FUNDO, AMARELO, ROSA_CLARO)
    botao("firefox.png", "BEST VIEWED\nIN FIREFOX", ROSA, BRANCO, AMEIXA)
    print("feito")
