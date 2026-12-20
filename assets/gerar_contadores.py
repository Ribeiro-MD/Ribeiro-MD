"""Gera os contadores do README no estilo do VISITORS. Uso: python3 gerar_contadores.py"""
import pathlib

AQUI = pathlib.Path(__file__).parent
ROXO = "#3b3557"
TEXTO = {"": "#f0f6fc", "-light": "#1e1b2e"}  # modo escuro e modo claro
# ficheiro, texto, número (None: o número vem do shields.io, ao lado), largura do texto
CONTADORES = [
    ("visitors-badge", "VISITORS", None, 80),
    ("websites", "WEBSITES BUILT", "14", 138),
    ("qol-apps", "QOL APPS", "12", 78),
]

for ficheiro, texto, numero, largura in CONTADORES:
    caixa = largura + 24
    total = caixa + (42 if numero else 0)
    bloco = (f'<rect x="{caixa}" width="42" height="28" fill="{ROXO}"/>'
             f'<text x="{caixa + 20}" y="17.5" text-anchor="middle" font-size="10" font-weight="bold" textLength="17" fill="#fff">{numero}</text>'
             if numero else "")
    rotulo = f"{texto} {numero or ''}".strip().lower()
    for sufixo, cor in TEXTO.items():
        (AQUI / f"{ficheiro}{sufixo}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{total}" height="28" viewBox="0 0 {total} 28" role="img" '
            f'aria-label="{rotulo}" font-family="Verdana,Geneva,\'DejaVu Sans\',sans-serif">'
            f'<path d="M{caixa} 1H1V27H{caixa}" fill="none" stroke="{ROXO}" stroke-width="2"/>'
            f'<text x="{caixa / 2 + .5}" y="18.5" text-anchor="middle" font-size="13" textLength="{largura}" fill="{cor}">{texto}</text>'
            f'{bloco}</svg>\n')
