# 3. Cinco idiomas desde un solo original

Fecha: 2026-12-23 · Estado: aceptado

## Decisión

- El castellano es el original. Los textos de cada idioma están en `contenido/<idioma>/` y `prompts/<idioma>/`, y los rótulos, en `textos/<idioma>.json`, con la frase en castellano como clave. `construir.py` se detiene si falta alguno.
- Las aplicaciones de ejemplo y las capturas se quedan en castellano; los prompts se traducen, porque se copian.
- La portada general elige el idioma del navegador y, si no es ninguno de los cinco, el inglés.
- Traducción con Gemini 4 Neon y segunda revisión, frente al original, con GPT-6.2 Sol. Ninguna persona nativa la ha revisado todavía entera.
- El menú tiene diez secciones: en el móvil es una fila que se desliza, porque en varias tapaba un cuarto de la pantalla.

## Validación

65 páginas en Chromium, Firefox y WebKit, de 317 a 1620 px, sin desbordes ni errores; y las mismas marcas y enlaces en los cinco idiomas.
