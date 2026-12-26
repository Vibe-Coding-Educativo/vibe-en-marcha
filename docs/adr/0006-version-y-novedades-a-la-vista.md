# 6. Versión y novedades a la vista

Fecha: 2026-12-23 · Estado: aceptado

## Contexto

La guía se pone al día cada semana. Juanjo pidió llevar el control de versiones, enseñarlo en un lugar visible para que se sepa si hay novedades y tener una página que las cuente desde el primer cambio de su ciclo normal.

## Decisión

- `datos/novedades.json` guarda la versión de partida (1.0) y cada versión posterior con su fecha y sus cambios, en los cinco idiomas y con la página en la que se ven.
- La versión sale en la cabecera y en el pie de todas las páginas. Cuando hay novedades, enlaza con `novedades.html`, que se genera solo entonces.
- Las cifras dicen cuánto ha cambiado (desde el 24-12-2026): la primera, la metodología; la segunda, el contenido puesto al día (enlaces, capturas, datos, instrucciones, herramientas); la tercera, el aspecto, la redacción y similares. Al subir una, las de su derecha vuelven a cero. Comprobar los datos sin cambiarlos, o cambiar una cita, no hace versión.
- **Una versión por sesión de trabajo** (Juanjo, 26-12-2026), no por cambio: ese día salieron más de veinte, porque los agentes publican cada cambio por separado. Lo que publican en un mismo día va en una sola versión, y lo que se hace a mano en una sesión, en otra. El número lo marca el cambio más importante. Lo anterior se agrupó por días: de la 1.20.1 se pasó a la 1.3.
- En las revisiones automáticas, un agente redacta las novedades, otro las comprueba y el programa calcula la versión y la escribe. Esas versiones llevan `"ia": true` y salen como «Actualización automática de la IA».

## Alternativas descartadas

- Enlazar el historial de GitHub: está en un solo idioma y habla de archivos, no de la guía.
- Usar solo la fecha: cambia también cuando se comprueba sin encontrar nada nuevo.
