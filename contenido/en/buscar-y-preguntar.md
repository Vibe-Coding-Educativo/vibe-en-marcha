paso: 0
titulo: Search and ask
entrada: How to ask the AI for a search box that understands synonyms, and what a RAG is, with Gemini Notebook as an example.

## What each case needs {#elegir}

- **Finding something among a website's many cards, activities or resources**: a [search box that understands synonyms](#sinonimos). It leads to the place where it is.
- **Asking some documents a question and getting a written answer**: a [RAG](#rag). Gemini Notebook already does it, with nothing to create.
- **Having an application of one's own answer from some documents**: a [custom RAG](#propio). This is the hardest option, and it is hardly ever needed.

## A search box that understands synonyms {#sinonimos}

A simple search box only finds the exact words. If a card is called “Turn raffle”, someone who types “pick a person at random” does not see it and thinks it does not exist.

The AI can fix this with a list of words that mean the same and with the questions people would ask. Everything goes inside the page: no server or account is needed, and what is typed is not sent anywhere. The search box in this guide works this way.

1. **Explain who will be searching and what happens now.** For example: “I want this website's search box to find the cards even if people use other words, leave out accents or make a typo. Think about how someone who doesn't know the title would ask for it. Whatever is typed must not leave the page.”
2. **Ask it to test the result.** “Make up twenty searches like the ones people would do, try them and show me the ones that fail.”
3. **Test it with someone else.** They are told what to find, but not its title, and what they type is observed. Anything they cannot find is passed on to the AI: “They typed ‘whose turn is it’ and the raffle doesn't come up.”

When a new card is added, the AI should be asked for its synonyms too.

::: plegado When a list of synonyms is not enough {#significado}
With thousands of texts, or if they change every day, it is hard to foresee every word. There is another way, **search by meaning**: an AI model compares what the question means with what each text says, without any list.

In return, that model has to be downloaded or a server is needed. For a class or school website it is not usually worth it. If in doubt, the AI can be asked: “I have about three hundred texts. Are synonyms enough, or do I need to search by meaning? Tell me what changes for the people using the page and what I would have to maintain.”
:::

## Asking some documents: what a RAG is {#rag}

The best-known example is **[Gemini Notebook](https://notebook.google.com/)**, formerly called NotebookLM. It is given some documents, it is asked a question and it answers from them, with citations that lead to the original passage.

When there are many documents, [it extracts what matters most for that question and uses it to prepare the answer](https://support.google.com/gemininotebook/answer/16164461?hl=en). That is a RAG: **first it searches, then it answers**. The letters stand for “retrieval-augmented generation”.

{{esquema:rag}}

Knowing this helps to use it better:

- **A specific question works better** than a general one, because the search is more accurate.
- **Not finding something does not prove it is not there.** The question can be asked in other words.
- **Counting or going through everything is what it does worst.** Asked “how many times are mobile phones mentioned?”, it may count only the passages it has found.
- **It also makes mistakes.** Before accepting an answer, the citation should be opened and read.

The documents are uploaded to Google's servers: they must not contain student data, and there must be a right to use them.

## When a custom one is needed {#propio}

Gemini Notebook is almost always enough. The notebook [can be shared with a link](https://support.google.com/gemininotebook/answer/16322204?hl=en), and that link goes in the application or on the website. Anyone opening it needs a Google account.

A custom RAG makes sense in two cases: if the documents cannot leave the computer, or if the answer has to appear inside the application. Before starting, it is worth talking it over with the AI:

“I have the school's rules and documents as PDFs and I want people to be able to ask them questions. It must answer only with what they say, give the document and the page, and say it doesn't know if the answer isn't there. Don't do anything yet: tell me whether Gemini Notebook is enough, what I would gain with a custom one, how much it would cost each month and where the documents would go.”

If it is then created, there are three things to watch:

- **The answer is written by an AI**, and that service is usually paid for according to use. If the application is open to everyone, so is the spending: a limit has to be set.
- **The key to that service cannot go in the page**, because anyone could copy it. A server is needed to keep it.
- **It has to be tested with questions whose answer is known**, and also with one that is not in the documents, to see whether it admits it or makes up an answer.

If finding the passage is enough, without a written answer, a [search box](#sinonimos) will do: it is simpler, costs nothing and does not make up answers.
