# Vibe coding en marcha: instrucciones para agentes

`CLAUDE.md` y `GEMINI.md` son enlaces a este archivo. Las decisiones están en `docs/adr`.

- **Fuentes**: textos en `contenido/<idioma>/`, prompts en `prompts/<idioma>/`, consolas, aplicaciones de escritorio, precios y órdenes de instalación en `datos/consolas.json`. Las carpetas `es/`, `ca/`, `gl/`, `eu/`, `en/` e `index.html` se generan con `python3 construir.py` y no se editan a mano.
- **Idiomas**: el castellano es el original; un cambio de texto se lleva en el mismo trabajo a `ca`, `gl`, `eu` y `en` (`contenido/`, `prompts/` y `textos/<idioma>.json`, que traduce los rótulos y los textos de `datos/`; la clave es el castellano y `construir.py` avisa de lo que falta). Las aplicaciones de ejemplo y las capturas se quedan en castellano.
- **Sistemas más usados**: `datos/sistemas.json`; cada dato lleva su cita literal y su página oficial, para poder comprobar cada día que sigue allí.
- **Hacer antes que leer**: cada paso empieza por crear una aplicación; lo demás va plegado o en la Ayuda. Lo técnico (GitHub, publicar, volver atrás) se le pide a la IA, no se explica a mano.
- **El diálogo, antes que los prompts** (ADR 8): es la idea que recorre toda la guía. Un prompt abre la conversación; la aplicación se hace hablando: contar la dificultad, pedir opinión, llevar la contraria, probar y volver. Al escribir o cambiar cualquier página, el prompt se presenta como un ejemplo o un punto de partida, nunca como una fórmula, y no se añaden plantillas con huecos para pedir cambios o contar fallos: se dan frases corrientes. La conversación de `buenas-practicas.md` (`contenido/<idioma>/dialogo.md`, `{{dialogo}}`) es real; no se retoca, salvo para abreviarla con «[…]», y si se cambia es por otra real.
- **Repetir**: casi nada sale bien a la primera. Los pasos 1 a 4 terminan con el mismo fragmento, `contenido/<idioma>/comun-iterar.md`, que se inserta con `{{incluir:comun-iterar}}`; el detalle y los ejemplos reales están en `buenas-practicas.md`.
- **Ideas**: están en `prompts/<idioma>/ideas.json`; cada una lleva una captura de la aplicación que salió de su prompt (`imagenes/idea-<id>.webp`). La aplicación está en `aplicaciones/<idioma>/<id>.html`, tal como salió del prompt; si se corrige un error, se dice en su `pie`. Si se cambia un prompt, se prueba otra vez y se rehacen la aplicación y la captura.
- **Si algo falla**: los casos salen de las consultas reales del grupo; los nuevos se añaden cuando se repiten allí.
- **Orientar**: una persona nueva tiene que saber qué paso es el suyo (portada y primera línea de cada paso) y qué hacer al terminar. Los programas se citan como ejemplos, sin dar a entender que son los únicos.
- **Los pasos se eligen** (ADR 9): el 1 es para empezar; los demás, solo si hacen falta y sin pasar por todos. Ningún texto da a entender que haya que seguir el orden ni remite al «paso siguiente»: se dice para qué sirve cada opción. Para los agentes (5) conviene conocer antes la terminal (4), sin afirmar que en el escritorio sea imposible. La terminal no se presenta como igual que el programa de escritorio: su diferencia fundamental es la autonomía (se pone en marcha a una hora o desde otro programa, hace el encargo y se cierra). La portada es breve: no repite el menú.
- **Aspecto** (ADR 5): cada página, con su color y su dibujo de `recursos/dibujos/`. El camino de la portada se genera con `python3 herramientas/camino.py`; el suelo de una parada empieza donde acaba el de la anterior. En un ordenador de 1920 × 900 de ventana, la portada tiene que verse entera hasta los botones de cada paso: el ancho del camino depende del alto de la pantalla y el suelo sigue por los lados. Las infografías son HTML (`{{info:x}}`, en `construir.py`), nunca imágenes con texto. El escudo del grupo es el de su web.
- **Paso 5, agentes** (ADR 7): cuatro páginas (`paso-5` y `agentes-*`, en `ETAPAS` de `construir.py`). Se cuenta como una conversación: la persona dice qué quiere, mira una prueba, corrige con el motivo y lo deja solo; las carpetas, las instrucciones y los horarios los crea la IA. Se enseñan reglas que valgan para cualquiera, no el caso de nadie. Los trabajos anteriores son el modelo de los nuevos, y de ahí la memoria expandida. Solo se afirma lo que ha pasado en el diario, en el mantenimiento de la guía o en una prueba. Nunca se propone un agente para corregir o calificar. La redacción del diario se cuenta con lo que publica su página. Los dibujos salen de `herramientas/camino.py`.
- **Imagen para redes**: una por idioma, `recursos/redes/<idioma>.jpg`; se rehace con `node herramientas/redes.js` si cambian el título o los dibujos de la portada.
- **Menú** (`MENU` en `construir.py`): barra propia bajo el título; los pasos, con número y color, unidos como en el camino, y las secciones, botones con icono. Tiene que caber en una fila desde 1200 px en los cinco idiomas; por debajo se desliza.
- **Grupo de Telegram**: cabecera, franja final (`grupo()`) y pie de todas las páginas.
- **Público universal**: ni cursos ni instituciones de un país; edades («alumnado de 11 años»).
- **Redacción**: impersonal, sin tutear; los prompts sí tutean a la IA. Se dice «prompt» y «paso» para las herramientas; «nivel», solo para el MIAE. Las siglas, desarrolladas la primera vez en cada página.
- **Datos**: ninguna orden de instalación ni precio sin comprobarlo en la web oficial, y se cambia la fecha de `comprobado`. No se prometen minutos que no se hayan cronometrado.
- **Capturas**: de pruebas reales, sin correos, nombres, cuentas ni proyectos. El pie dice qué programa es.
- **Versión y novedades** (ADR 6): todo cambio que note quien lee la guía añade una versión al principio de `novedades`, en `datos/novedades.json`, con cada cambio en los cinco idiomas. La página de novedades empieza con el primer cambio posterior al 23-12-2026.
- **Antes de dar un cambio por bueno**: `probar-web es/<página>.html -t ambos -c` y mirar las capturas.

## Publicar

La guía está enlazada desde la portada de Vibe Coding Educativo.

La web es GitHub Pages, desde la raíz de `main`: cada commit subido queda publicado. Por eso se regenera y se prueba antes de subir.
