paso: 0
titulo: Talking with the AI
entrada: How to get from a first prompt to the app that is needed, with a real example.

## A real conversation {#conversar}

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

## Iterate until it works well {#repetir}

Hardly any app turns out right on the first try. The first version shows the idea working; the following ones turn it into something ready for the classroom. **The key is to iterate methodically.**

{{ciclo}}

- **Testing as students would.** This includes giving wrong answers, leaving blanks, clicking twice, going all the way to the end and opening the app on a mobile phone.
- **Discussing one change at a time.** With five changes at once, it is hard to tell which one broke something.
- **Describing what happens and what was expected.** “It doesn’t work” does not help; “clicking Next on the last exercise does nothing, whereas the summary should appear” does. Pasting a screenshot also helps.
- **Saving each working version** before asking for the next change. In a chat, [download](paso-1.html#descarga) the file and rename it with a number: “fractions-1.html”, “fractions-2.html”… To go back, open a new conversation, attach the last version that worked and tell the AI: “Carry on from this version”, along with the change that is wanted. With a program that works in a folder ([on the computer](paso-3.html) or [in the terminal](paso-4.html)), ask the AI to save a copy before each change and, if something goes wrong, to go back to the previous one.
- **Always repeating the same tests.** Three or four things that must hold true are written down and checked after every change, [including those unrelated to it](#comprobar-cambios).
- **Knowing when to stop.** The app is finished when it works for class, not when it is perfect.

::: plegado Check that nothing else has broken {#comprobar-cambios}
Some bugs do not show when the app is opened, such as a wrong count of correct answers. A short list helps to find them before class.

1. **Write the list.** For fractions practice, for example: the first mistake brings up a hint; the second, the explanation; the summary counts the correct answers properly; the app can be used on a mobile phone.
2. **Save the working version** before asking for the change, [as explained above](#repetir).
3. **Go through the whole list after the change.** Open the new version and test each point. To check the count, get two questions wrong on purpose and see whether the summary says the same. If something no longer holds true, go back to the saved version and ask for the change in a different way.
4. **Ask for a second review, if the app is long or calculates results.** In another AI, or at least in a new conversation, attach both versions, paste the list and say what change was requested. For example: “Here are two versions of an app, the previous one and the new one, and the list of what it must do. I asked for the hint to be shown larger. Tell me what has changed, whether there is any change I did not ask for, which points on the list are not met and which ones you could not check. Don't fix anything”.
5. **Test by hand whatever the AI could not check**, as well as any bugs it points out. This review does not find everything either: even if it points out nothing, a bug may remain.
:::

::: plegado A real example: a hint instead of the solution {#un-ejemplo-real}
{{ejemplo-iteracion}}
:::

::: plegado From the idea to the classroom: the whole process in seven points {#aula}
1. **Choose a specific difficulty**, such as comparing fractions. It should be possible to say in one sentence what will be learned.
2. **Explain it to the AI**, discuss what it could be like and create the first version, as [in a chat](paso-1.html).
3. **Test a correct answer and a wrong one.** In both cases, it must be clear what has happened.
4. **Discuss a single problem with the AI**, for example that it gives the solution after the first mistake, and decide on the change.
5. **Repeat the tests** and [check that the content is correct](evaluar.html).
6. **[Get the link](publicar.html#enlace)** and open it from outside the author’s own account.
7. **Save a copy of the file** to be able to continue another day.
:::

::: plegado When the AI misses the mark: what to do if the bug is still there {#cuando-la-ia-no-acierta}
If the bug is still there after two or three attempts, pushing the same request usually makes it worse. It is better to go back to the last working version and ask for a different approach, or start a new conversation with the app and a clear description of the problem.

{{prompt:atasco}}
:::

## Making it look good too {#bonita}

No special AI or design skills are needed: any chatbot will do, such as those listed in [In a chat](paso-1.html). If nothing is said about how the app should look, the design may turn out much like many others. This is also something to talk about:

1. **Say who it is for and what mood it should have**: “Make it visually attractive, for 8-year-old students, like an illustrated storybook”.
2. **Ask for several designs before choosing**: “Show me three different styles for the first screen”.
3. **Show it an example.** Attach a screenshot of an appealing page and say what makes it work: the colours, the typeface or the layout. The style can be borrowed, but [not the images](imagenes.html) or logos.
4. **Describe what is on the screen**, and ask for changes one at a time: “Everything looks equally important” or “The buttons look dull”.
5. **Look at it on a phone** and check that the text is easy to read against the background.

::: plegado Find out more: pointing to what needs changing on the screen {#senalar}
Google AI Studio, one of the websites for [creating with nothing to install](paso-2.html), has an [“Annotation mode”](https://aistudio.google.com/docs/aistudio-build-mode): it lets the user highlight part of the app and describe the change they want.
:::
