// Desenha o número de visitas do perfil num SVG com letra maior que a do shields.io.
// Cada GET conta uma visita na base D1 (schema.sql).
export default {
  async fetch(request, env) {
    if (request.method !== "GET" || new URL(request.url).pathname !== "/") return new Response(null, { status: 404 });
    const total = await env.DB.prepare("UPDATE visitas SET total = total + 1 WHERE id = 1 RETURNING total").first("total");
    const numero = total.toLocaleString("en-US");
    const largura = numero.length * 9 + 20;
    return new Response(
      `<svg xmlns="http://www.w3.org/2000/svg" width="${largura}" height="28" viewBox="0 0 ${largura} 28" role="img" aria-label="${numero}" font-family="Verdana,Geneva,'DejaVu Sans',sans-serif">` +
      `<rect width="${largura}" height="28" fill="#3b3557"/>` +
      `<text x="${largura / 2}" y="19" text-anchor="middle" font-size="13" font-weight="bold" fill="#fff">${numero}</text></svg>`,
      { headers: { "content-type": "image/svg+xml", "cache-control": "max-age=0, no-cache, no-store, must-revalidate" } },
    );
  },
};
