// SPDX-License-Identifier: AGPL-3.0-or-later
(() => {
  const raiz = document.documentElement, oscuro = matchMedia('(prefers-color-scheme: dark)');
  raiz.classList.add('js');
  const sis = () => oscuro.matches ? 'dark' : 'light';
  // El tema elegido a mano dura mientras el sistema no cambie el suyo y no se recuerda en otra visita.
  try { const [t, s] = (sessionStorage.getItem('tema') || '').split('|'); if (t && s === sis()) raiz.dataset.theme = t; } catch (_) {}
  oscuro.addEventListener('change', () => { delete raiz.dataset.theme; try { sessionStorage.removeItem('tema'); } catch (_) {} });

  document.addEventListener('DOMContentLoaded', () => {
    const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
    if (!$('.tema')) return;    // la página se está cambiando por otra (desvío de una dirección antigua)
    $('.tema').onclick = () => { const t = (raiz.dataset.theme || sis()) === 'dark' ? 'light' : 'dark'; raiz.dataset.theme = t; try { sessionStorage.setItem('tema', t + '|' + sis()); } catch (_) {} };

    // Tema y edad: completan el prompt mientras se escriben
    $$('input[data-para]').forEach(i => i.addEventListener('input', () =>
      $$(`mark[data-campo="${i.dataset.para}"]`).forEach(m => m.textContent = i.value.trim() || '…')));

    // Declaración del MIAE: el nivel elegido entra en la frase
    const niv = $('select[data-nivel]');
    if (niv) niv.onchange = () => { const m = $('mark[data-campo=nivel]'); m.textContent = m.dataset.plantilla.replace('{n}', niv.value).replace('{nombre}', niv.selectedOptions[0].dataset.nombre); };
    // El índice: a la vista en pantallas anchas y plegado en las demás
    const ind = $('.plegable'), ancha = matchMedia('(min-width: 62rem)');
    if (ind) { ancha.addEventListener('change', () => ind.open = ancha.matches); const a = $('[aria-current]', ind), caja = ind.parentElement; if (ancha.matches && a) caja.scrollTop = Math.max(0, a.offsetTop - caja.clientHeight / 2); }
    const idi = $('.idiomas');
    if (idi) { document.addEventListener('click', e => { if (!idi.contains(e.target)) idi.open = false; }); idi.addEventListener('keydown', e => { if (e.key === 'Escape') { idi.open = false; $('summary', idi).focus(); } }); }

    $$('.copiar').forEach(b => b.onclick = async () => {
      const p = $('.texto', b.parentElement), r = $('span', b), antes = b.dataset.rotulo ||= r.textContent;
      try { await navigator.clipboard.writeText(p.textContent); }
      catch (_) { const s = getSelection(), g = document.createRange(); g.selectNodeContents(p); s.removeAllRanges(); s.addRange(g); if (!document.execCommand('copy')) return; }
      r.textContent = document.body.dataset.copiado; b.classList.add('hecho');
      const av = $('.aviso-copiado'); av.textContent = ''; setTimeout(() => av.textContent = r.textContent, 100);   // para los lectores de pantalla
      clearTimeout(b.t); b.t = setTimeout(() => { r.textContent = antes; b.classList.remove('hecho'); av.textContent = ''; }, 2000);
    });

    // Compartir la página: un clic copia su enlace; «Enviar» sale solo donde el dispositivo sabe hacerlo (ADR 13)
    const comp = $('.compartir');
    if (comp) {
      const url = comp.dataset.enlace, b = $('.copia-enlace', comp), r = $('span', b), antes = r.textContent, av = $('.aviso-copiado'), envia = $('.envia', comp);
      b.onclick = async () => {
        try { await navigator.clipboard.writeText(url); }
        catch (_) { const c = document.createElement('textarea'); c.value = url; c.style.cssText = 'position:fixed;top:0;opacity:0'; document.body.append(c); c.select(); const bien = document.execCommand('copy'); c.remove(); b.focus(); if (!bien) return; }
        b.style.minWidth = b.offsetWidth + 'px'; r.textContent = document.body.dataset.copiado; b.classList.add('hecho'); av.textContent = ''; setTimeout(() => av.textContent = r.textContent, 100);
        clearTimeout(b.t); b.t = setTimeout(() => { r.textContent = antes; b.classList.remove('hecho'); av.textContent = ''; }, 2000);
      };
      if (navigator.share) { envia.hidden = false; envia.onclick = () => navigator.share({ title: $('h1').textContent, url }).catch(() => {}); }
    }

    // Ordenador y consola: se muestra solo lo que corresponde a la elección (Windows, si no se cambia)
    if ($('.selectores')) {
      const pinta = () => { const v = { sistema: $('input[name=sistema]:checked')?.value, consola: $('input[name=consola]:checked').value };
        $$('main [data-sistema], main [data-consola]').forEach(x => x.hidden = ['sistema', 'consola'].some(k => x.dataset[k] && x.dataset[k] !== v[k])); };
      $$('.selectores input').forEach(i => i.onchange = pinta); pinta();
    }

    // El buscador (ADR 11): el índice y el motor se piden la primera vez que se abre
    const cuadro = $('#buscar'), campo = $('input', cuadro), abreBuscar = $('.abre-buscar'); let busca, pide;
    const carga = () => pide ||= Promise.all([cuadro.dataset.indice, cuadro.dataset.motor].map(u => new Promise((si, no) => { const s = document.createElement('script'); s.src = u; s.onload = si; s.onerror = no; document.head.append(s); })))
      .then(() => { busca = BUSCADOR.crear(window.INDICE, window.IGUALES, raiz.lang); }).catch(() => { pide = null; });
    const senala = (t, si, base = 0) => { const f = document.createDocumentFragment(); let i = 0; si.forEach(p => { f.append(t.slice(i, p.i - base)); const m = document.createElement('mark'); m.textContent = t.slice(p.i - base, p.f - base); f.append(m); i = p.f - base; }); f.append(t.slice(i)); return f; };
    const pon = async () => {
      const q = campo.value; await carga(); if (!busca || q !== campo.value) return;
      const hay = q.trim().length > 1, r = hay ? busca(q) : { hay: [], exacto: true }, ol = $('ol', cuadro), n = r.hay.length;
      ol.replaceChildren(...r.hay.map(x => {
        const li = document.createElement('li'), a = document.createElement('a'), b = document.createElement('b'), g = document.createElement('small'), s = document.createElement('span'), x1 = BUSCADOR.extracto(x.n, r.directas, 200), x2 = BUSCADOR.extracto(x.t, BUSCADOR.extracto(x.t, r.directas).si.length ? r.directas : r.marca);
        const palabras = [...new Set([...$$('mark', senala(x2.trozo, x2.si, x2.base))].map(m => BUSCADOR.llano(m.textContent)))];
        a.href = x.p + (x.a ? '#' + x.a : ''); a.dataset.palabras = palabras.join(','); b.append(senala(x1.trozo, x1.si, x1.base));
        g.textContent = [x.s, x.g === x.n ? '' : x.g].filter(Boolean).join(' › '); s.append(x2.antes ? '… ' : '', senala(x2.trozo, x2.si, x2.base), x2.despues ? '…' : '');
        a.append(b, g, s); li.append(a); return li; }));
      $('.sugerencias', cuadro).hidden = hay; $('.parecido', cuadro).hidden = !hay || !n || r.exacto; $('.nada', cuadro).hidden = !hay || n > 0; $('.hallazgos', cuadro).scrollTop = 0;
      clearTimeout(pon.t); const c = $('.cuantos', cuadro); pon.t = setTimeout(() => c.textContent = !hay || !n ? '' : n === 1 ? c.dataset.uno : c.dataset.varios.replace('{n}', n), 500);
    };
    const buscar = () => { if ($('dialog[open]')) return; carga(); cuadro.showModal(); campo.focus(); campo.select(); pon(); };
    abreBuscar.onclick = buscar; campo.oninput = pon;
    $$('.sugerencias button', cuadro).forEach(b => b.onclick = () => { campo.value = b.textContent; campo.focus(); pon(); });
    document.addEventListener('keydown', e => { const escribe = /^(input|textarea|select)$/i.test(e.target.tagName) || e.target.isContentEditable;
      if ((e.key.toLowerCase() === 'k' && (e.ctrlKey || e.metaKey)) || (e.key === '/' && !escribe && !e.ctrlKey && !e.altKey && !e.metaKey)) { if (!$('dialog[open]')) { e.preventDefault(); buscar(); } } });
    $('form', cuadro).onsubmit = e => { e.preventDefault(); $('ol a', cuadro)?.click(); };
    cuadro.addEventListener('keydown', e => { if (e.key === 'Escape') { e.preventDefault(); cierra(cuadro); return; } if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return; const l = [campo, ...$$('ol a', cuadro)], i = l.indexOf(document.activeElement); if (i < 0) return; e.preventDefault(); l[Math.max(0, Math.min(l.length - 1, i + (e.key === 'ArrowDown' ? 1 : -1)))].focus(); });
    // En la página, se abre lo plegado y se señalan las palabras. Van en la dirección solo hasta que se llega
    const llega = (id, palabras) => {
      $$('mark.hallado').forEach(m => m.replaceWith(...m.childNodes));
      const d = id ? document.getElementById(id) : $('main'); if (!d) return;
      for (let x = d; x; x = x.parentElement) if (x.tagName === 'DETAILS') x.open = true;
      if (id) d.scrollIntoView({ block: 'start' });
      const zona = d.tagName === 'H2' || d.tagName === 'H3' ? (() => { const v = [d]; for (let x = d.nextElementSibling; x && !/^H[12]$/.test(x.tagName); x = x.nextElementSibling) v.push(x); return v; })() : [d];
      const llano = t => [...t.replace(/l·l/gi, 'll')].map(c => c.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()).join('');
      const textos = []; zona.forEach(z => { const w = document.createTreeWalker(z, NodeFilter.SHOW_TEXT, n => n.parentElement.closest('button, svg, mark, select, .texto') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT); while (w.nextNode()) textos.push(w.currentNode); });
      textos.forEach(n => { const si = [...n.data.matchAll(/[\p{L}\p{N}·]+/gu)].filter(m => palabras.includes(llano(m[0]))).map(m => ({ i: m.index, f: m.index + m[0].length })); if (si.length) { const f = senala(n.data, si); $$('mark', f).forEach(m => m.className = 'hallado'); n.replaceWith(f); } });
    };
    $('ol', cuadro).addEventListener('click', e => {
      const a = e.target.closest('a'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault();
      const [p, id = ''] = a.getAttribute('href').split('#'), ficha = p === 'ayuda.html' && raiz.dataset.pagina !== 'ayuda' && $(`#ayuda details[data-ficha="${id}"]`);
      if (ficha) { cuadro.close(); $$('#ayuda details').forEach(d => d.open = d === ficha); $('#ayuda').showModal(); ficha.scrollIntoView({ block: 'nearest' }); $('summary', ficha).focus(); }
      else if (p === raiz.dataset.pagina + '.html') { cuadro.close(); history.pushState(null, '', id ? '#' + id : p); llega(id, a.dataset.palabras.split(',')); if (!id) scrollTo(0, 0); }
      else location.href = p + '#' + id + '~' + encodeURIComponent(a.dataset.palabras);
    });
    if (location.hash.includes('~')) { const [id, w] = location.hash.slice(1).split('~'); history.replaceState(null, '', id ? '#' + id : location.pathname); setTimeout(() => llega(id, decodeURIComponent(w).split(',').filter(Boolean))); }

    // Un enlace a un apartado plegado también lo abre
    const abre = () => { const d = location.hash && document.getElementById(location.hash.slice(1)); if (d?.tagName === 'DETAILS') { d.open = true; d.scrollIntoView({ block: 'nearest' }); } };
    addEventListener('hashchange', abre); abre();
    $$('main a[href^="#"]').forEach(a => a.addEventListener('click', () => setTimeout(abre)));

    const cierra = d => { d.classList.add('sale'); setTimeout(() => { d.classList.remove('sale'); d.close(); }, matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 200); };
    $$('dialog').forEach(d => { $('.cerrar', d).onclick = () => cierra(d);
      d.addEventListener('cancel', e => { e.preventDefault(); cierra(d); });
      d.addEventListener('click', e => { if (e.target === d) cierra(d); }); });

    const ayuda = $('#ayuda');
    $$('[data-ayuda], .abre-ayuda').forEach(a => a.addEventListener('click', e => {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault();
      $$('details', ayuda).forEach(d => d.open = d.dataset.ficha === a.dataset.ayuda);
      ayuda.showModal(); const f = $('details[open]', ayuda); if (f) { f.scrollIntoView({ block: 'nearest' }); $('summary', f).focus(); } }));

    // Galería de ideas: al abrir una, las tarjetas se recolocan a la vista
    $$('.ideas summary').forEach(s => s.addEventListener('click', e => {
      e.preventDefault();
      const d = s.parentElement;
      const cambia = () => { d.open = !d.open; if (d.open) d.scrollIntoView({ block: 'start', behavior: 'instant' }); };
      if (document.startViewTransition && !matchMedia('(prefers-reduced-motion: reduce)').matches) document.startViewTransition(cambia); else cambia();
    }));

    const visor = $('#visor');
    $$('.ampliar').forEach(b => b.onclick = () => { const o = $('img', b), i = $('img', visor); i.src = o.currentSrc || o.src; i.alt = o.alt; visor.showModal(); });
  });
})();
