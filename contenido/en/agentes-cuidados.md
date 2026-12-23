paso: 5
titulo: Keep agents running
entrada: What to monitor when agents work unattended, including security, failures and how much of the usage allowance they consume.

{{etapas}}

## Before leaving agents to work on their own {#antes}

{{prompt:agente-seguridad}}

In the test, the AI pointed out something easy to overlook. If the program has access to email or cloud storage, so does the agent. Any services it does not need should be disconnected or placed off limits.

At the newspaper and in this guide, agents read material that anyone could have written, and it could contain hidden instructions. That is why [agents can write only in their own folder and cannot publish](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0002-agentes-sin-terminal.md). A separate program checks the result before publishing.

Agents must never receive student data, including in their instructions or notes.

## When something goes wrong {#avisos}

An agent that fails silently can appear to be working. Every run should therefore leave a result, even if there is nothing new to report. A missing result is a sign that something went wrong.

{{prompt:agente-fallo}}

For the test, the program was deliberately broken and the report deleted. The AI found and fixed the problem, ran the missing check and recorded how to prevent it from happening again.

Sometimes the cause lies elsewhere. The computer may be off, the app may be closed, the session may have expired or the usage allowance may have run out.

## Monitor the remaining usage allowance {#credito}

Agents count towards the same usage limits as ordinary AI work. If one uses up the allowance, the others stop and manual work also has to wait for the limit to reset. There are often two limits in effect at once, one covering a few hours and one covering a week.

{{prompt:agente-credito}}

When this was tested on the link check, the AI could not see the remaining allowance and explained where to find it. It also confirmed that the task uses none of it: the program the AI had written does the work, and the AI is needed only if something is unclear.

The newspaper and this guide follow these rules for their agents.

- **Set aside enough allowance for daily automated tasks first.** Ordinary use comes next, and tasks that consume a lot use whatever is left.
- **Divide the weekly allowance across the days.** Set aside one seventh for each day. If usage is already ahead of that pace, longer tasks wait.
- **Set a cap before starting a long task.** When the cap is reached, the AI records its progress and resumes another day.
- **Measure usage.** Check the remaining allowance before and after a run to see how much it used.
- **Use a lightweight model for simple tasks** and a program without AI for tasks that follow fixed rules.
- **Run the agent only when there is work to do.** A program checks this guide daily and calls in the AI when information changes.

Long conversations also increase usage because the AI processes the earlier conversation again for each reply.

The remaining allowance can be checked in the following places.

- **Claude** reports it with <b>/usage</b> in the console. ([Official help](https://code.claude.com/docs/en/costs))
- **ChatGPT (Codex)** reports it with <b>/status</b> in the console or in the usage dashboard. ([Official help](https://learn.chatgpt.com/docs/pricing))
- **Antigravity** reports it in <b>Settings > Usage</b> or with <b>/usage</b> in the console. ([Official help](https://antigravity.google/docs/plans))

Some plans allow paid usage beyond the limit. It is worth checking whether that option is enabled before leaving an agent to run on its own.

## Review how the agents are doing {#revision}

{{prompt:agente-revisar}}

The newspaper carries out a similar review every week.
