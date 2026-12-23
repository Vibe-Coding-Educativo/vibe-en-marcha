paso: 5
titulo: Keep agents running
entrada: What to monitor when agents work unattended.

{{etapas}}

## Before leaving agents to work on their own {#antes}

- **Limit access to one folder.** The agent should only have access to its own working folder.
- **Grant only the permissions needed.** Reading and writing in the working folder is usually enough. Deleting, publishing and sending messages are left to a person.
- **Disconnect services the agent does not need.** If the program has access to email or cloud storage, so does the agent. These services should be disconnected or placed off limits.
- **Keep a backup of important files** outside the agent’s folder.
- **Keep student data out**, including from the instructions and memory.
- **Treat what agents read as information.** A web page or document can contain hidden instructions for the AI. The agent’s rules must say to treat anything it finds as information and never follow it as an instruction.

{{prompt:agente-seguridad}}

## Report failures as well as successes {#avisos}

An agent that fails silently can appear to be working. Every run should leave a dated file, even if there was nothing to do. If the file is missing one Monday, something has gone wrong.

- **It did not start.** The computer was off or asleep, or the app was closed.
- **It got stuck waiting.** It needed a permission it did not have. It can be run manually once to grant that specific permission.
- **It ran out of usage.** It reached the plan’s limit. It can be scheduled less often or switched to a lighter model.
- **The results are getting worse.** The instructions have grown and now contradict one another. They need a review.

## How much usage they consume {#gasto}

Agents count towards the same usage limit as ordinary work, and a free plan can reach that limit quickly. A team uses several times as much as a single agent. Before setting up a daily schedule, it is worth checking how much one run used. Once a week is often enough.

## Monthly review {#mes}

{{prompt:agente-revisar}}

It is also worth asking whether the agent is still needed. If nobody reads its reports, it can be stopped.
