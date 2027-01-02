paso: 1
titulo: Una página en el chat
entrada: Para empezar desde cero. Solo hace falta un navegador y una cuenta en un chat de IA.

{{info:camino}}

## Crear el primer recurso {#crear-la-primera-aplicacion}

El recurso será una aplicación: una página interactiva que se abre en el navegador.

::: paso
### Preparar el prompt

Para empezar basta con indicar el tema y la edad: el resto del [prompt](ayuda:prompt) ya está escrito. No es una fórmula, y también se puede contar la idea con palabras propias. Si no se sabe qué crear, hay [ideas para empezar](ideas.html).

{{formulario:paso-1-crear}}
:::

::: paso
### Pegarlo en un chatbot

Sirve cualquier chatbot que pueda crear páginas web, también con una cuenta gratuita. Estos son algunos de los más conocidos:

{{chatbots}}

Hay muchos más, como Qwen, DeepSeek, Copilot o Mistral. Para elegir, se pueden consultar las características de cada uno en la [comparativa de chatbots gratuitos](https://jjdeharo.github.io/comparativa-chatbots/).

{{captura:chat-prompt.webp|El prompt escrito en el cuadro de ChatGPT|El prompt en ChatGPT, antes de enviarlo.}}
:::

::: paso
### Probar la aplicación

Según el chatbot, la aplicación se abre junto a la conversación o se descarga como [archivo HTML](ayuda:html), que se abre con doble clic. A veces el chat enseña solo una imagen de muestra, como en este ejemplo, y la aplicación está en el botón de descarga.

Conviene responder bien y mal a varias preguntas para ver cómo reacciona. Si no se abre o no aparece el archivo, hay ayuda [un poco más abajo](#no-abre).

{{captura:chat-resultado.webp|Respuesta de ChatGPT con una muestra de la actividad y el botón Descargar página HTML|Respuesta de ChatGPT a ese prompt. La aplicación se obtiene con «Descargar página HTML».}}
:::


::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Si la aplicación no se abre {#no-abre}

::: plegado La IA ha dado código y no un archivo {#codigo}
Se le pide el archivo con este prompt:

{{prompt:rescate}}

Si el chat no puede crear archivos, se copia todo el código, se pega en un editor de texto sencillo, como el Bloc de notas, y se guarda con un nombre acabado en .html, por ejemplo «fracciones.html». En Mac, TextEdit debe estar en modo de texto sin formato. También se puede probar con otro chatbot.
:::

::: plegado No aparece ningún botón para descargar {#descarga}
Si la aplicación se ve junto a la conversación, es una vista previa y ya se puede probar. Para guardarla, se busca una flecha hacia abajo o un menú junto a ella. Si no hay ninguno, sirve el prompt del apartado anterior.

{{captura:chat-descargar.webp|Menú de Claude con las opciones Descargar como HTML y Guardar como artefacto|En Claude, la flecha junto a «Copiar» permite descargar el archivo.}}
:::

::: plegado El archivo no se encuentra o no se sabe abrir {#abrir}
- **En el ordenador** suele quedar en la carpeta «Descargas» y se abre con doble clic. Si se abre con otro programa, se pulsa con el botón derecho y se elige abrirlo con el navegador.
- **En Android** está en la aplicación de archivos, en «Descargas», y se abre con el navegador.
- **En iPhone y iPad**, la vista previa de «Archivos» puede mostrar la página sin que funcionen los botones. Es más seguro abrirla con un enlace, como al [compartirla](#compartir).

Si se ve el código en lugar de la aplicación, la solución está en [Si algo falla](si-algo-falla.html).
:::

## Qué hacer ahora

Cuando la aplicación esté bien, se puede [compartir con el alumnado](#compartir) o, si se queda corta, [ver otras opciones](#siguiente).

::: plegado Comprobar que el contenido es correcto
La IA puede equivocarse en una respuesta o en una explicación. Este prompt le pide una revisión, que no sustituye a la del docente.

{{prompt:revisar}}
:::

::: plegado Compartirla con el alumnado {#compartir}
Se comparte la aplicación, no la dirección que se ve arriba en el navegador mientras se conversa. Lo más seguro es descargar el [archivo HTML](ayuda:html) y, antes de subirlo a ningún sitio, [revisar qué datos pide](publicar.html#privacidad). Después se elige según el caso:

- **Con aula virtual**: se sube el archivo a [Moodle](publicar.html#moodle) o a [Classroom](publicar.html#classroom).
- **Sin aula virtual**: se cambia el nombre del archivo a «index.html», se arrastra a [Netlify Drop](publicar.html#netlify), entrando con una cuenta, y se obtiene un enlace.
- **Para una prueba rápida**: sirve el botón de compartir del chatbot, si da un enlace. Puede pedir una cuenta. Con una cuenta de centro puede estar desactivado: en Gemini, [lo decide quien administra las cuentas](https://support.google.com/gemini/answer/13743730?hl=es).

En Claude, por ejemplo, con un plan de pago se guarda como artefacto, se pulsa «Compartir» y se cambia «Solo tú» por «Cualquier persona con el enlace». Con la cuenta gratuita, ese enlace no se ofrece para una aplicación, solo para documentos, presentaciones y hojas de cálculo.

{{captura:chat-compartir.webp|Ventana de compartir de Claude con las opciones Solo personas invitadas y Cualquier persona con el enlace|Compartir en Claude. Con la primera opción, el enlace no se abre fuera de la propia cuenta.}}

Antes de dar el enlace, se abre en una [ventana privada](publicar.html#probar-el-enlace-antes-de-darlo): así se ve lo mismo que verá el alumnado. Antes de difundirla conviene consultar las recomendaciones de [Vibe coding responsable](https://vibe-coding-educativo.github.io/vibe-responsable/es/guia.html).
:::

::: plegado Si se necesita algo más {#siguiente}
Para muchas actividades, el chat es suficiente. Para varias pantallas sin instalar nada, [una web para crear](paso-2.html). Para tener los archivos en el ordenador, o si la IA empieza a estropear unas partes al cambiar otras, [un programa en el ordenador](paso-3.html) o, si se prefiere, [la terminal](paso-4.html). No hace falta pasar por uno para llegar a otro.
:::
