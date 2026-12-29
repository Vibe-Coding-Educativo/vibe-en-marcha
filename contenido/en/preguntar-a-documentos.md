paso: 0
titulo: Ask some documents (RAG)
entrada: What a RAG is, with Gemini Notebook as an example, and when it is worth creating one.

## What a RAG is {#rag}

The best-known example is **[Gemini Notebook](https://notebook.google.com/)**, formerly called NotebookLM. It is given some documents, it is asked a question and it answers from them, with citations that lead to the original passage.

When there are many documents, [it extracts what matters most for that question and uses it to prepare the answer](https://support.google.com/gemininotebook/answer/16164461?hl=en). That is a RAG: **first it searches, then it answers**. The letters stand for “retrieval-augmented generation”.

{{esquema:rag}}

## How to use it better {#utilizar}

- **A specific question works better** than a general one, because the search is more accurate.
- **Not finding something does not prove it is not there.** The question can be asked in other words.
- **Counting or going through everything is what it does worst.** Asked “how many times are mobile phones mentioned?”, it may count only the passages it has found.
- **It also makes mistakes.** Before accepting an answer, the citation should be opened and read.

The documents are uploaded to Google's servers: they must not contain student data, and there must be a right to use them.

## When a custom one is needed {#propio}

Gemini Notebook is almost always enough. The notebook [can be shared with a link](https://support.google.com/gemininotebook/answer/16322204?hl=en), and that link goes in the application or on the website. Anyone opening it needs a Google account.

A custom RAG makes sense in three cases: if the documents cannot leave the computer, if the answer has to appear inside the application, or if an agent is going to consult them while it works. Before starting, it is worth talking it over with the AI:

“I have the school's rules and documents as PDFs and I want people to be able to ask them questions. It must answer only with what they say, give the document and the page, and say it doesn't know if the answer isn't there. Don't do anything yet: tell me whether Gemini Notebook is enough, what I would gain with a custom one, whether it can be done for free and where the documents would go.”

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
