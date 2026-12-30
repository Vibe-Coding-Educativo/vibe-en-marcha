# 9. Los pasos se eligen; solo el primero es para empezar

Fecha: 2026-12-23 · Estado: aceptado

## Contexto

La portada presentaba los cinco pasos como una progresión, y cada uno terminaba con «Cuándo conviene pasar al paso siguiente». La progresión es correcta, pero parecía necesaria: quien solo quiere una actividad en el chat, o rechaza la consola, podía entender que se quedaba a medias. Además, la portada repetía el menú en seis apartados y tenía más de lo necesario.

## Decisión

- **Dos grupos en «Por dónde empezar»**: «Si es la primera vez», con el chat, y «Si ya se ha probado el chat, o se busca otra cosa», con los otros cuatro. Los cinco botones dicen «Ver cómo». Hasta el 30-12-2026 ponía «La primera vez. Se empieza por aquí», «Después, solo si hace falta» y, en el botón del chat, «Empezar aquí»: parecía que obligaba a empezar por ahí, cuando solo es un consejo para quien no ha creado nada con IA (lo vio Juanjo).
- **Cada bocadillo lleva el lugar donde se trabaja** (en el chat, en una web, en el ordenador, en la terminal, con agentes) y una frase con lo que se quiere, sin dar por hecho el paso anterior. Los números siguen en los carteles del camino, en el menú y en la página de cada paso.
- **Los pasos 1 a 3 terminan con «Si se necesita algo más»**: para qué sirve cada opción y que no hace falta pasar por una para llegar a otra.
- **Los agentes van después de la terminal.** Se dice que conviene conocerla antes, no que sea obligatorio.
- **La terminal se distingue por su autonomía.** Para crear una aplicación sirve igual que el programa de escritorio, pero el sistema u otro programa pueden ponerla en marcha con un encargo, y se cierra al acabar. Se dice en la portada y en los pasos 3, 4 y 5. La portada decía al principio que servía para lo mismo, y era inexacto.
- **La portada se queda con el título, una frase que dice que la guía es viva y se actualiza con agentes, los pasos y una línea del grupo.** Se retiran la muestra de aplicaciones, que está en Ideas, los atajos y «Para cada momento», que repetía el menú. Cambia en esto el [ADR 5](0005-un-camino-con-color-y-ejemplos-a-la-vista.md).
- **Sin botones junto al título (24-12-2026).** «Crear la primera» repetía el botón del chat, y «Ver las doce ideas» no se entendía sin conocer la sección, que ya está en el menú.
- **Un solo margen en toda la web (24-12-2026).** El camino se ajustaba al alto de la pantalla y lo demás tenía un ancho fijo, así que en una pantalla grande había tres márgenes. Ahora todo comparte el ancho del camino, también en las páginas interiores, para que la cabecera no cambie de sitio al navegar. Medido en los cinco idiomas y en cinco tamaños de ventana, de 1100 a 2560 px.

## Alternativas descartadas

- Quitar los números, el camino y la palabra «paso» de toda la guía: la progresión existe y ayuda a orientarse; solo sobraba que pareciera necesaria.
- Decir que los agentes no se pueden crear con los programas de escritorio: no es cierto.

## Evidencia (23-12-2026)

- [Claude](https://code.claude.com/docs/en/desktop): los equipos de agentes están «available in the CLI, not in Desktop»; los subagentes sí funcionan en el escritorio. Las tareas locales necesitan [la aplicación abierta](https://code.claude.com/docs/en/desktop-scheduled-tasks).
- [Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents): los subagentes están en la aplicación, la consola y la extensión. Una tarea con archivos locales necesita [la aplicación en marcha](https://learn.chatgpt.com/docs/automations).
- [Antigravity](https://antigravity.google/docs/subagents): subagentes en paralelo y [tareas programadas](https://antigravity.google/docs/commands/automation) en la aplicación. No se ha encontrado si debe estar abierta.
- Las tres consolas tienen un modo que hace un encargo y termina: [`claude -p`](https://code.claude.com/docs/en/headless), [`codex exec`](https://learn.chatgpt.com/docs/non-interactive-mode) y [`agy -p`](https://antigravity.google/docs/cli/headless). Comprobado en su documentación y en la ayuda de los programas instalados. El horario lo pone el sistema operativo u otro programa.

## Riesgos y limitaciones

Sigue sin probarse una tarea programada en las tres aplicaciones de escritorio. La portada ya no enseña ninguna aplicación hecha: hay que entrar en Ideas para verlas.
