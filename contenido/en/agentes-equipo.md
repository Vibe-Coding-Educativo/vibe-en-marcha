paso: 5
titulo: Build a team
entrada: A team of agents, each with a specific job, can handle a long task better than a single agent. It helps to have [a working agent](paso-5.html) first.

{{etapas}}

## Start with two agents: one does the work, the other reviews it {#dos}

People tend to accept their own work as correct, and AI does the same. A second agent that has not seen how the work was done may catch mistakes the first one missed.

{{prompt:agente-equipo}}

Adding a deliberate error matters. A reviewer that never finds anything may be skipping the checks.

## How to divide the work {#reparto}

- **One job per agent.** If the job takes two sentences to describe, it probably needs two agents.
- **Pass work along in files.** Each agent saves its result in the folder for the next one to read.
- **Use a separate reviewer.** The reviewer goes back to the sources and flags problems. The agent that did the work fixes them.
- **Set a maximum number of rounds.** Without a limit, agents can spend hours going back and forth over one detail.
- **Match the model to the task.** Fast models work well for sorting and classifying. More capable models suit writing and reviewing.
- **Use AI where it is needed.** Counting, copying or checking a date is better handled by a program that the AI can write.
- **Keep decisions about publishing and changes to the rules with a person.**

## A full team: the newsroom of a daily publication {#diario}

A newsroom of 18 agents writes the [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html) every night. Each has a specific job, and all work is reviewed independently. An article goes through these stages:

{{info:equipo}}

Three practices from that newsroom apply to any team:

- **Anything that fails review is left out.** The rest is published as usual.
- **Some work is prepared in advance** in case the whole process fails.
- **A person oversees the process and takes responsibility** for what is published.

## Design a team {#propio}

This prompt asks for a plan before anything is created. Two or three agents are usually enough to start. Another can be added when it becomes clear what is missing.

{{formulario:agente-plan}}

## What to do next

Even a team that works on its own needs some attention. See [how to keep it running](agentes-cuidados.html).
