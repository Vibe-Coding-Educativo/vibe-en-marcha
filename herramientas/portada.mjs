// SPDX-License-Identifier: AGPL-3.0-or-later
// Mide si la portada cabe entera en una pantalla de ordenador, en los cinco idiomas. Falla si en alguna sobra.
// Uso: NODE_PATH=$(npm root -g) node herramientas/portada.mjs   (después de construir.py; necesita Playwright)
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
const { chromium, firefox, webkit } = createRequire(import.meta.url)('playwright');
const raiz = new URL('../', import.meta.url), ventanas = [[1280, 600], [1366, 625], [1440, 780], [1536, 730], [1920, 900], [1920, 940], [2560, 1300]];
let mal = 0;
await Promise.all([chromium, firefox, webkit].map(async (navegador) => {
  const b = await navegador.launch();
  for (const [width, height] of ventanas) {
    const p = await b.newPage({ viewport: { width, height } });
    for (const l of ['es', 'ca', 'gl', 'eu', 'en']) {
      await p.goto(new URL(`${l}/index.html`, raiz).href); await p.waitForTimeout(150);
      const sobra = await p.evaluate(() => document.documentElement.scrollHeight - innerHeight);
      if (sobra > 0) { mal++; console.log(`${navegador.name()} ${width}x${height} ${l}: sobran ${sobra} px`); }
      if (process.env.CAPTURAS && navegador === chromium && 'es eu'.includes(l)) await p.screenshot({ path: `${process.env.CAPTURAS}/alto-${width}-${height}-${l}.png` });
    }
    await p.close();
  }
  await b.close();
}));
console.log(mal ? `${mal} casos en que no cabe` : `Cabe en las ${ventanas.length} ventanas, tres navegadores y cinco idiomas`);
process.exit(mal ? 1 : 0);
