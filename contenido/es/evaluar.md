paso: 0
titulo: Evaluar y declarar
entrada: Dos comprobaciones antes de compartir una aplicación: si es adecuada para el aula y cuánto ha intervenido la IA.

## Evaluar la aplicación con la VCER {#vcer}

La evaluación VCER (vibe coding educativo responsable) revisa diez aspectos: contenido, datos personales, funcionamiento, dependencias, accesibilidad, material ajeno, registro de decisiones, declaración del uso de IA, licencia y reutilización. La hace una IA y tarda unos minutos.

::: paso
### Abrir una conversación nueva

Es preferible utilizar una IA distinta de la que creó la aplicación, o al menos una conversación nueva. Así no da por bueno su propio trabajo.
:::

::: paso
### Adjuntar la aplicación y las instrucciones

Se adjuntan el [archivo HTML](ayuda:html) de la aplicación y el [archivo de evaluación]({{vcer-md}}). En la aplicación de escritorio o en la consola basta con abrir la carpeta del proyecto.

{{prompt:evaluar}}

{{captura:vcer-adjuntar.webp|Cuadro de ChatGPT con los dos archivos adjuntos y el prompt de evaluación|Los dos archivos y el prompt en ChatGPT, antes de enviarlo.}}
:::

::: paso
### Leer el resultado

| Resultado | Qué significa |
|---|---|
| **Recomendable** | Cumple lo esencial y se puede utilizar o publicar |
| **Mejorable** | Tiene fallos que conviene corregir antes |
| **No recomendable** | Hay errores evidentes en el contenido o envía datos del alumnado fuera del centro |

El informe termina con las tres mejoras que más subirían la puntuación. Conviene comentarlas con la IA que creó la aplicación, decidir cuáles interesan, aplicarlas de una en una y volver a evaluar.

{{captura:vcer-informe.webp|Informe con el resultado Recomendable, 15 puntos de 20 y la puntuación de cada aspecto|Comienzo del informe de ChatGPT sobre «La balanza de las ecuaciones».}}
:::

::: plegado Un ejemplo real {#ejemplo}
{{incluir:comun-vcer}}
:::

::: plegado Hasta dónde llega la evaluación
La IA puede pasar por alto errores o señalar algunos que no lo son. El contenido lo tiene que revisar una persona que conozca la materia. La rúbrica completa y su explicación están en la [página de la evaluación VCER]({{vcer}}).
:::

## Declarar el uso de IA con el MIAE {#miae}

El MIAE (Marco para la integración de la IA generativa en las tareas educativas) distingue seis niveles, según lo que aporta la IA y el papel de la persona. Sirve para explicar con claridad cómo se ha hecho la aplicación.

{{niveles}}

En vibe coding, el código lo suele escribir la IA. Por eso conviene mirar el proceso completo:

- **Nivel 5**: se ha dado un prompt, se ha revisado el resultado y se ha utilizado casi tal cual.
- **Nivel 4**: la aplicación se ha construido en un diálogo, con decisiones, pruebas y cambios en los dos sentidos.

Si las partes se han hecho de forma distinta, se declara cada una: por ejemplo, «preguntas sin IA, nivel 0; código, nivel 5».

{{declaracion}}

El texto se añade al pie de la aplicación o al lugar donde se comparte. La descripción completa, con ejemplos, está en la [web del MIAE]({{miae}}).

## Qué hacer ahora

Con la aplicación evaluada y el uso de IA declarado, ya se puede [publicar](publicar.html).
