paso: 0
titulo: Publicar amb GitHub
entrada: Per a aplicacions creades a l'ordinador o al terminal. GitHub guarda el projecte, en conserva totes les versions i el publica com a pàgina web. No cal aprendre a fer-lo servir: es demana a la IA i se li pregunta el que no s'entengui.

{{info:github}}

## Publicar l'aplicació

::: paso
### Crear el compte

És l'única part que no pot fer la IA. El compte gratuït és suficient.

[Crear un compte a GitHub](https://github.com/signup){.boton}
:::

::: paso
### Demanar a la IA que la publiqui

S'obre la consola a la carpeta del projecte i s'hi enganxa aquest prompt.

{{prompt:github-publicar}}
:::

::: paso
### Autoritzar l'accés

La IA obre una pàgina de GitHub, o en mostra l'adreça i un codi, perquè s'autoritzi l'accés. La contrasenya s'escriu només a la pàgina de GitHub, mai a la consola.

{{captura:github-codigo.webp|Pàgina de GitHub amb vuit caselles per escriure el codi i el botó Continue|Pàgina de GitHub on s'escriu el codi que mostra la IA.}}
:::

::: paso
### Confirmar i obrir l'enllaç

Amb el compte gratuït, el [repositori](ayuda:repositorio) ha de ser públic perquè funcioni com a pàgina web, de manera que qualsevol persona en podrà veure els fitxers. Per això el prompt demana revisar la llista abans de confirmar.

{{captura:github-publicada.webp|GitHub Pages amb el text Your site is live at i l'adreça de la pàgina|Quan la pàgina està publicada, GitHub en mostra l'adreça a «Settings → Pages».}}
:::

## Després de publicar-la

::: plegado Actualitzar la pàgina
{{prompt:github-actualizar}}
:::

::: plegado Tornar a una versió anterior
{{prompt:github-volver}}
:::

::: plegado Una adreça més curta, amb una organització {#organizacion}
Una pàgina publicada en un compte personal té una adreça llarga, com «maria-lopez.github.io/fraccions». Amb una organització gratuïta pot ser «fraccions-aula.github.io».

1. S'obre [la pàgina per crear una organització](https://github.com/account/organizations/new?plan=free), que ja porta triat el pla gratuït. No cal pagar ni donar una targeta.
2. S'escriu el nom que tindrà l'adreça. Ha d'estar lliure a GitHub.
3. S'indica que l'organització pertany al compte personal i s'omet el pas de convidar altres persones.
4. A la carpeta del projecte, s'enganxa aquest prompt amb el nom triat.

{{captura:github-organizacion.webp|Formulari de GitHub amb el nom de l'organització, el correu de contacte i a qui pertany|Formulari de GitHub per crear l'organització, amb un nom d'exemple.}}

{{prompt:github-organizacion}}

La mateixa organització pot reunir diverses aplicacions: la segona quedaria a «fraccions-aula.github.io/altra».
:::
