paso: 5
titulo: La IA trabaja sola
entrada: Para personas que ya utilizan un programa del [paso 3](paso-3.html) o una consola del [paso 4](paso-4.html). Crear agentes es la técnica más avanzada del vibe coding, y se le pide a la IA igual que lo demás.

{{etapas}}

## Crear el primer agente

Hasta aquí, la IA hace una tarea cuando se le pide. Un [agente](ayuda:agente) tiene un trabajo: lo empieza a su hora, lo comprueba y deja el resultado. Funciona en el propio ordenador, sin servidor ni claves.

{{info:agente}}

::: paso
### Elegir un trabajo que se repita

El primero, pequeño y fácil de comprobar. No debe utilizar datos del alumnado. En [Ideas de agentes](#ideas) hay más.
:::

::: paso
### Abrir una carpeta nueva

Se crea una carpeta para el agente, por ejemplo «mi-agente», y se copian dentro los archivos con los que va a trabajar. Después se abre con el programa de escritorio o con la consola.
:::

::: paso {#pedir}
### Pedir el agente

{{formulario:agente-crear}}

La IA pregunta lo que le falta saber. Con las respuestas escribe las instrucciones del agente y hace una primera prueba.

{{captura:agente-informe.webp|Informe del agente: dos enlaces no funcionan, el material en que está cada uno y qué hacer|Informe real de un agente creado con este prompt en Codex. Encontró los dos enlaces rotos que se habían puesto para probarlo.}}
:::

::: paso
### Comprobar el resultado

Se compara con lo que se habría hecho a mano. Si algo no está bien, se le explica y se le pide que lo corrija también en sus instrucciones, para que no vuelva a pasar.
:::

::: paso {#programar}
### Ponerle un horario

Cuando el resultado es bueno dos o tres veces seguidas, puede empezar solo.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

El ordenador tiene que estar encendido a esa hora. Las consolas no siempre tienen horario propio; en ese caso, la IA utiliza el del sistema operativo.
:::

## Qué hacer ahora

El agente ya trabaja solo. El siguiente paso es [darle memoria](agentes-memoria.html), para que aprenda de lo que se le corrige, y después [formar un equipo](agentes-equipo.html).

## Ideas de agentes {#ideas}

- **Revisar enlaces**: abre los de los materiales y avisa de los que ya no funcionan.
- **Probar aplicaciones publicadas**: las utiliza como el alumnado y describe los fallos.
- **Preparar una actividad cada semana**: la crea a partir de la programación y la deja lista para revisar.
- **Seguir las novedades de una materia**: busca en las páginas que se le indican y las resume con su enlace.
- **Mantener una colección**: ordena los recursos de una carpeta y propone qué actualizar.

Preparar el trabajo, sí; corregir o calificar al alumnado, no: exige darle sus datos y es una decisión de la persona.

::: plegado Qué diferencia hay con un chatbot o un bot
Un chatbot contesta cuando se le escribe. Un bot es un programa que responde en otro sitio, como Telegram, y puede llevar IA o no. Un agente recibe un objetivo, decide los pasos, utiliza archivos y programas, y comprueba lo que ha hecho. El programa del paso 3 o 4 ya es un agente general; aquí se le da un oficio propio.
:::
