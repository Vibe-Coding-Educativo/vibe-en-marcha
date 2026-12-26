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

## Start from your own teaching material {#material}

A worksheet or a set of notes can become an interactive activity. The document is attached to the chatbot with this prompt:

{{prompt:material}}

The exercise statements and solutions must then be compared with the original, because the AI may change them. The document must not contain names, marks or other student data, and it must be the teacher’s own or have a licence that allows adaptation.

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

The idea does not need to be clear from the start. The difficulty can be explained to the AI and the idea worked out together, as in [this conversation](buenas-practicas.html#conversar).

{{prompt:idea-propia}}

The [Vibe Coding Educativo resource repository](https://vibe-coding-educativo.github.io/app_edu/) also has apps created by other teachers for inspiration.
