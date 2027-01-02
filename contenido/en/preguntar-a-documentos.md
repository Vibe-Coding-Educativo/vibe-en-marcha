paso: 0
titulo: Ask some documents (RAG)
entrada: A search tool of one's own, so that agents consult the documents before answering.

## What a RAG is {#rag}

A RAG searches a set of documents and answers with what it finds. The documents can be a school's rules, some notes or the minutes of a team's meetings. **First it searches, then it answers**: it finds the passages about the question, even if they use other words, and an AI writes the answer and says where it comes from. The letters stand for “retrieval-augmented generation”.

{{esquema:rag}}

For a few pages it is not needed: attaching them in the chat and asking is enough.

## A search tool for agents {#agentes}

An [agent](paso-5.html) working on the computer can already open files and look for words in them. With hundreds of documents it takes longer and does not find what is said in a different way. With a RAG it has its own search tool: when preparing an activity, it first consults the saved guides, rules and materials, and says where each thing comes from.

It can also be used to ask questions directly. The agent is asked “What do the rules say about phones on school trips?”, and it searches and answers.

## How to ask the AI for one {#pedir}

Ask in a program that works [on the computer](paso-3.html): for example, Antigravity, ChatGPT (in the **Codex** section) or Claude (in the **Code** tab, with a paid subscription). Type: **“I want to set up a RAG with my documents”**, and say where they are. There is no need to move them or gather them together: they can be in one folder or in several. The AI asks for whatever it needs, sets it up and explains how to use it.

Once it is ready, the AI can be told: “Consult it whenever you work with me.” And if documents are added: “Update the RAG.”

To test it, ask something whose answer is known and something that is not in the documents. If it fails, tell the AI: “I asked about school trips and it answered with the canteen rule.”

**The folders must not contain student data.** Even if the RAG is on the computer, the AI reads the passages it finds, and that almost always means sending them to the company that provides it.

::: plegado If other people are going to use it from a website
This is said from the start: “Teachers will use it from a web page.” Two things change:

- **The key.** If the answer is written by an internet service, that service provides a key, which is like a password. It cannot go in the page, because [anyone could copy it](https://aistudio.google.com/docs/api-key): a server is needed, a computer connected to the internet that keeps it. The AI can be asked: “Where is the key kept, and who could see it?”
- **The cost.** There may be a free allowance; beyond that it is paid for according to use, and it is wise to set a limit.

The terms of the service should also be read: some use what they are sent for free to improve their products. [Those of the Gemini service for custom applications](https://aistudio.google.com/docs/terms), for example, do not allow applications aimed at under-18s, and require the paid option if people in the European Economic Area, Switzerland or the United Kingdom are going to use them.
:::

::: plegado If the documents cannot leave the computer {#sin-salir}
The AI is told before it is given any document: “The documents cannot leave my computer.” Everything is prepared with made-up documents. The answer can be written by an AI installed on the computer, which does not charge for use and does not send the documents anywhere, although it needs a powerful machine and usually gives poorer answers. The real documents are added at the end, without opening that folder with the program that created the RAG.
:::

## Programs that already do it {#propio}

Some programs already have a RAG inside: the documents are uploaded and questions are asked. The documents are sent to the company that provides the program, so they must not contain student data either. Two examples:

- **[Gemini Notebook](https://notebook.google.com/)**, formerly called NotebookLM. The notebook [can be shared with a link](https://support.google.com/gemininotebook/answer/16322204?hl=en), and that link goes in the application or on the website. Anyone opening it needs a Google account; if it is a school account, [its administrator must have turned the program on](https://support.google.com/gemininotebook/answer/16164461?hl=en).
- **Claude projects.** When there is little material, the AI reads all of it, on free accounts too. When there is a lot, it searches for the passages, but [only on paid plans](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

A custom one makes sense if agents are going to consult it, if the documents cannot leave the computer or if the answer has to appear inside an application.

## How to use it better {#utilizar}

- **A specific question works better** than a general one, because the search is more accurate.
- **Not finding something does not prove it is not there.** The question can be asked in other words.
- **Counting or going through everything is what it does worst.** Asked “how many times are mobile phones mentioned?”, it may count only the passages it has found.
- **It also makes mistakes.** Before accepting an answer, the citation should be opened and read.

## What it needs in order to work {#piezas}

The AI prepares these five parts. Knowing them helps to understand its proposal and to find a fault.

- **The documents**, as readable text. A scanned PDF is a photo, and the letters have to be recognised first; the AI can be asked to do it.
- **The passages**: each document is divided into pieces, and a note is kept of which page each one comes from.
- **The index**, which arranges the passages by what they mean. That way, a question about “mobiles” can find a rule that says “telephones”. When a document changes, the index has to be updated.
- **The search tool**, which picks the passages closest to the question.
- **The AI that writes**, which answers only from those passages.

If an answer is poor, the fault may lie before the writing: the document was read badly, the piece was cut in the wrong place or the search tool picked a different one.

::: plegado Find out more: how searching by meaning works
Another AI model turns each passage into a list of numbers that represents what it means. The same is done with the question, and the passages with the most similar numbers are chosen. These lists are called “embeddings”.

Searching by meaning can miss an exact detail, such as a code or the number of an article. That is why it is usually combined with ordinary word search.

Where the pieces are cut also matters. If one says “in that case, the family will be informed” and the case was in the previous piece, it no longer makes sense. To avoid this, a little of the end of the previous piece can be repeated in each one.
:::
