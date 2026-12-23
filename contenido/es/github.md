paso: 0
titulo: Publicar con GitHub
entrada: Para aplicaciones creadas en los pasos 3 y 4. GitHub guarda el proyecto, conserva todas sus versiones y lo publica como página web. No hace falta aprender a utilizarlo: se le pide a la IA.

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
:::

::: paso
### Confirmar y abrir el enlace

Con la cuenta gratuita, el [repositorio](ayuda:repositorio) tiene que ser público para que funcione como página web, de modo que cualquiera podrá ver sus archivos. Por eso el prompt pide revisar la lista antes de confirmar.
:::

## Después de publicarla

::: plegado Actualizar la página
{{prompt:github-actualizar}}
:::

::: plegado Volver a una versión anterior
{{prompt:github-volver}}
:::
