paso: 5
titulo: Keep agents running
entrada: What to monitor when agents work unattended, including security, failures and how much of the usage allowance they consume.

## Before leaving agents to work on their own {#antes}

**Letting an agent use files carries a privacy risk.** What it reads is almost always sent to the company that provides the AI. Choosing a folder does not confine the agent to it either: depending on the program and the [permissions](ayuda:permiso) it has been given, it may read other files on the computer without asking. To reduce the risk:

- Create a folder just for the agent, with copies of what it needs, and choose that folder when starting the conversation.
- Do not give it student data, whether in that folder, in its instructions or in its notes.
- If the computer holds documents with such data, it is best to use the agent on another computer that does not, or to check with the school first.

Then, in the conversation where the agent was created, ask the AI to review everything else:

{{prompt:agente-seguridad}}

In the test, the AI pointed out something easy to overlook. If the program has access to email or cloud storage, so does the agent. Any services it does not need should be disconnected or placed off limits.

At the newspaper and in this guide, agents read material that anyone could have written, and it could contain hidden instructions. That is why [agents can write only in their own folder and cannot publish](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0002-agentes-sin-terminal.md). A separate program checks the result before publishing.

::: plegado Find out more: how far an agent can read {#leer}
For example, in “Auto” mode, where it works without asking for permission at every step, Claude Code [can read files on the computer outside the chosen folder without asking](https://code.claude.com/docs/en/permission-modes), unless its settings are changed.

To block this, open the agent’s folder and tell it: “Configure yourself so that you can’t read files outside this folder.” To check, start a new conversation and ask it to read an unimportant document in another folder. If it reads the document, the block is not working.

[That block does not cover everything](https://code.claude.com/docs/en/permissions): terminal commands and connected services are handled separately. Simply telling the agent in its instructions to stay in the folder helps, but does not prevent it from leaving. The safest option is not to have those files on the computer.
:::

## When something goes wrong {#avisos}

An agent that fails silently can appear to be working. Every run should therefore leave a result, even if there is nothing new to report. A missing result is a sign that something went wrong.

{{prompt:agente-fallo}}

For the test, the program was deliberately broken and the report deleted. The AI found and fixed the problem, ran the missing check and recorded how to prevent it from happening again.

Sometimes the cause lies elsewhere. The computer may be off, the app may be closed, the session may have expired or the usage allowance may have run out.

## Monitor the remaining usage allowance {#credito}

**Agents are not paid for separately.** In [Claude](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan), ChatGPT (Codex) and Antigravity, they draw on the subscription’s usage limit, even when they work on their own. There is no need for the API (application programming interface), a connection for programs that works with a key and is charged by use. To make sure, the AI can be told: “Check that the agent runs on my subscription and not on an API key. If it doesn’t, tell me how to change it.”

The limit is the same for all work with the AI. If one agent uses up the allowance, the others stop and manual work also has to wait for the limit to reset. There are often two limits in effect at once, one covering a few hours and one covering a week.

{{prompt:agente-credito}}

When this was tested on the link check, the AI could not see the remaining allowance and explained where to find it. It also confirmed that the task uses none of it: the program the AI had written does the work, and the AI is needed only if something is unclear.

The newspaper and this guide follow these rules for their agents.

- **Set aside enough allowance for daily automated tasks first.** Ordinary use comes next, and tasks that consume a lot use whatever is left.
- **Divide the weekly allowance across the days.** Set aside one seventh for each day. If usage is already ahead of that pace, longer tasks wait.
- **Set a cap before starting a long task.** When the cap is reached, the AI records its progress and resumes another day.
- **Measure usage.** Check the remaining allowance before and after a run to see how much it used.
- **Use a lightweight model for simple tasks** and a program without AI for tasks that follow fixed rules.
- **Run the agent only when there is work to do.** In this guide, a program checks the data every day and the AI corrects it only if something has changed.

Long conversations also increase usage because the AI processes the earlier conversation again for each reply.

The remaining allowance can be checked in the following places.

- **Claude** reports it with <b>/usage</b> in the console. ([Official help](https://code.claude.com/docs/en/costs))
- **ChatGPT (Codex)** reports it with <b>/status</b> in the console or in the usage dashboard. ([Official help](https://learn.chatgpt.com/docs/pricing))
- **Antigravity** reports it in <b>Settings > Usage</b> or with <b>/usage</b> in the console. ([Official help](https://antigravity.google/docs/plans))

Some plans allow paid usage beyond the limit. It is worth checking whether that option is enabled before leaving an agent to run on its own.

::: plegado Find out more: how to avoid paying for the API by accident {#api}
If an API key is set up on the computer, the console may use it and charge separately.

In Claude Code, the <b>/status</b> command shows which account or key is in use, but seeing the subscription there is not enough. When the agent works on its own, [it always uses the key if it finds one](https://code.claude.com/docs/en/authentication), even if the key was previously declined. If <b>/status</b> also shows a key, even one marked as not in use, it has to be removed.

The AI can be asked: “Check whether any API key is set up on this computer or in the agent’s task. Don’t show it to me. If there is one, tell me how to remove it so that the agent runs on my subscription.”

In Codex, [using a key also means paying by use](https://learn.chatgpt.com/docs/pricing) instead of drawing on the ChatGPT limit.
:::

## Review how the agents are doing {#revision}

{{prompt:agente-revisar}}

The newspaper carries out a similar review every week.
