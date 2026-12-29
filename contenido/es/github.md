paso: 0
titulo: Publicar con GitHub
entrada: Para aplicaciones creadas en el ordenador o en la terminal. GitHub guarda el proyecto, conserva todas sus versiones y lo publica como página web. No hace falta aprender a utilizarlo: se le pide a la IA y se le pregunta lo que no se entienda.

{{info:github}}

## Publicar la aplicación

::: paso
### Crear la cuenta

Es la única parte que no puede hacer la IA. La cuenta gratuita es suficiente.

[Crear una cuenta en GitHub](https://github.com/signup){.boton}
:::

::: paso
### Pedir a la IA que la publique

Se abre la consola en la carpeta del proyecto y se pega este prompt.

{{prompt:github-publicar}}
:::

::: paso
### Autorizar el acceso

La IA abre una página de GitHub, o muestra su dirección y un código, para que se autorice el acceso. La contraseña se escribe solo en la página de GitHub, nunca en la consola.

{{captura:github-codigo.webp|Página de GitHub con ocho casillas para escribir el código y el botón Continue|Página de GitHub donde se escribe el código que muestra la IA.}}
:::

::: paso
### Confirmar y abrir el enlace

Con la cuenta gratuita, el [repositorio](ayuda:repositorio) tiene que ser público para que funcione como página web, de modo que cualquiera podrá ver sus archivos. Por eso el prompt pide revisar la lista antes de confirmar.

{{captura:github-publicada.webp|GitHub Pages con el texto Your site is live at y la dirección de la página|Cuando la página está publicada, GitHub muestra su dirección en «Settings → Pages».}}
:::

## Después de publicarla

::: plegado Actualizar la página
{{prompt:github-actualizar}}
:::

::: plegado Volver a una versión anterior
{{prompt:github-volver}}
:::

::: plegado Una dirección más corta, con una organización {#organizacion}
Una página publicada en una cuenta personal tiene una dirección larga, como «maria-lopez.github.io/fracciones». Con una organización gratuita puede ser «fracciones-aula.github.io».

1. Se abre [la página para crear una organización](https://github.com/account/organizations/new?plan=free), que ya lleva elegido el plan gratuito. No hay que pagar ni dar una tarjeta.
2. Se escribe el nombre que tendrá la dirección. Tiene que estar libre en GitHub.
3. Se indica que la organización pertenece a la cuenta personal y se omite el paso de invitar a otras personas.
4. En la carpeta del proyecto, se pega este prompt con el nombre elegido.

{{captura:github-organizacion.webp|Formulario de GitHub con el nombre de la organización, el correo de contacto y a quién pertenece|Formulario de GitHub para crear la organización, con un nombre de ejemplo.}}

{{prompt:github-organizacion}}

La misma organización puede reunir varias aplicaciones: la segunda quedaría en «fracciones-aula.github.io/otra».
:::
