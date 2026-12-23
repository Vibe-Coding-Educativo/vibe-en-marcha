paso: 0
titulo: Evaluate and declare
entrada: Two checks before sharing an app: whether it is suitable for the classroom and how much the AI contributed.

## Evaluate the app with VCER {#vcer}

The VCER evaluation (responsible educational vibe coding) reviews ten aspects: content, personal data, functionality, dependencies, accessibility, third-party material, decision log, AI-use declaration, licence and reuse. An AI carries it out in a few minutes.

::: paso
### Open a new conversation

It is better to use a different AI from the one that built the app, or at least a fresh conversation. That way it does not simply approve its own work.
:::

::: paso
### Attach the app and the instructions

The app’s [HTML file](ayuda:html) and the [evaluation file]({{vcer-md}}) are attached. In a desktop app or console, opening the project folder is enough.

{{prompt:evaluar}}

{{captura:vcer-adjuntar.webp|ChatGPT box with the two attached files and the evaluation prompt|The two files and the prompt in ChatGPT, before sending.}}
:::

::: paso
### Read the result

| Result | What it means |
|---|---|
| **Recommended** | Meets the essentials and can be used or published |
| **Needs improvement** | Has issues worth fixing first |
| **Not recommended** | Contains clear content errors or sends student data outside the school |

The report ends with the three improvements that would raise the score most. It helps to discuss them with the AI that created the app, decide which are worthwhile, apply them one at a time and evaluate again.

{{captura:vcer-informe.webp|Report with the result Recomendable, 15 points out of 20 and the score for each aspect|Beginning of the ChatGPT report on “La balanza de las ecuaciones”.}}
:::

::: plegado A real example {#ejemplo}
{{incluir:comun-vcer}}
:::

::: plegado How far the evaluation goes
AI can miss mistakes or flag things that are not actually wrong. The content still needs to be checked by someone who knows the subject. The full rubric and its explanation are on the [VCER evaluation page]({{vcer}}).
:::

## Declare AI use with MIAE {#miae}

MIAE (Framework for the Integration of Generative AI in Educational Tasks) defines six levels according to what the AI contributes and the human’s role. It helps explain clearly how the app was made.

{{niveles}}

In vibe coding, the AI usually writes the code. It is therefore best to look at the process as a whole:

- **Level 5**: a prompt was given, the output was checked and it was used almost as generated.
- **Level 4**: the app was built through dialogue, with decisions, testing and back-and-forth changes.

If different parts were made in different ways, each is declared separately: for example, “questions without AI, level 0; code, level 5”.

{{declaracion}}

The text is added to the app’s footer or wherever the app is shared. The full description, with examples, is on the [MIAE website]({{miae}}).

## What to do next

Once the app has been evaluated and AI use declared, it is ready to be [published](publicar.html).
