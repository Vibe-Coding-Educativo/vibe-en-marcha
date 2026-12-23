paso: 5
titulo: AI works on its own
entrada: For anyone already using a program from [step 3](paso-3.html) or a console from [step 4](paso-4.html). Creating agents is the most advanced vibe coding technique, and it starts with a prompt like any other task.

{{etapas}}

## Create the first agent

So far, the AI has done tasks on request. An [agent](ayuda:agente) has a job: it starts at the scheduled time, checks its work and leaves the result. It runs on the computer itself, with no server or access keys required.

{{info:agente}}

::: paso
### Choose a recurring task

A good first task is small, easy to check and uses no student data. [Agent ideas](#ideas) has more examples.
:::

::: paso
### Open a new folder

A new folder is created for the agent, for example “my-agent”, and the files it will work with are copied into it. The folder is then opened in the desktop app or console.
:::

::: paso {#pedir}
### Ask for the agent

{{formulario:agente-crear}}

The AI asks for the details it needs. It uses the answers to write the agent’s instructions and run an initial test.

{{captura:agente-informe.webp|The agent’s report lists two broken links, the teaching material each one appears in and what to do next|A real report from an agent created in Codex with this prompt. It found both broken links that had been added for the test.}}
:::

::: paso
### Check the result

The result is compared with what would have been done by hand. If something is wrong, the AI is told what happened and asked to update the instructions so the mistake does not recur.
:::

::: paso {#programar}
### Set a schedule

Once the agent has produced good results two or three times in a row, it can start on its own.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

The computer must be on at the scheduled time. If the console has no scheduler of its own, the AI uses the operating system’s scheduler.
:::

## What to do next

The agent now works on its own. The next steps are to [give it a memory](agentes-memoria.html) so it can learn from corrections and then [build a team](agentes-equipo.html).

## Agent ideas {#ideas}

- **Check links**: opens links in teaching materials and reports any that no longer work.
- **Test published apps**: uses them as students would and describes any bugs.
- **Prepare a weekly activity**: creates an activity from the teaching plan and leaves it ready for review.
- **Keep up with developments in a subject**: checks specified websites and summarises what is new, with links.
- **Maintain a collection**: organises the resources in a folder and suggests updates.

Agents can prepare materials but should not mark or grade students’ work. That would mean giving them student data, and the decision belongs to a person.

::: plegado How agents differ from chatbots and bots
A chatbot replies to messages. A bot is a program that responds on a service such as Telegram and may or may not use AI. An agent is given a goal, decides what steps to take, uses files and programs, and checks its work. The program from step 3 or 4 is already a general-purpose agent. This step gives it a job of its own.
:::
