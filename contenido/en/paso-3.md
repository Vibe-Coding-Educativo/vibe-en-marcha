paso: 3
titulo: An app on the computer
entrada: For keeping apps on the computer, improving them or creating new ones. A program needs to be installed, but the terminal is not used.

## Work with a folder

{{selector-escritorio}}

::: paso
### Prepare the folder

The existing app goes into a new folder, for example “my-app”: the [HTML file](ayuda:html) created in the chat or the contents of the ZIP downloaded from the website. There should be nothing else in that [folder](ayuda:carpeta).
:::

::: paso
### Install the program

The program is downloaded from its official website and installed in the usual way. The first time it opens, it asks for sign-in.

{{descargar}}

There are other programs of this kind; these are three of the most widely used.
:::

::: paso
### Open the folder

{{abrir-carpeta}}

{{captura:escritorio-proyecto.webp|Antigravity’s “No Project” menu with the “New Project” option highlighted|In Antigravity, “New Project” is in the “No Project” menu, above the text box.}}

{{captura:escritorio-carpeta.webp|Antigravity’s “Create Project” window with the “Add Folder” button highlighted|Next, “Add Folder” is used to choose the folder.}}
:::

::: paso
### Ask for ideas before changing anything

This prompt asks the AI to read the app, explain it and suggest improvements. From there it becomes a conversation: choosing one, asking why it was suggested or proposing a different idea.

{{prompt:paso-3-continuar}}

The program asks for [permission](ayuda:permiso) before running anything on the computer; it is worth reading what it wants to do before granting permission.

{{captura:escritorio-propuestas.webp|Antigravity explains how the app is organised and suggests three improvements: a hint button, more equations and showing the removed pieces|Antigravity’s response to this prompt with “The Equation Balance”. It suggests three improvements and waits for a choice.}}

{{captura:escritorio-mejora.webp|The fractions app with the Repasar mis 3 fallos button at the end of the round|One of the three improvements Claude suggested for the fractions app: reviewing only the exercises answered incorrectly.}}
:::

::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## What to do next

The app is now on the computer. The options are to [publish it](publicar.html), [create another one from scratch](#nueva) or, to let the AI handle more of the work, [see other options](#siguiente).

::: plegado Create another app from scratch {#nueva}
The prompt is completed with the topic and age, then pasted into the AI tool after a new, empty folder has been opened.

{{formulario:paso-4-crear}}
:::

::: plegado Work without installing the program {#nube}
With a personal Google account, including a free one, [Antigravity works in the browser](https://antigravity.google/docs/remote-agents/). The AI works on a Google computer and carries on even when the user’s own is switched off. Files can be uploaded, or a [GitHub](github.html) repository can be connected, which is the clearest way to get the changes back.

It is for people aged 18 or over, and work or school accounts may not include it. Files with student data must not be uploaded.
:::

::: plegado Go back to a previous version
If the AI was asked to keep copies, a request such as “go back to the version before the last change” is enough. With [GitHub](github.html), every version is saved.
:::

::: plegado View the code
This is not necessary to create apps. To inspect the code and follow every change, the same folder can be opened in an editor such as [Visual Studio Code](https://code.visualstudio.com/).
:::

::: plegado If something more is needed {#siguiente}
For most apps, this is enough, with no need to move on to [the terminal](paso-4.html). The terminal suits anyone who prefers it, works on a server or wants the AI to work with nobody present: it can be started at a set time or by another program, do the job and close. It is also worth getting familiar with the terminal before [creating agents](paso-5.html).
:::
