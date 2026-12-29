paso: 0
titulo: Adapt an app
entrada: Starting from a finished app is often quicker than starting from scratch.

## Ask for a change {#adaptar}

The ones in [Starter ideas](ideas.html) can be used, as can any other whose licence allows it. The app is opened, saved with Ctrl + S (Cmd + S on a Mac) and attached to the chatbot, explaining **a single change** in one's own words. These prompts are examples:

::: plegado Change the age
{{prompt:adaptar-edad}}
:::

::: plegado Add hints
{{prompt:adaptar-pistas}}
:::

::: plegado Add difficulty levels
{{prompt:adaptar-dificultad}}
:::

::: plegado Use other exercises
{{prompt:adaptar-ejercicios}}
:::

::: plegado Change the language
{{prompt:adaptar-idioma}}

**If one does not know that language well**, it is worth checking the translation before publishing the app: AI can be wrong even when it sounds very sure.

1. **Ask for a second review.** [Download](paso-1.html#descarga) the translated version and attach it to another AI, or at least to a new conversation. Say, for example: “Check the French in this app, including the buttons, hints and error messages. List anything that is wrong or sounds odd, tell me in English what each sentence means and how you would change it. Don't change anything yet”. With the list to hand, decide what to change, ask for it and download the new version.
2. **Test the whole app in that language.** Open it and use it with right and wrong answers. Translated text can take up more room than the original: check that nothing is cut off, also with the window narrowed, as on a phone. If answers are typed, check that the correct ones are accepted, with their accents and punctuation.
3. **Ask someone who speaks the language to use it**, such as another teacher or a family, and tell the AI what they find wrong. This is the most valuable check: another AI's review does not replace it.

If nobody who speaks the language has checked it, ask the AI to say so in the app itself, for example with “Translated with AI, not checked by a speaker”.
:::

::: plegado Make it easier to read
{{prompt:adaptar-lectura}}
:::

After each change, it is worth testing a correct answer, a wrong answer followed by a correct one, and two wrong answers in a row. This shows whether the change works and whether everything else is still the same.

## The app is on GitHub {#de-github}

Ctrl + S can leave some of its files out. It is better to download the whole project.

1. **Go to its [repository](ayuda:repositorio).** If the app's address is “name.github.io/app”, it is usually at “github.com/name/app”.
2. **Check the [licence](ayuda:licencia)**, which GitHub usually shows near the top of that page. It says what can be done and on what conditions, such as crediting the author. If it does not appear there, it may be stated in the app itself or in the text on that page. If there is no licence, a version of one's own cannot be published without asking permission.
3. **Download it** with the “Code” > “Download ZIP” button and unzip it into a new folder.
4. **Open that folder** with a [program on the computer](paso-3.html) and explain the change. For example: “Read this app and tell me what its licence allows. Then add French without removing the languages it has, including in the buttons, messages and exercises. Test it and tell me what you have changed”. If it is a single HTML file, it can also be attached to a chatbot.
5. **[Publish the new version](publicar.html)**, stating in it which app it is based on, who made it and under what licence.

## For practice: one change, from start to finish {#practicar}

This is a way to rehearse the conversation with an app that already works, without needing an original idea first.

1. **Look for something to improve.** Open [“Place inventions in chronological order”](https://vibe-coding-educativo.github.io/vibe-en-marcha/aplicaciones/es/cronologia.html), place all six cards, two of them wrong on purpose, and press “Comprobar” (Check). The correct order and the dates appear straight away, with no second attempt to put it right.
2. **Explain it and ask for an opinion.** Save the app, attach it to a chatbot and describe the problem in everyday words. For example: “When they get it wrong, they see the solution straight away and don't think again. What would you do? Don't change anything yet”.
3. **Decide.** Choose one of its suggestions, or disagree and say why, as in “If you point out the wrong ones, they don't have to work out which they are. Just say how many there are”. Then ask for that change only.
4. **Check.** [Download the new version](paso-1.html#descarga), open it and test three cases: everything right first time, a wrong answer followed by a correct one, and two wrong answers in a row.

After the first wrong answer, it should be clear that something is wrong, but without showing the correct order, and there should be another attempt. The explanation with the dates comes at the end. If that is not what happens, tell the AI what was seen and what was expected.

The process is the same with an app of one's own.
