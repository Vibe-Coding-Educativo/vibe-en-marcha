paso: 0
titulo: Publish with GitHub
entrada: For apps created on the computer or in the terminal. GitHub stores the project, keeps every version and publishes it as a web page. The AI can handle this without anyone having to learn how to use GitHub, and can explain anything that is unclear.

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

{{captura:github-codigo.webp|GitHub page with eight boxes for the code and the Continue button|GitHub page for entering the code shown by the AI.}}
:::

::: paso
### Confirm and open the link

On a free account, the [repository](ayuda:repositorio) must be public for GitHub Pages to publish it, so anyone can view its files. That is why the prompt asks for the file list to be reviewed before publication is confirmed.

{{captura:github-publicada.webp|GitHub Pages with the text Your site is live at and the page address|Once the page is published, GitHub shows its address in “Settings → Pages”.}}
:::

## After publishing

::: plegado Update the page
{{prompt:github-actualizar}}
:::

::: plegado Go back to a previous version
{{prompt:github-volver}}
:::

::: plegado A shorter address, with an organization {#organizacion}
A page published from a personal account has a long address, such as “maria-lopez.github.io/fractions”. With a free organization it can be “fractions-class.github.io”.

1. Open [the page for creating an organization](https://github.com/account/organizations/new?plan=free), where the free plan is already selected. There is nothing to pay and no card is needed.
2. Enter the name the address will have. It must be available on GitHub.
3. Indicate that the organization belongs to the personal account and skip the step for inviting other people.
4. In the project folder, paste this prompt with the chosen name.

{{captura:github-organizacion.webp|GitHub form with the organisation name, the contact email and who it belongs to|GitHub form for creating the organisation, with a sample name.}}

{{prompt:github-organizacion}}

The same organization can hold several apps: the second would be at “fractions-class.github.io/another”.
:::
