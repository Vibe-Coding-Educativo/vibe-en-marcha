paso: 5
titulo: La IA trabaja sola
entrada: Para personas que ya trabajan con la [terminal](paso-4.html). Crear agentes es la técnica más avanzada del vibe coding, y se hace hablando con la IA, como todo lo demás.

Un agente sencillo también se puede crear con el [programa del ordenador](paso-3.html), pero en general solo trabaja mientras la aplicación está abierta. Para un equipo que funcione siempre solo es más adecuada la terminal: se pone en marcha cuando toca, hace el trabajo y se cierra.

## Pedir un trabajo que se haga solo

No hay que saber cómo se monta un [agente](ayuda:agente), ni siquiera pedirlo con ese nombre. Se cuenta qué se quiere conseguir, y la IA propone cómo hacerlo y lo prepara.

{{info:conversacion}}

Los prompts de esta página son ejemplos de lo que se puede decir, no fórmulas. Se han probado seguidos, en una misma conversación con Codex, con dos materiales que tenían dos enlaces rotos puestos a propósito.

::: paso {#pedir}
### Contar qué se quiere conseguir

Se escribe en una conversación nueva. Si el programa pide una carpeta, se elige la que contiene los materiales.

{{formulario:agente-crear}}

En la prueba, la IA contestó con una propuesta corta, tres preguntas y la advertencia de que el ordenador tenía que estar encendido. Es el momento de preguntar dudas y de cambiar lo que no convenza.
:::

::: paso
### Pedir una prueba

Cuando la propuesta convence, la IA hace el trabajo una vez.

{{prompt:agente-prueba}}

En la prueba creó por su cuenta una carpeta con un programa, sus instrucciones y un informe, y encontró los dos enlaces rotos.
:::

::: paso {#corregir}
### Decir qué no sirve, y por qué

{{formulario:agente-corregir}}

La IA puso los enlaces rotos al principio, resumió los demás en una línea y apuntó ese criterio para los informes siguientes. Se repite hasta que el resultado se pueda utilizar.

{{captura:agente-informe.webp|Informe breve: primero los dos enlaces rotos, con el material en que está cada uno, y al final el recuento|El informe de la prueba, después de la corrección.}}
:::

::: paso {#programar}
### Dejarlo funcionando solo

El horario se pone al final, cuando el trabajo ya sale bien.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

El ordenador tiene que estar encendido a esa hora. Las consolas no siempre tienen horario propio; en ese caso, la IA puede utilizar el del sistema operativo.
:::

## Qué ha creado la IA {#dentro}

Según el trabajo, la IA prepara todas o algunas de estas piezas. No es necesario tocarlas, pero conviene saber que existen.

{{info:agente}}

Siempre se le puede preguntar:

{{prompt:agente-quien}}

## Reglas para cualquier trabajo {#reglas}

- **Contar el resultado que se quiere**, y dejar que la IA proponga cómo conseguirlo.
- **Hablar antes de hacer.** Una propuesta se cambia con un mensaje.
- **Ver una prueba antes de aprobar.**
- **Corregir con el motivo**, para que sirva también la próxima vez.
- **Automatizar solo lo que ya sale bien.**
- **Partir de lo que ya se ha hecho.** [Los trabajos anteriores son el modelo](agentes-memoria.html#modelo) de los nuevos.
- **Añadir agentes cuando algo falla**, no antes. [Cada problema indica qué falta](agentes-equipo.html#crecer).
- **Controlar el crédito.** Un agente puede [gastar el que necesitan los demás](agentes-cuidados.html#credito).
- **Decidir siempre** qué se publica, qué se borra y qué datos se utilizan.

## Trabajos que ya se hacen así {#ideas}

Todos funcionan hoy en el [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html) o en esta guía, con agentes o con programas que ha escrito la IA:

- **Revisar los enlaces** de lo publicado y avisar de los que han dejado de existir.
- **Comprobar que los datos siguen siendo ciertos**, abriendo la página oficial de cada uno.
- **Leer cada documento nuevo** de una biblioteca y explicar en un artículo qué contiene.
- **Traducir** a otras lenguas lo que se publica.
- **Probar los prompts** de esta guía una vez al mes y comprobar que las aplicaciones que salen funcionan.

Corregir o calificar al alumnado queda fuera: exige darle sus datos y es una decisión de la persona.

## Qué hacer ahora

El trabajo ya se hace solo. Lo siguiente es [que aprenda de lo ya hecho](agentes-memoria.html).

::: plegado Qué diferencia hay con un chatbot o un bot
Un chatbot contesta cuando se le escribe. Un bot es un programa que responde en otro sitio, como Telegram, y puede llevar IA o no. Un agente recibe un objetivo, decide los pasos, utiliza archivos y programas, y comprueba lo que ha hecho. El programa del ordenador o la consola ya son un agente general; aquí se le encarga un trabajo propio.
:::
