paso: 0
titulo: Starter ideas
entrada: For anyone unsure what to build. Each idea comes with a prompt to get started. What fits it to each group is the conversation that follows.

## Choose an idea

The prompt can be copied into a chatbot, as in [step 1](paso-1.html), or used in any of the other steps. The result is a starting point: the next step is to test it and [keep talking with the AI](buenas-practicas.html#conversar).

Each idea includes the app produced from that prompt so it can be tried out first. With a different AI, or on another run, the result will vary.

{{ideas}}

## Adapt an existing app {#adaptar}

Starting from a finished app is often quicker. The twelve on this page can be used, as can any other whose licence allows it. The app is opened, saved with Ctrl + S (Cmd + S on a Mac) and attached to the chatbot, explaining **a single change** in one's own words. These prompts are examples:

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

::: plegado The app is on GitHub {#de-github}
Ctrl + S can leave some of its files out. It is better to download the whole project.

1. **Go to its [repository](ayuda:repositorio).** If the app's address is “name.github.io/app”, it is usually at “github.com/name/app”.
2. **Check the [licence](ayuda:licencia)**, which GitHub usually shows near the top of that page. It says what can be done and on what conditions, such as crediting the author. If it does not appear there, it may be stated in the app itself or in the text on that page. If there is no licence, a version of one's own cannot be published without asking permission.
3. **Download it** with the “Code” > “Download ZIP” button and unzip it into a new folder.
4. **Open that folder** with the program from [step 3](paso-3.html) and explain the change. For example: “Read this app and tell me what its licence allows. Then add French without removing the languages it has, including in the buttons, messages and exercises. Test it and tell me what you have changed”. If it is a single HTML file, it can also be attached to a chatbot.
5. **[Publish the new version](publicar.html)**, stating in it which app it is based on, who made it and under what licence.
:::

::: plegado For practice: one change, from start to finish {#practicar}
This is a way to rehearse the conversation with an app that already works, without needing an original idea first.

1. **Look for something to improve.** Open [“Place inventions in chronological order”](https://vibe-coding-educativo.github.io/vibe-en-marcha/aplicaciones/es/cronologia.html), place all six cards, two of them wrong on purpose, and press “Comprobar” (Check). The correct order and the dates appear straight away, with no second attempt to put it right.
2. **Explain it and ask for an opinion.** Save the app, attach it to a chatbot and describe the problem in everyday words. For example: “When they get it wrong, they see the solution straight away and don't think again. What would you do? Don't change anything yet”.
3. **Decide.** Choose one of its suggestions, or disagree and say why, as in “If you point out the wrong ones, they don't have to work out which they are. Just say how many there are”. Then ask for that change only.
4. **Check.** [Download the new version](paso-1.html#descarga), open it and test three cases: everything right first time, a wrong answer followed by a correct one, and two wrong answers in a row.

After the first wrong answer, it should be clear that something is wrong, but without showing the correct order, and there should be another attempt. The explanation with the dates comes at the end. If that is not what happens, tell the AI what was seen and what was expected.

The process is the same with an app of one's own.
:::

## Start from your own teaching material {#material}

A worksheet or a set of notes can become an interactive activity. The document is attached to the chatbot with this prompt:

{{prompt:material}}

The exercise statements and solutions must then be compared with the original, because the AI may change them. The document must not contain names, marks or other student data, and it must be the teacher’s own or have a licence that allows adaptation.

::: plegado Start from a spreadsheet {#hoja}
A spreadsheet already used for class, even an awkward one, is also a good starting point. The AI is given a copy with made-up data.

1. **Prepare the copy.** A copy of the spreadsheet is made and the original is left untouched. In the copy, the real data is deleted, including any in other tabs and in comments, and five or six made-up rows are entered under the same columns. The formulas stay.
2. **Explain what it is used for.** The copy is attached to a chatbot, along with an explanation of what is awkward about it. For example: “I use this spreadsheet to share out the lab materials and I always make mistakes adding up. What would a simple page for doing this on a tablet look like? The data is made up”.
3. **Ask for the first version** once the idea is clear, in a single HTML file. It is [downloaded](paso-1.html#descarga) and opened on the computer. To use it on a tablet, it is best to [publish it](publicar.html) and open it with the link.
4. **Check the results.** The made-up data from the copy is entered in the app, and two or three results are compared with those in that copy. They must match. If they do not, the AI is told what came out and what was expected.
5. **See whether it saves what is entered**, before giving up the spreadsheet. A page can lose it when closed. The AI is asked whether it saves the data and where, and this is checked with the made-up data: the app is closed and opened again to see whether the data is still there.

**Students' marks, educational needs and other real data are never given to the AI in any form**, nor typed into the chat's preview. Replacing the name with a number is not enough if it is still possible to tell whose row is whose. If the finished app is going to use that data, it is essential to find out first whether it sends it to a server, which [must be authorised by the school](publicar.html#privacidad).
:::

### The same worksheet, to fill in on screen {#rellenar}

When the aim is not a game but the usual worksheet with spaces to write in:

1. The worksheet (PDF, document or photo) is attached to a chatbot and the request is made in one's own words. For example: “Turn this worksheet into a web page for students to fill in on screen, in a single HTML file that works offline and is easy to read on a phone. Keep the questions and their order. Do not correct or mark anything. At the end, add a button to save it as a PDF or print it with the answers shown in full. Do not ask for a name or send anything over the internet.”
2. The [file is downloaded](paso-1.html#descarga), opened in the browser and compared with the original worksheet. It is then filled in completely, including a long answer or two, and the button is pressed to check that everything can be read in the PDF.
3. It is [published](publicar.html) and tested on the students' devices. Each student saves their PDF and [hands it in through the virtual classroom](publicar.html#recoger), where it is already clear who they are. If the button does not work on a device, a screenshot will do.

Answers may be lost if the page is closed before the PDF is saved. It is worth telling the class.

## Come up with an original idea

The best ideas start from a specific difficulty in class:

- **Something hard to grasp** because it cannot be seen: a simulation in which a value can be changed and the result observed.
- **Something that needs practice** with instant feedback: exercises that explain mistakes.
- **A recurring classroom task**: assigning turns, timing activities or forming groups.
- **Something that has to be seen from several sides**: a three-dimensional (3D) figure that turns with a finger, such as a geometric solid, a molecule or the relief of a landscape. There is [an example](#ejemplo-3d) further down.

The idea does not need to be clear from the start. The difficulty can be explained to the AI and the idea worked out together, as in [this conversation](buenas-practicas.html#conversar).

{{prompt:idea-propia}}

::: plegado A 3D example: figures that can be turned {#ejemplo-3d}
Any chatbot able to generate web pages will work. At first it is best to ask for a few simple figures, as in this prompt, which is only a starting point:

“Create an activity for 12-year-old students to match a geometric solid with its views. Show in 3D, one at a time, a cube, a triangular prism, a square-based pyramid and a cylinder, which can be turned with the mouse, a finger or the arrow keys. Include six challenges: a flat drawing of one view appears, from above, from the front or from the side, and the figure has to be turned until it looks like that. When students check their answer, say whether it is correct; if it is not, give a hint and allow another attempt, and then explain the solution. Draw the figures without loading anything from other websites. Build it as a single-file HTML page that works on its own in the browser, on both a computer and a mobile phone, and neither asks for nor stores personal data.”

1. **Create it.** Copy the prompt and paste it into the chatbot, or explain the idea in one's own words. The result should be a page with a figure that turns and a drawing of the view to be found.
2. **Test it on the computer.** [Download](paso-1.html#descarga) it and open it in the browser. Turn the figures with the mouse and with the arrow keys, and do one challenge right and another wrong. If the answer is right, the app should say so; if not, it should give a hint and allow another attempt.
3. **Test it on the oldest device that will be used.** 3D is more demanding than an ordinary page and the movement may be jerky. To open it on a tablet or phone, it is best to [publish it](publicar.html) and use the link. There, turn the figures with a finger.
4. **Keep talking.** Tell the AI what was seen. For example: “When I turn it with my finger it moves too fast”, or “On the tablet the movement is jerky. Draw the figures in a simpler way, without changing the challenges”.

With other topics, such as a molecule or a landscape, the figure must also be compared with a reliable source, because the AI may get the shape wrong.
:::

The [Vibe Coding Educativo resource repository](https://vibe-coding-educativo.github.io/app_edu/) also has apps created by other teachers for inspiration.

## Find or ask {#encontrar}

If a website already has many cards, or if some documents need to answer questions, [Search and ask](buscar-y-preguntar.html) explains how to ask for a search box that understands synonyms and what a [RAG](ayuda:rag) is, such as Gemini Notebook.
