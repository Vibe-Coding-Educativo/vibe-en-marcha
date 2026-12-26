paso: 0
titulo: Best practices
entrada: Habits that save time and prevent problems. They apply across all five steps.

## Talking with the AI {#conversar}

**A prompt is for getting started; the app is made in conversation.** The AI knows the technical side, and each teacher knows their own group. Talking brings the two together, and that does not fit into a text written in advance.

This conversation is real. It was held in Spanish with Claude for this guide, without using any template. The AI's replies are abridged.

{{dialogo}}

{{captura:dialogo-tabla.webp|Table with four cells: large and small objects that float, and large and small objects that sink|The last screen, after the conversation. The first version only had two lists: objects that float and objects that sink.}}

{{boton:Open the app|../aplicaciones/es/flota.html}}

Four things moved it forward, and they apply to any other conversation:

- **Describing the difficulty, not the app.** The idea came out of the conversation.
- **Asking for an opinion.** The AI suggested three options, said which it preferred and asked how the app would be used.
- **Ruling something out, with a reason.** A graph that was too hard for that age was dropped before it was built.
- **Testing and sharing doubts.** One question about what the class might understand changed the objects and the final screen.

Deciding matters too: the AI makes suggestions, sometimes very confidently, and the person accepts, changes or rejects them. An app made this way corresponds to [level 4 of the MIAE](evaluar.html#miae), co-creation.

### Making it look good too {#bonita}

No special AI or design skills are needed: any chatbot will do, such as those in [step 1](paso-1.html). If nothing is said about how the app should look, the design may turn out much like many others. This is also something to talk about:

1. **Say who it is for and what mood it should have**: “Make it visually attractive, for 8-year-old students, like an illustrated storybook”.
2. **Ask for several designs before choosing**: “Show me three different styles for the first screen”.
3. **Show it an example.** Attach a screenshot of an appealing page and say what makes it work: the colours, the typeface or the layout. The style can be borrowed, but not the images or logos.
4. **Describe what is on the screen**, and ask for changes one at a time: “Everything looks equally important” or “The buttons look dull”.
5. **Look at it on a phone** and check that the text is easy to read against the background.

::: plegado Find out more: pointing to what needs changing on the screen {#senalar}
Google AI Studio, the website used in [step 2](paso-2.html), has an [“Annotation mode”](https://aistudio.google.com/docs/aistudio-build-mode): it lets the user highlight part of the app and describe the change they want.
:::

## Iterate until it works well {#repetir}

Hardly any app turns out right on the first try. The first version shows the idea working; the following ones turn it into something ready for the classroom. **The key is to iterate methodically.**

{{ciclo}}

- **Testing as students would.** This includes giving wrong answers, leaving blanks, clicking twice, going all the way to the end and opening the app on a mobile phone.
- **Discussing one change at a time.** With five changes at once, it is hard to tell which one broke something.
- **Describing what happens and what was expected.** “It doesn’t work” does not help; “clicking Next on the last exercise does nothing, whereas the summary should appear” does. Pasting a screenshot also helps.
- **Saving each working version** before asking for the next change.
- **Knowing when to stop.** The app is finished when it works for class, not when it is perfect.

### A real example

{{ejemplo-iteracion}}

### From the idea to the classroom {#aula}

1. **Choose a specific difficulty**, such as comparing fractions. It should be possible to say in one sentence what will be learned.
2. **Explain it to the AI**, discuss what it could be like and create the first version, as in [step 1](paso-1.html).
3. **Test a correct answer and a wrong one.** In both cases, it must be clear what has happened.
4. **Discuss a single problem with the AI**, for example that it gives the solution after the first mistake, and decide on the change.
5. **Repeat the tests** and [check that the content is correct](evaluar.html).
6. **[Get the link](publicar.html#enlace)** and open it from outside the author’s own account.
7. **Save a copy of the file** to be able to continue another day.

### When the AI misses the mark

If the bug is still there after two or three attempts, pushing the same request usually makes it worse. It is better to go back to the last working version and ask for a different approach, or start a new conversation with the app and a clear description of the problem.

{{prompt:atasco}}

## Before starting

- **Thinking about the activity first**: what students need to learn, how much time is available and what they should see when they make a mistake.
- **Being specific instead of assigning a role.** There is no need to start with “act as an expert”: explaining what students will do and what should happen when they get an answer wrong produces a better result.
- **Starting small.** A small working activity is easier to expand than a large half-finished one.
- **Checking whether one already exists.** The [resource repository](https://vibe-coding-educativo.github.io/app_edu/) may already have an app that fits or can be adapted.

## While building

- **Checking the content personally.** AI presents correct and incorrect information with the same confidence.
- **Keeping student data out of both the prompt and the files.**
- **Looking out for anything that was not requested**: sign-ups, counters or connections to external services.
- **Checking usability** with a keyboard, with large text and without relying on colour alone.
- [**Install only trusted extensions.**]{#skills} Skills are instructions added to the AI, which simply follows them. Some are fake: in December 2026, the security company JFrog [found around 10,000](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/) built to steal passwords on Windows. It is best to install them from the author’s own website, without relying on download counts, and to reject any that ask to run something on installation.

{{prompt:revisar}}

## Evaluate it with VCER {#vcer}

VCER (responsible educational vibe coding) is an evaluation carried out by an AI to find out whether an app is suitable for the classroom. It reviews ten aspects, including content, personal data, functionality, accessibility and licence, and ends with a result: recommended, needs improvement or not recommended.

1. **Open a new conversation**, preferably in a different AI from the one that built the app, so that it does not simply approve its own work.
2. **Attach two files**: the app’s [HTML file](ayuda:html) and the [evaluation file]({{vcer-md}}), which contains the instructions for the AI.
3. **Send this prompt**:

{{prompt:evaluar}}

4. **Request the improvements suggested in the report**, one at a time, and evaluate again.

AI can make mistakes, so the content is always checked by someone who knows the subject. [Evaluate and declare](evaluar.html#vcer) has the details, with a real example.

## Before using it in class

- **Testing the app on school devices** and on the school network, which may block certain websites.
- **Asking someone else to try it** without explaining anything: wherever they hesitate, something is missing.
- **Having a backup plan** in case it does not work on the day.
- **Checking the ten recommendations** in [Responsible Vibe Coding](https://vibe-coding-educativo.github.io/vibe-responsable/en/guia.html) before publishing it.
