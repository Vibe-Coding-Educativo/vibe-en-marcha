paso: 1
titulo: A single page in a chat
entrada: For starting from scratch. All that is needed is a browser and an AI chat account.

{{info:camino}}

## Create the first app

::: paso
### Prepare the prompt

Only the topic and age need to be entered. The rest of the [prompt](ayuda:prompt) is already written. For anyone unsure what to build, there are [starter ideas](ideas.html).

{{formulario:paso-1-crear}}
:::

::: paso
### Paste it into a chatbot

Any chatbot able to generate web pages will work, even on a free account. Here are some of the best-known options:

{{chatbots}}

There are many others, such as Qwen, DeepSeek, Copilot or Mistral. Their features can be compared in the [free chatbots comparison](https://jjdeharo.github.io/comparativa-chatbots/).

{{captura:chat-prompt.webp|The prompt typed into ChatGPT’s input box|The prompt in ChatGPT, before sending it.}}
:::

::: paso
### Test the app

Depending on the chatbot, the app opens alongside the conversation or downloads as an [HTML file](ayuda:html), which opens with a double click. Sometimes the chat shows only a preview image, as in this example, and the app itself is available via the download button.

It helps to give a mix of correct and incorrect answers to see how the app responds.

{{captura:chat-resultado.webp|ChatGPT response showing a preview of the activity and the Descargar página HTML button|ChatGPT’s response to that prompt. The app is downloaded with “Descargar página HTML”.}}
:::


::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## What to do next

Once the app works well, the options are to [share it with students](#compartir) or, if it feels too limited, [move on to the next step](#siguiente).

::: plegado Check that the content is accurate
AI can get an answer or an explanation wrong. This prompt asks it to review the content, though it does not replace a teacher’s check.

{{prompt:revisar}}
:::

::: plegado Fix a bug
It works best to describe one bug at a time, along with what was expected to happen.

{{prompt:fallo}}
:::

::: plegado Share it with students {#compartir}
The chatbot’s share button gives a link. To avoid relying on that platform, the [HTML file](ayuda:html) can be downloaded and published elsewhere, as explained under [where to publish it](publicar.html). Before sharing it widely, it is worth checking the recommendations in [Responsible Vibe Coding](https://vibe-coding-educativo.github.io/vibe-responsable/en/guia.html).

In Claude, for example, the app is saved as an artifact, then “Compartir” (Share) is pressed and “Solo tú” (Only you) is changed to “Cualquier persona con el enlace” (Anyone with the link).

{{captura:chat-compartir.webp|Claude share window, in Spanish, with the options for invited people only and for anyone with the link|Sharing in Claude, with the interface in Spanish. With the first option, the link does not open outside the author's own account.}}
:::

::: plegado When to move on to the next step {#siguiente}
A chat is enough for a single-page activity. For a multi-screen app, [step 2](paso-2.html) is more convenient. If it grows large, or the AI starts breaking one part when changing another, it is better to have it work with files on the computer, as in [step 3](paso-3.html).
:::
