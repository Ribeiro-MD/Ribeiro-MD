"""Gera os cartões de projetos do README. Uso: python3 gerar_cartoes.py"""
import pathlib
from html import escape

AQUI = pathlib.Path(__file__).parent
CONTORNO = "#3b3557"  # roxo-noite
# r a e w g y são as cores dos ícones; o resto é texto
TEMAS = {
    "": {"r": "#d9a0b4", "a": "#a8456a", "e": CONTORNO, "w": "#ffffff", "g": "#7ee0a1", "y": "#f5c86b",
         "titulo": "#d9a0b4", "texto": "#c9c4da", "forte": "#ffffff"},
    "-light": {"r": "#a8456a", "a": "#d9a0b4", "e": CONTORNO, "w": "#ffffff", "g": "#7ee0a1", "y": "#f5c86b",
               "titulo": "#a8456a", "texto": "#4b4660", "forte": "#1e1b2e"},
}
LINGUAGENS = {"Python": "#3572A5"}

# ícones pixel-art de 12x12, cada letra é uma cor de TEMAS
WEBCAM = """
............
...rrrrrr...
..raaaaaar..
.raawwwwaar.
.raweeeewar.
.raweweewar.
.raweeeewar.
.raawwwwaar.
..raaaaaar..
...rrrrrr...
.....rr.....
...rrrrrr..."""
TERMINAL = """
............
rrrrrrrrrrrr
raaaaaaaaaar
rrrrrrrrrrrr
reeeeeeeeeer
regeeeeeeeer
reegeeeeeeer
regeeggggeer
reeeeeeeeeer
reeeeeeeeeer
rrrrrrrrrrrr
............"""
BARRAS = """
............
rrrrrrrrrrrr
reeeeeeeeeer
reeeeeeeaaer
reeeeeeeaaer
reeeeyyeaaer
reeeeyyeaaer
reggeyyeaaer
reggeyyeaaer
reggeyyeaaer
rrrrrrrrrrrr
............"""

CARTOES = [
    ("CamWire", WEBCAM, ["Your Android phone as a", "webcam for your Linux PC"], "Python", "Android + Linux"),
    ("DMR Remote", TERMINAL, ["Control your PC and AI", "agents from your phone"], "Python", "Android + Arch"),
    ("DeskStats", BARRAS, ["CPU, GPU, RAM and temps", "in an Android widget"], "Python", "Android + Linux"),
]


def pixeis(desenho, cores, x, y, lado=4):
    return "".join(
        f'<rect x="{x + c * lado}" y="{y + l * lado}" width="{lado}" height="{lado}" fill="{cores[p]}"/>'
        for l, linha in enumerate(desenho.split()) for c, p in enumerate(linha) if p != ".")


def cartao(cores, nome, icone, texto, linguagem, plataformas):
    linhas = "".join(f'<text x="18" y="{92 + i * 18}" font-size="13" fill="{cores["texto"]}">{escape(t)}</text>'
                     for i, t in enumerate(texto))
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="270" height="152" viewBox="0 0 270 152" role="img" '
        f'aria-label="{escape(nome + ": " + " ".join(texto))}" font-family="\'Open Sans\',\'Noto Sans\',\'Segoe UI\',sans-serif">'
        f'<rect x="1" y="1" width="268" height="150" rx="12" fill="none" stroke="{CONTORNO}" stroke-width="2"/>'
        f'<g shape-rendering="crispEdges">{pixeis(icone, cores, 18, 14)}</g>'
        f'<text x="78" y="45" font-size="18" font-weight="700" fill="{cores["titulo"]}">{escape(nome)}</text>{linhas}'
        f'<circle cx="23" cy="133" r="5" fill="{LINGUAGENS[linguagem]}"/>'
        f'<text x="34" y="137" font-size="12" fill="{cores["forte"]}">{linguagem}</text>'
        f'<text x="252" y="137" font-size="12" fill="{cores["texto"]}" text-anchor="end">{escape(plataformas)}</text></svg>')


for c in CARTOES:
    for sufixo, cores in TEMAS.items():
        (AQUI / f"card-{c[0].lower().replace(" ", "-")}{sufixo}.svg").write_text(cartao(cores, *c))
