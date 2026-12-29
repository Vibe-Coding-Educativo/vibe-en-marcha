paso: 3
titulo: La aplicación, en el ordenador
entrada: Para tener las aplicaciones en el ordenador, mejorarlas o crear otras nuevas. Hay que instalar un programa, pero no se utiliza la terminal.

## Trabajar con una carpeta

{{selector-escritorio}}

::: paso
### Preparar la carpeta

Se crea una carpeta nueva, por ejemplo «mi-aplicacion», y se copia dentro la aplicación que ya se tiene: el [archivo HTML](ayuda:html) creado en el chat o el contenido del ZIP descargado de la web. En esa [carpeta](ayuda:carpeta) no debe haber nada más.
:::

::: paso
### Instalar el programa

Se descarga de su página oficial y se instala como cualquier otro. La primera vez pide entrar con la cuenta.

{{descargar}}

Hay más programas de este tipo; estos son tres de los más utilizados.
:::

::: paso
### Abrir la carpeta

{{abrir-carpeta}}

{{captura:escritorio-proyecto.webp|Menú «No Project» de Antigravity con la opción «New Project» señalada|En Antigravity, «New Project» está en el menú «No Project», encima del cuadro de texto.}}

{{captura:escritorio-carpeta.webp|Ventana «Create Project» de Antigravity con el botón «Add Folder» señalado|Después, «Add Folder» permite elegir la carpeta.}}
:::

::: paso
### Pedir ideas antes de cambiar nada

Este prompt hace que la IA lea la aplicación, la explique y proponga mejoras. A partir de ahí se conversa: se elige una, se pregunta por qué la propone o se le cuenta otra idea.

{{prompt:paso-3-continuar}}

El programa pide [permiso](ayuda:permiso) antes de ejecutar algo en el ordenador; conviene leer qué quiere hacer antes de aceptar.

{{captura:escritorio-propuestas.webp|Antigravity explica cómo está organizada la aplicación y propone tres mejoras: un botón de pista, más ecuaciones y ver las piezas que se retiran|Respuesta de Antigravity a este prompt con «La balanza de las ecuaciones». Propone tres mejoras y espera a que se elija una.}}

{{captura:escritorio-mejora.webp|La aplicación de fracciones con el botón Repasar mis 3 fallos al terminar la ronda|Una de las tres mejoras que propuso Claude para la aplicación de fracciones: repasar solo los ejercicios fallados.}}
:::

::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Qué hacer ahora

La aplicación ya está en el ordenador. Ahora se puede [publicar](publicar.html), [crear otra desde cero](#nueva) o, para dejar más trabajo en manos de la IA, [ver otras opciones](#siguiente).

::: plegado Crear otra aplicación desde cero {#nueva}
Se abre una carpeta nueva y vacía, y se pega este prompt con el tema y la edad.

{{formulario:paso-4-crear}}
:::

::: plegado Trabajar sin instalar el programa {#nube}
Con una cuenta personal de Google, también gratuita, [Antigravity funciona en el navegador](https://antigravity.google/docs/remote-agents/). La IA trabaja en un ordenador de Google y sigue aunque se apague el propio. Se le pueden subir archivos o conectar un repositorio de [GitHub](github.html), que es la forma más clara de recuperar los cambios.

Es para mayores de 18 años, y las cuentas de trabajo o de centro pueden no tenerlo. No se deben subir archivos con datos del alumnado.
:::

::: plegado Volver a una versión anterior
Si se ha pedido a la IA que guarde copias, basta con decirle: «vuelve a la versión anterior al último cambio». Con [GitHub](github.html), todas las versiones quedan guardadas.
:::

::: plegado Ver el código
No hace falta para crear aplicaciones. Para verlo y seguir cada cambio, se puede abrir la misma carpeta con un editor como [Visual Studio Code](https://code.visualstudio.com/).
:::

::: plegado Si se necesita algo más {#siguiente}
Para la mayoría de las aplicaciones, esto es suficiente, sin necesidad de pasar a [la terminal](paso-4.html). La terminal interesa a quien la prefiere, trabaja en un servidor o quiere que la IA trabaje sin nadie delante: puede ponerse en marcha a una hora o desde otro programa, hacer el encargo y cerrarse. También conviene conocerla antes de [crear agentes](paso-5.html).
:::
