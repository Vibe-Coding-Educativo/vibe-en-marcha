# 7. Los agentes son el paso 5

Fecha: 2026-12-23 · Estado: aceptado

## Contexto

La guía llegaba hasta la consola y solo nombraba los agentes de pasada. Para Juanjo son «la técnica más avanzada de vibe coding», y funcionan en el ordenador de cualquiera con los programas de los pasos 3 y 4.

## Decisión

- Son un paso del camino, no una sección del menú: en los pasos 1 a 4 se pide cada cosa y en el 5 se encarga un trabajo.
- Tiene cuatro páginas, de menos a más: crear el primero, darles memoria, formar un equipo y mantenerlos en marcha.
- La memoria llega hasta Memoria expandida. El equipo se explica con la redacción del Diario de IA Educativa, con datos de su página pública.
- Los prompts prohíben por defecto usar datos personales, borrar, publicar y enviar.

## Evidencia (23-12-2026)

- Las aplicaciones de escritorio de Antigravity, ChatGPT y Claude tienen tareas programadas locales; Codex CLI, no. Las páginas y sus citas están en `datos/consolas.json`.
- `agente-crear`, probado en Codex con dos materiales y dos enlaces rotos puestos a propósito: encontró los dos y no cambió los materiales. De ahí sale la captura. Sobre ese agente, `agente-memoria` creó el archivo y sus normas, y con `agente-equipo` el revisor encontró a ciegas un número de línea cambiado a propósito. `agente-plan` propuso dos agentes y un programa, y esperó la aprobación. `agente-seguridad` avisó de que el agente hereda los servicios conectados al programa, y de ahí sale ese consejo en la página de cuidados; `agente-revisar` propuso tres cambios sin tocar nada.
- Sin probar: `agente-programar` en las tres aplicaciones de escritorio y `agente-skill`. El de Memoria expandida es el de su propia web.

## Alternativas descartadas

- Una sección «Agentes» junto a Ideas o Publicar: los dejaría como un complemento.
- Bots y flujos con servicios externos: necesitan claves o un servidor, y no hacen falta para empezar.
