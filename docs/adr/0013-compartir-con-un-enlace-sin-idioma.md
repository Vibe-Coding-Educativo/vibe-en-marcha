# 13. Compartir cada página, con un enlace sin idioma

Fecha: 2026-12-31 · Estado: aceptado

## Contexto

Juan José de Haro pidió botones para compartir los artículos. En otras webs suyas ya había fijado dos criterios: copiar el enlace es un botón directo, no una opción de un menú, y el enlace va sin idioma, para que cada persona lo abra en el suyo.

## Decisión

- Bajo el título de cada página, menos la portada, «Copiar enlace». Donde el navegador sabe compartir (`navigator.share`, sobre todo en el móvil), también «Enviar», que abre el menú del dispositivo.
- El enlace es `…/vibe-en-marcha/<página>.html`. `construir.py` genera ese archivo en la raíz: elige el idioma igual que la portada general (el del navegador y, si no es ninguno de los cinco, el inglés) y conserva el apartado (`#clave`).
- Sin botones de redes concretas ni código de otras webs: no se recoge nada de quien comparte.

## Consecuencias

- La tarjeta que se ve en redes y mensajería sale en castellano, porque quien la prepara no tiene idioma.
- Hay un archivo por página en la raíz, también para las que se retiraron, y el mantenimiento automático tiene que admitirlos.
- Quien lee en un idioma distinto del de su navegador comparte un enlace que, abierto por esa misma persona, sale en el del navegador.
