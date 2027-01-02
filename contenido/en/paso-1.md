paso: 1
titulo: A single page in a chat
entrada: For starting from scratch. All that is needed is a browser and an AI chat account.

{{info:camino}}

## Create the first resource {#crear-la-primera-aplicacion}

The resource will be an app: an interactive page that opens in the browser.

::: paso
### Prepare the prompt

To get started, only the topic and age need to be entered: the rest of the [prompt](ayuda:prompt) is already written. It is not a formula, and the idea can also be explained in one's own words. For anyone unsure what to build, there are [starter ideas](ideas.html).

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

It helps to give a mix of correct and incorrect answers to see how the app responds. If the app does not open or no file appears, there is help [a little further down](#no-abre).

{{captura:chat-resultado.webp|ChatGPT response showing a preview of the activity and the Descargar página HTML button|ChatGPT’s response to that prompt. The app is downloaded with “Descargar página HTML”.}}
:::


::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## If the app does not open {#no-abre}

::: plegado The AI has given code instead of a file {#codigo}
This prompt asks for the file:

{{prompt:rescate}}

If the chat cannot create files, all the code can be copied, pasted into a simple text editor such as Notepad, and saved with a name ending in .html, for example “fractions.html”. On a Mac, TextEdit must be in plain text mode. Another chatbot may also work.
:::

::: plegado There is no download button {#descarga}
If the app appears next to the conversation, it is a preview and can already be tested. To save it, there is usually a downward arrow or a menu beside it. If there is none, the prompt in the previous section will help.

{{captura:chat-descargar.webp|Claude menu, in Spanish, with the options Descargar como HTML and Guardar como artefacto|In Claude, the arrow next to “Copiar” (Copy) downloads the file.}}
:::

::: plegado The file cannot be found, or it is unclear how to open it {#abrir}
- **On a computer**, it is usually in the “Downloads” folder and opens with a double click. If another program opens it, a right click gives the option of opening it with the browser.
- **On Android**, it is in the files app, under “Downloads”, and opens with the browser.
- **On iPhone and iPad**, the preview in “Files” may show the page without its buttons working. A link is more reliable, as when [sharing it](#compartir).

If the code appears instead of the app, the solution is in [If something goes wrong](si-algo-falla.html).
:::

## What to do next

Once the app works well, the options are to [share it with students](#compartir) or, if it feels too limited, [see other options](#siguiente).

::: plegado Check that the content is accurate
AI can get an answer or an explanation wrong. This prompt asks it to review the content, though it does not replace a teacher’s check.

{{prompt:revisar}}
:::

::: plegado Share it with students {#compartir}
What gets shared is the app, not the address shown at the top of the browser during the conversation. The safest way is to download the [HTML file](ayuda:html) and, before uploading it anywhere, [check what data it asks for](publicar.html#privacidad). Then the choice depends on the case:

- **With a virtual classroom**: the file is uploaded to [Moodle](publicar.html#moodle) or [Classroom](publicar.html#classroom).
- **Without a virtual classroom**: the file is renamed “index.html” and dragged to [Netlify Drop](publicar.html#netlify), signed in with an account, which gives a link.
- **For a quick test**: the chatbot's share button will do, if it gives a link. It may ask for an account. With a school account it may be turned off: in Gemini, [whoever administers the accounts decides](https://support.google.com/gemini/answer/13743730?hl=en).

In Claude, for example, on a paid plan the app is saved as an artifact, then “Compartir” (Share) is pressed and “Solo tú” (Only you) is changed to “Cualquier persona con el enlace” (Anyone with the link). With a free account, that link is not offered for an app, only for documents, presentations and spreadsheets.

{{captura:chat-compartir.webp|Claude share window, in Spanish, with the options for invited people only and for anyone with the link|Sharing in Claude, with the interface in Spanish. With the first option, the link does not open outside the author's own account.}}

Before handing out the link, it is opened in a [private window](publicar.html#probar-el-enlace-antes-de-darlo): this shows what students will see. Before sharing it widely, it is worth checking the recommendations in [Responsible Vibe Coding](https://vibe-coding-educativo.github.io/vibe-responsable/en/guia.html).
:::

::: plegado If something more is needed {#siguiente}
For many activities, a chat is enough. For several screens with nothing to install, there are [websites for creating](paso-2.html). To keep the files on the computer, or if the AI starts breaking one part when changing another, there are [programs for the computer](paso-3.html) or, for those who prefer it, [the terminal](paso-4.html). There is no need to go through one to reach another.
:::
