paso: 0
titulo: Ask some documents (RAG)
entrada: What a RAG is, how to ask the AI for one and which programs already do it.

## What a RAG is {#rag}

A RAG is a program that answers questions from a specific set of documents: a school's rules, some notes, the minutes of a team's meetings. **First it searches, then it answers**: it finds the passages about the question, and an AI writes the answer from them. If it is well made, it says where each thing comes from. The letters stand for “retrieval-augmented generation”.

{{esquema:rag}}

For a few pages it is not needed: attaching them in the chat and asking is enough. It is useful when there are so many documents that the AI cannot read them all at once.

## How to ask the AI for one {#pedir}

There is no need to know how it works inside. What matters is explaining which documents there are, who is going to ask questions and what the answers have to be like. The easiest way is with a program that works with a folder, [on the computer](paso-3.html).

::: paso
### Gather the documents

They are copied into a new folder, with no student data: the AI that prepares the RAG can read them, and that almost always means sending them to the company that provides it. There must also be a right to use them. If they cannot leave the computer, it is best to read [what to do in that case](#sin-salir) before going on.
:::

::: paso
### Explain what is needed

[The folder is opened in the program](paso-3.html#abrir-la-carpeta) and something like this is typed in the text box. It is an example: the details are changed to fit each case.

```{=html}
<div class="copiable prompt"><p class="texto" tabindex="0">This folder has about sixty PDFs with my school's rules and protocols. Some are scanned, and they change once a year. I want to ask them questions in my own words and get the answer: a RAG. Only I will use it, on this computer. It must answer only with what the documents say, give the document and page each thing comes from, and say it doesn't know if the answer isn't there. I can't code and I would rather it didn't cost money. Don't do anything yet: tell me whether a program that already does this would be enough for me, what you suggest, what would have to be installed, how much it would cost and where the documents would be sent. Ask me for anything you're missing.</p><button type="button" class="copiar"><svg class="icono" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="14" x="8" y="8" rx="2" ry="2" /><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2" /></svg><span>Copy prompt</span></button></div>
```

These are the details that help the AI most:

- **What the documents are**: what they are about, how many there are, what format they are in and whether any are scanned.
- **How often they change**, so that it is easy to keep up to date.
- **Who is going to ask, and from where**: one person on their own computer or several from a web page. This is what changes the result most.
- **How it has to answer**: only from the documents, with the citation, and admitting what it cannot find.
- **What limits there are**: how much can be spent and whether the documents can be sent to an internet service.
:::

::: paso
### Talk about the proposal

The AI will reply with a proposal and perhaps with questions. If something is not clear, it can be told: “Explain it to me without technical words”, “Is there a simpler way?” or “What would I have to do each time a document changes?”. Once the proposal is convincing, the AI is asked to start with four or five documents and to explain how the RAG is opened and where the questions are typed.
:::

::: paso
### Test it with questions whose answer is known

It is opened as the AI has explained and asked several questions whose answer is known, plus one that is not in the documents, to see whether it admits it or makes up an answer. Each citation is opened and compared. Anything that goes wrong is described just as it happened: “I asked it about school trips and it answered with the canteen rule. Find out why it chose that passage and fix it.” Once it answers well, the AI is asked to add the rest of the documents.
:::

::: plegado If other people are going to use it from a website
This is said from the start: “Teachers will use it from a web page.” Two things change:

- **The key.** If the answer is written by an internet service, that service provides a key, which is like a password. It cannot go in the page, because [anyone could copy it](https://aistudio.google.com/docs/api-key): a server is needed, a computer connected to the internet that keeps it. The AI can be asked: “Where is the key kept, and who could see it?”
- **The cost.** There may be a free allowance; beyond that it is paid for according to use, and it is wise to set a limit.

The terms of the service should also be read: some use what they are sent for free to improve their products. [Those of the Gemini service for custom applications](https://aistudio.google.com/docs/terms), for example, do not allow applications aimed at under-18s, and require the paid option if people in the European Economic Area, Switzerland or the United Kingdom are going to use them.
:::

::: plegado If the documents cannot leave the computer {#sin-salir}
The AI is told before it is given any document, and everything is prepared with made-up documents. The answer can be written by an AI installed on the computer, which does not charge for use and does not send the documents anywhere, although it needs a powerful machine and usually gives poorer answers. The real documents are added at the end, without opening that folder with the program that created the RAG.
:::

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

## How to use it better {#utilizar}

- **A specific question works better** than a general one, because the search is more accurate.
- **Not finding something does not prove it is not there.** The question can be asked in other words.
- **Counting or going through everything is what it does worst.** Asked “how many times are mobile phones mentioned?”, it may count only the passages it has found.
- **It also makes mistakes.** Before accepting an answer, the citation should be opened and read.

## Programs that already do it {#propio}

Some programs already come with all those parts: the documents are uploaded and questions are asked. The documents are sent to the company that provides the program, so they must not contain student data either. Two examples:

- **[Gemini Notebook](https://notebook.google.com/)**, formerly called NotebookLM. The notebook [can be shared with a link](https://support.google.com/gemininotebook/answer/16322204?hl=en), and that link goes in the application or on the website. Anyone opening it needs a Google account; if it is a school account, [its administrator must have turned the program on](https://support.google.com/gemininotebook/answer/16164461?hl=en).
- **Claude projects.** When there is little material, the AI reads all of it, on free accounts too. When there is a lot, it searches for the passages, but [only on paid plans](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

A custom one makes sense if the documents cannot leave the computer, if the answer has to appear inside an application, or if an agent is going to consult them while it works. If finding the passage is enough, without a written answer, a [search box](buscador.html) will do: it is simpler and does not make up answers.

## For agents to consult {#agentes}

An [agent](paso-5.html) working on the computer can already open the files in a folder and look for words in them. With hundreds of documents it takes longer and misses whatever is said in a different way. That is what a search tool that works by meaning, and that the agent can use, is for: when preparing an activity, the agent looks first in the saved guides, rules and materials, and says where each thing comes from.

It can be asked for like this:

“I have a lot of documents in this folder and I want you to consult them when you work with me. Set up a search tool that also finds what is said in other words, that runs on my computer at no cost, and that updates itself when I add documents. Write in your instructions that you should use it before searching the internet and that you should cite the document and the page. Before doing it, explain to me what you are going to install.”

The search tool can run entirely on the computer, but **the passages it finds are read by the agent**, and that almost always means sending them to the company that provides it. There must be no student data in that folder.
