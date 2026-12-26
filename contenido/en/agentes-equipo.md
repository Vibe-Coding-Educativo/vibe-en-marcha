paso: 5
titulo: Build a team
entrada: When one agent is no longer enough, the work can be shared among several. The team grows gradually as gaps become apparent.

{{etapas}}

## Each problem shows what to add {#crecer}

A newsroom of agents writes the [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html) every night. It started with seven agents and grew to 18 in seven weeks. These are some of the problems that prompted it to grow.

- **An illustration had black blotches and nobody had checked it.** The newsroom added [an agent to review illustrations](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0005-revision-de-dibujos.md), along with a program to check colours and labels.
- **Nobody checked compliance with the style guide**, because the fact checker already had enough to do. The newsroom added [a copy editor](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0083-revision-de-estilo-cada-noche-con-programa-y-con-corrector.md).
- **A failure could mean missing an issue.** The newsroom prepared [backup articles](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0021-ningun-dia-sin-numero.md).
- **Overnight failures had to wait for someone to fix them.** The newsroom added [an agent to handle repairs](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0087-un-agente-reparador-para-cualquier-fallo.md).

The same rule applies to any task. Once a problem becomes apparent, decide whether it calls for another agent, a program that works without AI or a change to the instructions.

An article now goes through these stages.

{{info:equipo}}

Another example is [the team that keeps this guide up to date](creditos.html#mantenimiento).

## Start with a separate reviewer {#dos}

A second agent reviews the work by going back to the original sources and checking the claims independently.

{{formulario:agente-equipo}}

In the test, the AI marked a working link as broken. The reviewing agent was unaware of the error, opened the original page and caught it.

## What to agree with the AI {#reparto}

- **What happens when something fails review.** At the newspaper, a claim that cannot be confirmed is removed, and an unclear illustration is sent back.
- **How many times work can be sent back** so it does not get stuck going round in circles.
- **What a program can do without AI.** Counting, measuring, checking links and publishing can all be done without an agent.
- **Which model each agent uses.** When this guide is updated, a lightweight model filters changes, another makes corrections and the most capable model checks the result.
- **How much usage the team can consume.** Each new agent uses more of the allowance, so it is worth [measuring usage](agentes-cuidados.html#credito).
- **Which decisions always belong to a person.** These include what gets published and what changes the rules.

## What to do next

Even a team that works on its own needs some attention. See [how to keep it running](agentes-cuidados.html).
