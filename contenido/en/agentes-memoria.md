paso: 5
titulo: Help agents learn from previous work
entrada: So there is no need to start from scratch each time. The agent remembers corrections, and each new task builds on previous work.

{{etapas}}

## Make each correction once

Each session usually starts without any memory of the previous one. The Diario de IA Educativa measured the effect. Over twenty nights, [the writing agent was corrected 234 times](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0119-la-experiencia-de-los-agentes.md), usually about the same things. The agents now record corrections and read them before starting work.

{{prompt:agente-memoria}}

Three rules came out of that experience.

- **Specific notes work better than general advice.** Telling the agent exactly what to look for before handing in its work reduced errors. Telling it to “explain technical terms” made no difference.
- **Keep the notes manageable.** Merge duplicates and remove anything that no longer applies.
- **Check whether the notes work.** If the mistake keeps recurring, revise the note.

## Use previous work as a model {#modelo}

The agents that update this guide were based on the newspaper’s agents. The guide kept the arrangement in which one agent makes corrections, another checks the work from scratch, and neither can publish on its own. The schedule changed. The newspaper is published every night, while a program monitors the guide’s data every day and the agents work [once a week](creditos.html#mantenimiento).

To do the same, describe the new task and add this prompt.

{{formulario:agente-modelo}}

In the test, the AI was asked to check images using the link check as a model. It found the notes from that task, kept the short report with problems listed first and retained the second check. It also explained what needed to change for images.

## Expanded memory {#expandida}

To use previous work as a model, the AI needs to find it and understand why it was done that way. [Expanded memory](https://jjdeharo.github.io/memoria-expandida/en/) is a free, open system that makes this possible. All agents on the computer share it. A correction given to one helps the others, and a solution from one project can be reused in the next. It has four layers.

{{info:memoria}}

A daily review keeps it up to date. All it takes is one agent installed on the computer, as a desktop app or in the console (Claude Code, Codex or Antigravity), with no server. Web versions do not work, because they cannot read or write the files on the computer. It is set up **once on each computer**, not inside each project.

The notes contain personal information. They should stay on the computer and be kept out of public repositories.

::: paso {#instalar-memoria}
### Open a new conversation

Open the [program on the computer](paso-3.html) or the [console](paso-4.html) and start a new conversation. In the Claude program, use the **Code** tab with **Local**; in the ChatGPT one, the **Codex** section. The regular chat will not do. There is no need to use a project folder: a new, empty one is fine.
:::

::: paso
### Paste the prompt and send it

{{prompt:memoria-expandida}}

The program may ask for [permission](ayuda:permiso) to download, run things or install Python, which the memory needs (version 3.9 or later). It is worth reading what it wants to do before accepting.
:::

::: paso
### Answer and check

It asks, one at a time, only what it cannot find out. It creates the memory in the “memoria-expandida” folder, inside the home folder (the computer user’s own folder); another location can be requested. When it finishes, it explains what it has set up, where it is and how to remove it. To check it, open another conversation and ask: “What do you know about me?”
:::

From then on, work carries on as usual, each project in its own folder. Each project keeps its own notes, and whatever is useful for all of them goes into the shared memory. With several agents there is no need to repeat the setup, which adds the instructions to each one. The notes are worth reading from time to time, since agents follow notes even when they are wrong.

## Save a way of working {#oficio}

{{info:oficio}}

A method used across several projects can be saved as a [skill](ayuda:skill). Before installing someone else’s skill, it is worth reading [this warning](buenas-practicas.html#skills).

{{prompt:agente-skill}}

## What to do next

When one agent is no longer enough, it is possible to [build a team](agentes-equipo.html).
