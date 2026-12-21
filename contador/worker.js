// Desenha o número de visitas do perfil num SVG com letra maior que a do shields.io.
// Cada pedido conta uma visita no komarev (substitui o pixel que contava antes).
const KOMAREV = "https://komarev.com/ghpvc/?username=Ribeiro-MD&base=2014&style=flat-square";

export default {
  async fetch() {
    const svg = await (await fetch(KOMAREV)).text();
    const numero = [...svg.matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map(m => m[1]).pop() ?? "?";
    const largura = numero.length * 9 + 20;
    return new Response(
      `<svg xmlns="http://www.w3.org/2000/svg" width="${largura}" height="28" viewBox="0 0 ${largura} 28" role="img" aria-label="${numero}" font-family="Verdana,Geneva,'DejaVu Sans',sans-serif">` +
      `<rect width="${largura}" height="28" fill="#3b3557"/>` +
      `<text x="${largura / 2}" y="19" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">${numero}</text></svg>`,
      { headers: { "content-type": "image/svg+xml", "cache-control": "max-age=0, no-cache, no-store, must-revalidate" } },
    );
  },
};
