// SPDX-License-Identifier: AGPL-3.0-or-later
// Mide el buscador con las búsquedas de busquedas.json: cuántas enseñan una buena respuesta entre los tres primeros resultados.
//   node herramientas/busquedas.mjs [--fallos]      Acaba con error si en castellano acierta menos del 90 %
import { readFileSync } from 'node:fs';
const aqui = new URL('..', import.meta.url), lee = f => readFileSync(new URL(f, aqui), 'utf8');
(0, eval)(lee('recursos/buscador.js'));
const motores = {}, cuenta = {};
for (const { l, q, vale } of JSON.parse(lee('herramientas/busquedas.json'))) {
  motores[l] ||= (() => { const w = {}; new Function('window', lee(`${l}/indice.js`))(w); return BUSCADOR.crear(w.INDICE, w.IGUALES, l); })();
  const r = motores[l](q).hay.map(x => `${x.p.slice(0, -5)}#${x.a}`), i = r.findIndex(x => vale.includes(x)), c = cuenta[l] ||= { n: 0, tres: 0, uno: 0 };
  c.n++; c.tres += i >= 0 && i < 3; c.uno += i === 0;
  if ((i < 0 || i > 2) && process.argv.includes('--fallos')) console.log(`${l} · ${q}\n   sale: ${r.slice(0, 4).join(' ')}\n   vale: ${vale.join(' ')}${i > 2 ? ` (en el puesto ${i + 1})` : ''}`);
}
for (const [l, c] of Object.entries(cuenta)) console.log(`${l}: ${c.tres} de ${c.n} entre los tres primeros (${Math.round(100 * c.tres / c.n)} %); ${c.uno}, el primero`);
if (cuenta.es.tres / cuenta.es.n < .9) process.exitCode = 1;
