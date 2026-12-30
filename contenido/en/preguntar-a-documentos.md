paso: 0
titulo: Ask some documents (RAG)
entrada: What a RAG is, what it needs in order to work and when it is worth creating one.

## What a RAG is {#rag}

A RAG is a program that answers questions from a specific set of documents: a school's rules, some notes, the minutes of a team's meetings. **First it searches, then it answers**: it finds the passages about the question and hands them to an AI, which writes the answer from them. If it is well made, it says where each thing comes from.

It works this way because an AI can only read a limited amount of text at a time. A few pages can simply be given to it whole in the chat; with hundreds of documents, someone or something has to choose what it is given. The letters stand for “retrieval-augmented generation”.

{{esquema:rag}}

## What it needs in order to work {#piezas}

It has five parts. The first three are prepared before the first question; the other two work every time someone asks.

- **The documents, as readable text.** A scanned PDF is a photo of the page, and the letters have to be recognised. Some programs do this by themselves; if not, the AI can be asked to do it. To check, a question can be asked about something that is in that document. If a document is out of date or was read badly, the answer will be wrong too.
- **The passages.** Each document is divided into pieces, for example a few paragraphs long, and a note is kept of which document and page each one comes from. That makes it possible to add the citation later.
- **The index.** It is like the index of a book, but arranged by what each passage means and not only by its words. That is why a question about “mobiles” can find a rule that says “telephones”. When a document changes, the index has to be updated.
- **The search tool.** It compares the question with the index and picks the few passages that are closest to it.
- **The AI that writes.** It receives the question and those passages, with the instruction to answer only from them, cite them and say it doesn't know if the answer isn't there.

The AI that writes only sees what the search tool has given it. So when an answer is poor, the fault may lie earlier: the document was read badly, the piece was cut in the wrong place or the search tool picked a different one.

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

If the program is an internet service, the documents are sent to the company that provides it: they must not contain student data, and there must be a right to use them.

## When a custom one is needed {#propio}

Some programs already come with all those parts in place: the documents are uploaded and questions are asked. Two examples:

- **[Gemini Notebook](https://notebook.google.com/)**, formerly called NotebookLM. The notebook [can be shared with a link](https://support.google.com/gemininotebook/answer/16322204?hl=en), and that link goes in the application or on the website. Anyone opening it needs a Google account; if it is a school account, [its administrator must have turned the program on](https://support.google.com/gemininotebook/answer/16164461?hl=en).
- **Claude projects.** When there is little material, the AI reads all of it, on free accounts too. When there is a lot, it searches for the passages, but [only on paid plans](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

A custom one makes sense in three cases: if the documents cannot leave the computer, if the answer has to appear inside the application, or if an agent is going to consult them while it works. Before starting, it is worth talking it over with the AI, for example like this:

“I have the school's rules and documents as PDFs and I want people to be able to ask them questions. It must answer only with what they say, give the document and the page, and say it doesn't know if the answer isn't there. Don't do anything yet: tell me whether a program that already does this would suit me, what I would gain with a custom one, whether it can be done for free and where the documents would go.”

If it is then created, there are three things to watch:

- **The answer is written by an AI.** It can be one installed on the computer, which costs nothing and does not send the documents anywhere, although it needs a powerful machine and usually gives poorer answers. If it is an internet service, it may have a free allowance; beyond that it is paid for according to use, and it is wise to set a limit.
- **If an internet service is used, its key cannot go in the page**, because anyone could copy it. A server is needed to keep it.
- **It has to be tested with questions whose answer is known**, and also with one that is not in the documents, to see whether it admits it or makes up an answer.

If finding the passage is enough, without a written answer, a [search box](buscador.html) will do: it is simpler, costs nothing and does not make up answers.

## For agents to consult {#agentes}

An [agent](paso-5.html) working on the computer can already open the files in a folder and look for words in them. If there are only a few, nothing else is needed. With hundreds of documents it takes longer and misses whatever is said in other words.

The solution is a search tool that finds things by meaning and that the agent can use. Then, when preparing an activity, it looks first in the saved guides, rules and materials, and says which document and page each thing comes from. It can also be asked questions directly.

It can be asked for like this:

“I have a lot of documents in this folder and I want you to consult them when you work with me. Set up a search tool that also finds what is said in other words, that runs on my computer at no cost, and that updates itself when I add documents. Write in your instructions that you should use it before searching the internet and that you should cite the document and the page. Before doing it, explain to me what you are going to install.”

The search tool can run entirely on the computer, but **the passages it finds are read by the agent**, and that almost always means sending them to the company that provides it. There must be no student data in that folder.
