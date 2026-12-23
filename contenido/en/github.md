paso: 0
titulo: Publish with GitHub
entrada: For apps created in steps 3 and 4. GitHub stores the project, keeps every version and publishes it as a web page. The AI can handle this without anyone having to learn how to use GitHub.

{{info:github}}

## Publish the app

::: paso
### Create an account

This is the only part the AI cannot do. A free account is enough.

[Create a GitHub account](https://github.com/signup){.boton}
:::

::: paso
### Ask the AI to publish it

This prompt is pasted into the console after opening it in the project folder.

{{prompt:github-publicar}}
:::

::: paso
### Authorise access

The AI opens a GitHub page, or shows its address and a code, to authorise access. The password should only be entered on the GitHub website, never in the console.
:::

::: paso
### Confirm and open the link

On a free account, the [repository](ayuda:repositorio) must be public for GitHub Pages to publish it, so anyone can view its files. That is why the prompt asks for the file list to be reviewed before publication is confirmed.
:::

## After publishing

::: plegado Update the page
{{prompt:github-actualizar}}
:::

::: plegado Go back to a previous version
{{prompt:github-volver}}
:::
