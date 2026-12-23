paso: 5
titulo: Give agents a memory
entrada: So agents can learn from corrections and avoid repeating mistakes. This works for a single agent or a team.

{{etapas}}

## Help agents remember what they learn

Each session usually starts without any memory of the previous one. A correction made on Monday is forgotten by the following Monday. A memory file solves this: the agent reads it when it starts and updates it when it finishes.

{{prompt:agente-memoria}}

The file is worth reading from time to time. The agent will follow a note even if it is wrong.

## Instructions, skills and memory {#oficio}

{{info:oficio}}

A method used by several agents can be saved as a [skill](ayuda:skill). Before installing someone else’s skill, it is worth reading [this warning](buenas-practicas.html#skills).

{{prompt:agente-skill}}

## Expanded memory {#expandida}

When several agents or programs are in use, each ends up knowing different things. [Expanded memory](https://jjdeharo.github.io/memoria-expandida/en/) is a free, open system they can all share. A correction given to one agent is available to the others. It has four layers:

{{info:memoria}}

A daily review keeps it up to date by merging duplicate entries and updating anything that has changed. It runs locally with Claude Code, Codex and Antigravity. The AI can install it with this prompt:

{{prompt:memoria-expandida}}

The notes contain personal information. They should stay on the computer and be kept out of public repositories.

## What to do next

Once an agent can work on its own and remember what it learns, it is possible to [build a team](agentes-equipo.html).
