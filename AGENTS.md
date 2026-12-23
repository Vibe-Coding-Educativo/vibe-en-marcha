# Vibe coding en marcha: instrucciones para agentes

`CLAUDE.md` y `GEMINI.md` son enlaces a este archivo. Las decisiones están en `docs/adr`.

- **Fuentes**: textos en `contenido/<idioma>/`, prompts en `prompts/<idioma>/`, consolas, aplicaciones de escritorio, precios y órdenes de instalación en `datos/consolas.json`. `es/` e `index.html` se generan con `python3 construir.py` y no se editan a mano.
- **Hacer antes que leer**: cada paso empieza por crear una aplicación; lo demás va plegado o en la Ayuda. Lo técnico (GitHub, publicar, volver atrás) se le pide a la IA con un prompt, no se explica a mano.
- **Repetir**: casi nada sale bien a la primera. Todos los pasos terminan con el mismo fragmento, `contenido/<idioma>/comun-iterar.md`, que se inserta con `{{incluir:comun-iterar}}`; el detalle y el ejemplo real están en `buenas-practicas.md`.
- **Ideas**: están en `prompts/<idioma>/ideas.json`; cada una lleva una captura de la aplicación que salió de su prompt (`imagenes/idea-<id>.webp`). Si se cambia un prompt, se prueba otra vez y se rehace la captura.
- **Si algo falla**: los casos salen de las consultas reales del grupo; los nuevos se añaden cuando se repiten allí.
- **Orientar**: una persona nueva tiene que saber qué paso es el suyo (portada y primera línea de cada paso) y qué hacer al terminar. Los programas se citan como ejemplos, sin dar a entender que son los únicos.
- **Público universal**: ni cursos ni instituciones de un país; edades («alumnado de 11 años»).
- **Redacción**: impersonal, sin tutear; los prompts sí tutean a la IA. Se dice «prompt» y «paso» para las herramientas; «nivel», solo para el MIAE. Las siglas, desarrolladas la primera vez en cada página.
- **Datos**: ninguna orden de instalación ni precio sin comprobarlo en la web oficial, y se cambia la fecha de `comprobado`. No se prometen minutos que no se hayan cronometrado.
- **Capturas**: de pruebas reales, sin correos, nombres, cuentas ni proyectos. El pie dice qué programa es.
- **Antes de dar un cambio por bueno**: `probar-web es/<página>.html -t ambos -c` y mirar las capturas.

## Pendiente

- **Mantenimiento automático** (acordado el 23-12-2026): programa diario sin IA que vigila enlaces y páginas oficiales; revisión semanal con Claude en el NAS, con modelos según la dificultad (Haiku filtra, Sonnet corrige y traduce, Opus comprueba y repara); prueba mensual de los prompts; instalación en Windows, Mac y Linux con las máquinas de GitHub. Sin nadie delante: ninguna orden puede quedarse esperando una confirmación.
- **Vilamussol**: cuando el mantenimiento funcione en el NAS, añadir allí sus agentes como vecinos (norma del pueblo: solo sale lo que existe). Forman parte de la comunidad y cumplen sus reglas, como los demás: están en el censo, sus fallos pasan antes por el Mochuelo, participan en la vecindad y el concejo, respetan el límite de uso compartido y sus ADR salen entre las leyes. Antes de montarlos, leer el `AGENTS.md` y los ADR 0004, 0005, 0010 y 0026 de `vilamussol`.
- **Idiomas**: catalán, gallego, euskera e inglés, con los cuatro pasos terminados en castellano.
