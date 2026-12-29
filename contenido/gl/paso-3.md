paso: 3
titulo: A aplicación, no ordenador
entrada: Para ter as aplicacións no ordenador, melloralas ou crear outras novas. Hai que instalar un programa, pero non se utiliza o terminal.

## Traballar cun cartafol

{{selector-escritorio}}

::: paso
### Preparar o cartafol

Créase un cartafol novo, por exemplo «primeira-aplicacion», e cópiase dentro a aplicación que xa se ten: o [ficheiro HTML](ayuda:html) creado no chat ou o contido do ZIP descargado da web. Nese [cartafol](ayuda:carpeta) non debe haber nada máis.
:::

::: paso
### Instalar o programa

Descárgase da súa páxina oficial e instálase como calquera outro. A primeira vez pide entrar coa conta.

{{descargar}}

Hai máis programas deste tipo; estes son tres dos máis utilizados.
:::

::: paso
### Abrir o cartafol

{{abrir-carpeta}}

{{captura:escritorio-proyecto.webp|Menú «No Project» de Antigravity coa opción «New Project» sinalada|En Antigravity, «New Project» está no menú «No Project», enriba do cadro de texto.}}

{{captura:escritorio-carpeta.webp|Xanela «Create Project» de Antigravity co botón «Add Folder» sinalado|Despois, «Add Folder» permite elixir o cartafol.}}
:::

::: paso
### Pedir ideas antes de cambiar nada

Este prompt fai que a IA lea a aplicación, a explique e propoña melloras. A partir de aí convérsase: elíxese unha, pregúntase por que a propón ou cóntaselle outra idea.

{{prompt:paso-3-continuar}}

O programa pide [permiso](ayuda:permiso) antes de executar algo no ordenador; convén ler o que quere facer antes de aceptar.

{{captura:escritorio-propuestas.webp|Antigravity explica como está organizada a aplicación e propón tres melloras: un botón de pista, máis ecuacións e ver as pezas que se retiran|Resposta de Antigravity a este prompt con «A balanza das ecuacións». Propón tres melloras e espera a que se elixa unha.}}

{{captura:escritorio-mejora.webp|A aplicación de fraccións co botón Repasar mis 3 fallos ao rematar a rolda|Unha das tres melloras que propuxo Claude para a aplicación de fraccións: repasar só os exercicios fallados.}}
:::

::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Que facer agora

A aplicación xa está no ordenador. Agora pódese [publicar](publicar.html), [crear outra desde cero](#nueva) ou, para deixar máis traballo en mans da IA, [ver outras opcións](#siguiente).

::: plegado Crear outra aplicación desde cero {#nueva}
Ábrese un cartafol novo e baleiro, e pégase este prompt co tema e a idade.

{{formulario:paso-4-crear}}
:::

::: plegado Traballar sen instalar o programa {#nube}
Cunha conta persoal de Google, tamén gratuíta, [Antigravity funciona no navegador](https://antigravity.google/docs/remote-agents/). A IA traballa nun ordenador de Google e segue aínda que se apague o propio. Pódenselle subir ficheiros ou conectar un repositorio de [GitHub](github.html), que é a forma máis clara de recuperar os cambios.

É para maiores de 18 anos, e as contas de traballo ou de centro poden non telo. Non se deben subir ficheiros con datos do alumnado.
:::

::: plegado Volver a unha versión anterior
Se se lle pediu á IA que garde copias, abonda con dicirlle: «volve á versión anterior ao último cambio». Con [GitHub](github.html), todas as versións quedan gardadas.
:::

::: plegado Ver o código
Non fai falta para crear aplicacións. Para velo e seguir cada cambio, pódese abrir o mesmo cartafol cun editor como [Visual Studio Code](https://code.visualstudio.com/).
:::

::: plegado Se se necesita algo máis {#siguiente}
Para a maioría das aplicacións, isto é suficiente, sen necesidade de pasar [ao terminal](paso-4.html). O terminal interesa a quen o prefire, traballa nun servidor ou quere que a IA traballe sen ninguén diante: pode poñerse en marcha a unha hora ou desde outro programa, facer o encargo e pecharse. Tamén convén coñecelo antes de [crear axentes](paso-5.html).
:::
