# 8. El diálogo, antes que los prompts

Fecha: 2026-12-23 · Estado: aceptado

## Contexto

La guía daba un prompt para casi todo, también para pedir un cambio («Cambia solo esto: [el cambio]») o contar un fallo. Quien la seguía podía entender que hacer una aplicación consiste en copiar el texto adecuado. No es así: el prompt da una primera versión, y lo que la hace útil es la conversación con la IA. Solo el paso 5 lo contaba de ese modo.

## Decisión

- Es una idea transversal, no un apartado: la portada, los cinco pasos, las ideas, la evaluación, los fallos y la Ayuda presentan el prompt como punto de partida.
- Se conservan los prompts que permiten empezar en pocos minutos ([ADR 1](0001-hacer-antes-que-leer.md)) y los de tareas técnicas, como publicar en GitHub.
- Se retiran las plantillas con huecos para pedir un cambio y para contar un fallo. En su lugar hay frases corrientes que muestran qué se puede decir.
- «Buenas prácticas» empieza por una conversación real y por lo que la hizo avanzar. La aplicación que salió se puede abrir.

## Evidencia (23-12-2026)

La conversación se hizo con Claude Sonnet en Claude Code, en una carpeta vacía y sin instrucciones personales, en tres turnos. La parte docente la escribió la IA que prepara la guía, sin utilizar sus prompts. La primera versión se probó en el navegador antes del tercer mensaje: el tapón aparecía como una botella, y tres de los cuatro objetos que flotaban eran más grandes que casi todos los que se hundían. La versión final se recorrió entera en Chromium y se abrió sin errores en Chromium, Firefox y WebKit, en ordenador, móvil y tableta. Se publica tal como salió, con el pie de autoría y licencia.

## Riesgos y limitaciones

Es una sola conversación, con una IA. No se ha comprobado con docentes que empiezan si las frases de ejemplo bastan sin plantilla.
