# 6. Versión y novedades a la vista

Fecha: 2026-12-23 · Estado: aceptado

## Contexto

La guía se pone al día cada semana. Juanjo pidió llevar el control de versiones, enseñarlo en un lugar visible para que se sepa si hay novedades y tener una página que las cuente desde el primer cambio de su ciclo normal.

## Decisión

- `datos/novedades.json` guarda la versión de partida (1.0) y cada versión posterior con su fecha y sus cambios, en los cinco idiomas y con la página en la que se ven.
- La versión sale en la cabecera y en el pie de todas las páginas. Cuando hay novedades, enlaza con `novedades.html`, que se genera solo entonces.
- Cada publicación con cambios que nota quien lee la guía suma uno al segundo número. El primero cambia si se reorganiza la guía. Comprobar los datos sin cambiarlos, o cambiar una cita, no hace versión.
- En las revisiones automáticas, un agente redacta las novedades, otro las comprueba y el programa calcula la versión y la escribe.

## Alternativas descartadas

- Enlazar el historial de GitHub: está en un solo idioma y habla de archivos, no de la guía.
- Usar solo la fecha: cambia también cuando se comprueba sin encontrar nada nuevo.
