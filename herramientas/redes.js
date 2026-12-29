// SPDX-License-Identifier: AGPL-3.0-or-later
// Imagen para redes sociales de cada idioma (1200 × 630), hecha con la portada ya generada.
// Uso: node herramientas/redes.js   (después de construir.py; necesita Playwright)
const { chromium } = require('playwright');
const { join } = require('path');
const raiz = join(__dirname, '..');
(async () => {
  const nav = await chromium.launch();
  await Promise.all(['es', 'ca', 'gl', 'eu', 'en'].map(async (l) => {
    const p = await nav.newPage({ viewport: { width: 1200, height: 630 }, colorScheme: 'light' });
    await p.goto('file://' + join(raiz, l, 'index.html')); const titulo = await p.textContent('h1');
    await p.goto('file://' + join(raiz, l, 'por-donde-empezar.html'));
    await p.evaluate((titulo) => {
      const q = (s) => document.querySelector(s);
      const paradas = [...document.querySelectorAll('.camino .parada')].map((x) => x.innerHTML);
      const nombre = q('.sitio span').textContent, logo = q('.sitio img').src, escudo = q('.grupo img').src;
      document.body.innerHTML = `<div class="r"><div class="t"><p class="n"><img src="${logo}" alt="">${nombre}</p><h1>${titulo}</h1></div>
        <img class="e" src="${escudo}" alt=""><div class="c">${paradas.map((s, i) => `<div style="--c:var(--c${i + 1});--t:var(--t${i + 1})">${s}</div>`).join('')}</div></div>`;
      const e = document.createElement('style');
      e.textContent = `body{min-height:0}.r{position:relative;width:1200px;height:630px;overflow:hidden;background:linear-gradient(#ffd96b 0 340px,var(--aire) 340px,var(--aire2))}
        .t{padding:62px 250px 0 50px}.n{display:flex;align-items:center;gap:16px;margin:0 0 14px;font-size:35px;font-weight:700;line-height:1.1}.n img{width:54px;height:54px;border-radius:11px}
        h1{margin:0;font-size:62px;line-height:1.08;letter-spacing:-.01em;text-wrap:balance}.e{position:absolute;right:40px;top:68px;width:204px;height:204px}
        .c{position:absolute;left:0;right:0;bottom:0;display:grid;grid-template-columns:repeat(5,240px)}.c>div{background:none;padding:0;margin:0}.c svg{overflow:visible;display:block;width:240px;height:auto;margin-bottom:-1px}
        .c::after{content:"";grid-column:1/-1;height:80px;position:relative;background:linear-gradient(90deg,var(--t1) 0 20%,var(--t2) 0 40%,var(--t3) 0 60%,var(--t4) 0 80%,var(--t5) 0)}`;
      document.head.append(e);
    }, titulo);
    await p.waitForTimeout(400);
    await p.screenshot({ path: join(raiz, `recursos/redes/${l}.jpg`), type: 'jpeg', quality: 88 });
  }));
  await nav.close();
})();
