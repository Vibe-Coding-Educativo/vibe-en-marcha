# Vibe coding en marcha: instrucciones para agentes

`CLAUDE.md` y `GEMINI.md` son enlaces a este archivo. Las decisiones están en `docs/adr`.

- **Fuentes**: textos en `contenido/<idioma>/`, prompts en `prompts/<idioma>/`, consolas, aplicaciones de escritorio, precios y órdenes de instalación en `datos/consolas.json`. `es/` e `index.html` se generan con `python3 construir.py` y no se editan a mano.
- **Hacer antes que leer**: cada paso empieza por crear una aplicación; lo demás va plegado o en la Ayuda. Lo técnico (GitHub, publicar, volver atrás) se le pide a la IA con un prompt, no se explica a mano.
- **Repetir**: casi nada sale bien a la primera. Todos los pasos terminan con el mismo fragmento, `contenido/<idioma>/comun-iterar.md`, que se inserta con `{{incluir:comun-iterar}}`; el detalle y el ejemplo real están en `buenas-practicas.md`.
- **Ideas**: están en `prompts/<idioma>/ideas.json`; cada una lleva una captura de la aplicación que salió de su prompt (`imagenes/idea-<id>.webp`). La aplicación está en `aplicaciones/<idioma>/<id>.html`, tal como salió del prompt; si se corrige un error, se dice en su `pie`. Si se cambia un prompt, se prueba otra vez y se rehacen la aplicación y la captura.
- **Si algo falla**: los casos salen de las consultas reales del grupo; los nuevos se añaden cuando se repiten allí.
- **Orientar**: una persona nueva tiene que saber qué paso es el suyo (portada y primera línea de cada paso) y qué hacer al terminar. Los programas se citan como ejemplos, sin dar a entender que son los únicos.
- **Público universal**: ni cursos ni instituciones de un país; edades («alumnado de 11 años»).
- **Redacción**: impersonal, sin tutear; los prompts sí tutean a la IA. Se dice «prompt» y «paso» para las herramientas; «nivel», solo para el MIAE. Las siglas, desarrolladas la primera vez en cada página.
- **Datos**: ninguna orden de instalación ni precio sin comprobarlo en la web oficial, y se cambia la fecha de `comprobado`. No se prometen minutos que no se hayan cronometrado.
- **Capturas**: de pruebas reales, sin correos, nombres, cuentas ni proyectos. El pie dice qué programa es.
- **Antes de dar un cambio por bueno**: `probar-web es/<página>.html -t ambos -c` y mirar las capturas.

## Pendiente

- **Contenidos**: evaluación con VCER y MIAE, y los sistemas más usados, con capturas.
- **Idiomas**: catalán, gallego, euskera e inglés, cuando el castellano esté terminado. Las aplicaciones de ejemplo se quedan en castellano.
- **Mantenimiento**: revisión periódica de enlaces, precios, instrucciones y prompts. Ninguna orden automática puede quedarse esperando una confirmación.

## Publicar

Mientras no esté lista, las páginas llevan `noindex` (en `marco()`, `construir.py`) y no se enlazan desde la web de Vibe Coding Educativo. Al terminar, se quita y se enlaza, con el visto bueno de Juanjo.

La web es GitHub Pages, desde la raíz de `main`: cada commit subido queda publicado. Por eso se regenera y se prueba antes de subir.
