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
    $('.tema').onclick = () => { const t = (raiz.dataset.theme || sis()) === 'dark' ? 'light' : 'dark'; raiz.dataset.theme = t; try { sessionStorage.setItem('tema', t + '|' + sis()); } catch (_) {} };

    // Tema y edad: completan el prompt mientras se escriben
    $$('input[data-para]').forEach(i => i.addEventListener('input', () =>
      $$(`mark[data-campo="${i.dataset.para}"]`).forEach(m => m.textContent = i.value.trim() || '…')));

    // Declaración del MIAE: el nivel elegido entra en la frase
    const niv = $('select[data-nivel]');
    if (niv) niv.onchange = () => { const m = $('mark[data-campo=nivel]'); m.textContent = m.dataset.plantilla.replace('{n}', niv.value).replace('{nombre}', niv.selectedOptions[0].dataset.nombre); };
    const nav = $('nav .ancho'), aqui = nav && $('[aria-current]', nav);
    if (nav) {
      if (aqui) { const n = nav.getBoundingClientRect(), a = aqui.getBoundingClientRect(); if (a.right > n.right - 40) nav.scrollLeft = a.left - n.left - (n.width - a.width) / 2; }
      const fin = () => nav.classList.toggle('fin', nav.scrollLeft + nav.clientWidth >= nav.scrollWidth - 4);
      nav.addEventListener('scroll', fin, { passive: true }); addEventListener('resize', fin); fin();
    }
    const idi = $('.idiomas');
    if (idi) { document.addEventListener('click', e => { if (!idi.contains(e.target)) idi.open = false; }); idi.addEventListener('keydown', e => { if (e.key === 'Escape') { idi.open = false; $('summary', idi).focus(); } }); }

    $$('.copiar').forEach(b => b.onclick = async () => {
      const p = $('.texto', b.parentElement), r = $('span', b), antes = b.dataset.rotulo ||= r.textContent;
      try { await navigator.clipboard.writeText(p.textContent); }
      catch (_) { const s = getSelection(), g = document.createRange(); g.selectNodeContents(p); s.removeAllRanges(); s.addRange(g); if (!document.execCommand('copy')) return; }
      r.textContent = document.body.dataset.copiado; b.classList.add('hecho');
      clearTimeout(b.t); b.t = setTimeout(() => { r.textContent = antes; b.classList.remove('hecho'); }, 2000);
    });

    // Ordenador y consola: se muestra solo lo que corresponde a la elección
    if ($('.selectores')) {
      const ua = navigator.userAgent, s = /Windows/.test(ua) ? 'windows' : /Mac/.test(ua) ? 'mac' : /Linux/.test(ua) && !/Android/.test(ua) ? 'linux' : 'windows';
      const is = $(`input[name=sistema][value=${s}]`); if (is) is.checked = true;
      const pinta = () => { const v = { sistema: $('input[name=sistema]:checked')?.value, consola: $('input[name=consola]:checked').value };
        $$('main [data-sistema], main [data-consola]').forEach(x => x.hidden = ['sistema', 'consola'].some(k => x.dataset[k] && x.dataset[k] !== v[k])); };
      $$('.selectores input').forEach(i => i.onchange = pinta); pinta();
    }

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

    // Portada: cada miniatura cambia el prompt y la aplicación que salió de él
    const mu = $('.muestra');
    if (mu) $$('.minis button', mu).forEach(b => b.onclick = () => {
      $$('.minis button', mu).forEach(x => x.setAttribute('aria-pressed', x === b)); mu.classList.add('cambia');
      setTimeout(() => { const g = $('.obra img', mu); $('.globo', mu).textContent = b.dataset.prompt; $('.obra', mu).href = b.dataset.app; g.src = $('img', b).src; g.alt = b.title; mu.classList.remove('cambia'); }, 220);
    });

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
