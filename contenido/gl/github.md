paso: 0
titulo: Publicar con GitHub
entrada: Para aplicacións creadas no ordenador ou no terminal. GitHub garda o proxecto, conserva todas as súas versións e publícao como páxina web. Non fai falta aprender a utilizalo: pídeselle á IA e pregúntaselle o que non se entenda.

{{info:github}}

## Publicar a aplicación

::: paso
### Crear a conta

É a única parte que non pode facer a IA. A conta gratuíta é suficiente.

[Crear unha conta en GitHub](https://github.com/signup){.boton}
:::

::: paso
### Pedirlle á IA que a publique

Ábrese a consola no cartafol do proxecto e pégase este prompt.

{{prompt:github-publicar}}
:::

::: paso
### Autorizar o acceso

A IA abre unha páxina de GitHub, ou mostra o seu enderezo e un código, para que se autorice o acceso. O contrasinal escríbese só na páxina de GitHub, nunca na consola.

{{captura:github-codigo.webp|Páxina de GitHub con oito casas para escribir o código e o botón Continue|Páxina de GitHub onde se escribe o código que mostra a IA.}}
:::

::: paso
### Confirmar e abrir a ligazón

Coa conta gratuíta, o [repositorio](ayuda:repositorio) ten que ser público para que funcione como páxina web, de xeito que calquera poderá ver os seus ficheiros. Por iso o prompt pide revisar a lista antes de confirmar.

{{captura:github-publicada.webp|GitHub Pages co texto Your site is live at e o enderezo da páxina|Cando a páxina está publicada, GitHub mostra o seu enderezo en «Settings → Pages».}}
:::

## Despois de publicala

::: plegado Actualizar a páxina
{{prompt:github-actualizar}}
:::

::: plegado Volver a unha versión anterior
{{prompt:github-volver}}
:::

::: plegado Un enderezo máis curto, cunha organización {#organizacion}
Unha páxina publicada nunha conta persoal ten un enderezo longo, como «maria-lopez.github.io/fraccions». Cunha organización gratuíta pode ser «fraccions-aula.github.io».

1. Ábrese [a páxina para crear unha organización](https://github.com/account/organizations/new?plan=free), que xa leva elixido o plan gratuíto. Non hai que pagar nin dar unha tarxeta.
2. Escríbese o nome que terá o enderezo. Ten que estar libre en GitHub.
3. Indícase que a organización pertence á conta persoal e omítese o paso de convidar outras persoas.
4. No cartafol do proxecto, pégase este prompt co nome elixido.

{{captura:github-organizacion.webp|Formulario de GitHub co nome da organización, o correo de contacto e a quen pertence|Formulario de GitHub para crear a organización, cun nome de exemplo.}}

{{prompt:github-organizacion}}

A mesma organización pode reunir varias aplicacións: a segunda quedaría en «fraccions-aula.github.io/outra».
:::
