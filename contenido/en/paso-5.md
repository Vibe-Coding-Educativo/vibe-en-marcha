paso: 5
titulo: AI works on its own
entrada: For anyone who already works with the [terminal](paso-4.html). Creating agents is the most advanced vibe coding technique. Like everything else, it is done by talking to the AI.

A simple agent can also be created with the [program on the computer](paso-3.html), but it generally works only while the app is open. For a team that always runs on its own, the terminal is a better choice: it starts when it is due, does the job and closes.

{{etapas}}

## Ask for a task to run on its own

There is no need to know how to set up an [agent](ayuda:agente) or even to ask for one by name. Once the goal is described, the AI suggests an approach and sets it up.

{{info:conversacion}}

The prompts on this page are examples of what can be said, not formulas. They were tested in sequence in a single conversation with Codex, using two teaching resources with two deliberately broken links.

::: paso {#pedir}
### Describe the desired result

Start a new conversation. If the program asks for a folder, select the one containing the materials.

{{formulario:agente-crear}}

In the test, the AI replied with a short proposal, three questions and a reminder that the computer had to stay on. This is the time to ask questions and request changes to the proposal.
:::

::: paso
### Ask for a test run

Once the proposal is agreed, the AI runs the task once.

{{prompt:agente-prueba}}

In the test, it created a folder containing a program, its instructions and a report. It found both broken links.
:::

::: paso {#corregir}
### Explain what needs fixing and why

{{formulario:agente-corregir}}

The AI put the broken links first, summarised the other links in one line and recorded that preference for future reports. This process is repeated until the result is usable.

{{captura:agente-informe.webp|Short report listing the two broken links first, with the resource each appears in, followed by the totals|The test report after the correction.}}
:::

::: paso {#programar}
### Set the task to run on its own

The schedule is set once the task is working well.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

The computer must be on at the scheduled time. If the console has no scheduler of its own, the AI can use the operating system’s scheduler.
:::

## What the AI created {#dentro}

Depending on the task, the AI sets up some or all of these components. It helps to know what they are, even if they never need to be touched.

{{info:agente}}

The AI can also explain how the work is divided.

{{prompt:agente-quien}}

## Rules for any task {#reglas}

- **Describe the desired result** and let the AI suggest how to get there.
- **Discuss the plan before starting.** A proposal can be changed with a message.
- **Review a test run before approving the task.**
- **Explain the reason for each correction** so it helps next time too.
- **Automate only what already works.**
- **Build on previous work.** [Past tasks provide a model](agentes-memoria.html#modelo) for new ones.
- **Add agents when a problem arises.** [Each problem shows what is missing](agentes-equipo.html#crecer).
- **Monitor usage.** One agent can [use up the allowance the others need](agentes-cuidados.html#credito).
- **Keep decisions about publishing, deleting and using data with a person.**

## Tasks already done this way {#ideas}

All of these tasks are currently carried out at the [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html) or in this guide, using agents or programs written by AI.

- **Check links** in published material and flag any that no longer work.
- **Verify that information is still accurate** by opening the official source for each item.
- **Read each new document** added to a library and explain what it contains in an article.
- **Translate** published material into other languages.
- **Test the prompts** in this guide once a month and check that the resulting apps work.

Marking or grading students’ work is kept out of this process. It would require sharing student data, and the decision belongs to a person.

## What to do next

The task now runs on its own. The next step is to [help the agent learn from previous work](agentes-memoria.html).

::: plegado How agents differ from chatbots and bots
A chatbot replies to messages. A bot is a program that responds on a service such as Telegram and may or may not use AI. An agent is given a goal, decides what steps to take, uses files and programs, and checks its work. The program from step 3 or 4 is already a general-purpose agent. This step gives it a job of its own.
:::
