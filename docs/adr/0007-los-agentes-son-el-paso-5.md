# 7. Los agentes son el paso 5

Fecha: 2026-12-23 · Estado: aceptado

## Contexto

La guía llegaba hasta la consola y solo nombraba los agentes de pasada. Para Juanjo son «la técnica más avanzada de vibe coding», y funcionan en el ordenador de cualquiera con los programas de los pasos 3 y 4.

La primera redacción explicaba cómo se monta un agente: crear una carpeta, escribir un encargo, programarlo. No era como trabaja quien los utiliza de verdad. Al revisar cómo habían nacido los agentes reales, nadie había creado carpetas ni diseñado equipos: se había pedido un resultado, se había mirado una prueba, se había corregido y la IA había montado lo demás.

## Decisión

- Son un paso del camino, no una sección del menú, con cuatro páginas.
- **Se cuenta como una conversación**: qué se quiere, una prueba, qué no sirve y por qué, y dejarlo solo. Las carpetas, instrucciones y horarios los crea la IA; se explican después, como lo que ha quedado hecho.
- **Lo que se enseña son reglas aplicables a cualquier trabajo**, sin contar el caso particular de nadie.
- **Lo ya hecho es el modelo de lo siguiente.** Por eso la memoria expandida está en el centro de la segunda página: permite encontrar un trabajo anterior y saber por qué se hizo así.
- **El equipo crece cuando algo falla**, no se diseña el primer día. El ejemplo es la redacción del Diario de IA Educativa, con datos de su página pública.
- **Solo se cuenta lo que ha pasado**: cada ejemplo sale del diario, del mantenimiento de esta guía o de una prueba, con enlace a la decisión pública cuando existe. Nada supuesto.
- **El crédito tiene apartado propio** en la cuarta página, con las reglas que siguen los agentes reales y sin cifras de ninguna cuenta.
- El prompt de la prueba prohíbe borrar, publicar, enviar y usar datos personales.

## Evidencia (23-12-2026)

- Las aplicaciones de escritorio de Antigravity, ChatGPT y Claude tienen tareas programadas locales; Codex CLI, no. Las páginas y sus citas están en `datos/consolas.json`.
- La conversación se probó seguida en Codex, con dos materiales y dos enlaces rotos puestos a propósito. La IA propuso y esperó; creó por su cuenta la carpeta, el programa y el informe; encontró los dos enlaces; corrigió el informe y apuntó el criterio. Un segundo agente detectó, sin aviso, un enlace bueno marcado como roto.
- `agente-modelo`, `agente-fallo`, `agente-skill`, `agente-programar` y `agente-credito` se probaron en sesiones nuevas de Codex. `agente-programar`, hasta la explicación previa: no se activó ninguna tarea.
- La captura es el informe de esa conversación.
- Sin probar: los prompts en Claude y Antigravity, y las tareas programadas de las tres aplicaciones de escritorio.

## Alternativas descartadas

- Una sección «Agentes» junto a Ideas o Publicar: los dejaría como un complemento.
- Un prompt largo que cree el agente de una vez: obliga a decidir al principio lo que solo se sabe al ver la primera prueba.
- Bots y flujos con servicios externos: necesitan claves o un servidor, y no hacen falta para empezar.
