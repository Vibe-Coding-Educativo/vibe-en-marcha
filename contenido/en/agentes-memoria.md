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

A daily review keeps it up to date. It runs locally with Claude Code, Codex and Antigravity. The AI can install it with this prompt.

{{prompt:memoria-expandida}}

The notes contain personal information. They should stay on the computer and be kept out of public repositories. They are worth reading from time to time, since agents follow notes even when they are wrong.

## Save a way of working {#oficio}

{{info:oficio}}

A method used across several projects can be saved as a [skill](ayuda:skill). Before installing someone else’s skill, it is worth reading [this warning](buenas-practicas.html#skills).

{{prompt:agente-skill}}

## What to do next

When one agent is no longer enough, it is possible to [build a team](agentes-equipo.html).
