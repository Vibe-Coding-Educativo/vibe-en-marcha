paso: 0
titulo: If something goes wrong
entrada: The most common problems—many of them raised in the Vibe Coding Educativo group—and what to tell the AI in each case.

## Describe the bug clearly

Almost every bug can be fixed by telling the AI what was done, what happened and what was expected. A screenshot helps a great deal. For example: “Clicking Next on the last exercise does nothing, whereas the summary should appear. What do you think is causing it?”.

If the explanation is not convincing, it is worth saying so. The AI can also be asked to check that everything else still works.

::: plegado Find the error message
With the app open on a computer, the “Console” tab is available by pressing F12. On some laptops, the Fn key must be pressed at the same time. The messages in red are errors and can be copied into the conversation with the AI even if their meaning is unclear.

{{captura:error-consola.webp|App open in the browser with the Console tab beside it and an error in red|The Chrome console, with the error that appears when a broken button is pressed.}}
:::

## When opening the app

::: plegado The page is blank {#blanco}
This usually happens after downloading an app that depended on the chatbot or website where it was created. It also happens when directly opening a project that needs to be built first, such as those from Google AI Studio.

{{prompt:blanco}}
:::

::: plegado Code appears instead of the app
The file was saved as plain text. Its name must end in .html, not .txt or .html.txt. Some cloud storage services do not open web pages, so the file must be downloaded; Google Drive has shown them running since December 2026. Other options for sharing it are listed in [Where to publish](publicar.html).
:::

::: plegado It works on one computer but not at school
The school network may block the website where the app is published or something the app loads from another website. It is worth testing it at school before the lesson.

**To find out what is happening:**

1. Open it on another school device connected to the same network. A phone using its own mobile data is no use for this test. If it works well there, the problem may be in the first device: try another browser on it.
2. If it fails on both, look at what happens. If the page does not open, the site where it is published may be blocked. If it opens with the layout broken or parts missing, something it loads from another website may be blocked.

**If it opens with the layout broken or parts missing:**

1. In the conversation where it was created, tell the AI: “On the school network, the layout of this app looks broken. Check whether it loads anything from other websites, such as fonts, styles or programs, and put it all inside the HTML file. If anything needs the internet to work, tell me”.
2. At home, download the new [HTML file](ayuda:html), disconnect the internet and drag the file into a newly opened [private window](publicar.html#probar-el-enlace-antes-de-darlo). It must look and work the same, except for anything the AI said needs the internet.
3. Reconnect the internet, [replace the published app](publicar.html#cambiar) with the new one and test it at school.

**If it does not open**, do not try to get round the block. There are two options:

- **Upload the file to the school’s virtual classroom**, as explained in [Where to publish](publicar.html#enlace). Everything must be inside the file: the same message to the AI can be used.
- **Ask whoever manages the network to allow the website.** Give them the address and explain what it is for.
:::

::: plegado Windows will not open the program at school {#windows-bloquea}
Windows, or whoever manages the computers, can stop unknown or unapproved programs from opening, such as one just created with AI. On school computers, do not try to get round the block, whether with .bat files or by turning off the protection.

**The simplest solution is not to need a program.** Many classroom activities can be a web page in a single [HTML file](ayuda:html), which opens in the browser without installing anything:

1. Explain it to the AI that created the program. For example: “On the school computers, Windows will not open this program. I want the same thing as a web page in a single HTML file, with nothing to install. Before doing it, tell me which features would be lost”.
2. Test the page on a school computer.
3. Get it to the students as explained in [Where to publish](publicar.html).

**If it has to be a program**, because it needs to do something on the computer that a page cannot, ask whoever manages the computers to review and approve it. It helps to explain what it is for and to give them the code.
:::

::: plegado It works on some classroom touchscreens but not on others {#pantallas}
Each screen may have a different browser, sometimes older than the one on the computer, and it is also operated by touch.

**As a quick workaround**, the app can be opened on a computer connected to the screen.

**To fix it:**

1. On the screen that fails, check which browser it has and its version. In Chrome for Android: three-dot menu > “Settings” > “About Chrome”.
2. Update it, if possible. Current versions of Chrome [need Android 10 or later](https://support.google.com/chrome/answer/95346?hl=en&co=GENIE.Platform%3DAndroid).
3. If it still fails, tell the AI the screen model, the browser, its version and what happens. For example: “On the classroom touchscreen I can’t drag the pieces with my finger, but on the computer I can. The browser is old and can’t be updated. Make it work there too”.
4. Test it on every screen model where it will be used.
:::

## When using it

::: plegado The AI-powered part has stopped working {#sin-ia}
An app that requests questions or answers from an AI only works inside the platform where it was created, or with a key that must not be published. The simplest approach is to include the content inside the app itself.

{{prompt:sin-ia}}
:::

::: plegado Text is unreadable in dark mode
The background changes with the device’s theme while the text does not, or vice versa. A possible prompt is: “In dark mode some text is unreadable. Check all colours in both themes and fix any with low contrast.”
:::

::: plegado It does not look right on a mobile phone
A screenshot from the phone can show what is cut off or too small. It helps to mention the phone model or its screen size.
:::

::: plegado It does not remember completed work
Many apps do not save progress, and some platforms, such as Google Sites, may block storage. To keep results without collecting data, the AI can be asked for a button to download progress as a file and another to load it again. If it is for the teacher to see, [handing in a summary](publicar.html#recoger) is enough.
:::

::: plegado The voice has the wrong accent or mispronounces words {#voz}
Each device and each browser has its own voices. That is why an app can sound right on a computer and have a different accent on a tablet.

1. **Tell the AI which variety is wanted**, in the conversation where the app was created. For example: “The voice reads with an American accent and in class we practise British English. Ask for a British English voice (en-GB), let users choose among those the device has and, if there is none, show a notice instead of using another one.”
2. **Test the new version on the classroom devices**: press the listen buttons and hear every sentence through to the end. They should sound in the requested variety or, if the device does not have it, the notice should appear.
3. **If one word goes wrong**, ask for a change only in what the voice reads. For example: “The voice mispronounces this name. Spell it differently for the voice only, without changing what appears on screen.”
4. **If it still does not sound right, use recorded audio**, which sounds the same on every device, as explained below.

**Record the audio.** A voice identifies the speaker: it is best recorded by an adult who speaks that variety and knows where it will be heard, not by students.

1. Using the phone’s voice recorder, record one audio file per sentence.
2. Move the files to the computer, into the app’s folder, naming each with its sentence number: 1, 2, 3…
3. With a program that works in that folder, like those installed [on the computer](paso-3.html), say: “Use these recordings instead of the browser voice. The number of each file is that of its sentence.”
4. Test it: pressing to listen should play the recorded voice. If a sentence is wrong later, just record that file again with the same name.

**When publishing it**, the audio files must go too: upload the whole folder or, if it has to be a single file, ask the AI to embed them in the HTML.

**For Catalan**, the audio can be created without recording anything, with the [Matxa demo](https://huggingface.co/spaces/projecte-aina/matxa-alvocat-tts-ca), from Projecte Aina. It is free, for non-commercial use only, and has Central, Valencian, Balearic and North-Western voices. The text is sent to that website, so it must not include student data. The page is in English: choose the variety under “Accent”, type the text (up to 500 characters) in “Input text” and press “Submit”. Listen to the audio and, if the player allows downloading it, use it like the recordings.
:::

## When publishing it

::: plegado It worked in Google AI Studio but not on GitHub {#estatica}
Some apps have to be built before publishing, and others need a server. GitHub Pages only hosts ready-to-serve static pages. An AI that can work with files can help, as [on the computer](paso-3.html) or [in the terminal](paso-4.html):

{{prompt:estatica}}

If a link is enough and a personal Google account is being used, another option is to try [publishing it from Google AI Studio](publicar.html#ai-studio), with nothing to prepare.
:::

::: plegado Changes do not appear on the website
Publishing can take a few minutes, and the browser may still show the older version. The page can be tested in a [private window](publicar.html#probar-el-enlace-antes-de-darlo). If the changes are still missing, the AI can check whether the latest version has been published.
:::

## When working with the AI

::: plegado Fixing one thing breaks another {#atasco}
This is a sign that it is worth going back to the last working version and asking for changes one at a time, as explained in [Talking with the AI](conversar.html#repetir). To notice it in time, it helps to [repeat the same tests after every change](conversar.html#comprobar-cambios).

{{prompt:atasco}}
:::

::: plegado It forgets what it was asked {#olvida}
In a very long conversation, the AI may summarise the earlier part and lose a condition set at the start.

**In a chat:**

1. The AI is asked: “Make a list of what we have decided and of the conditions I have given you”. The list is checked and anything missing is added.
2. The latest version of the app that works is downloaded.
3. A new conversation is opened, that file is attached and the list is pasted.

**With a program that works in a folder** ([on the computer](paso-3.html) or [in the terminal](paso-4.html)), the conditions are written down in a file that the AI reads when it starts. It is enough to say: “Note these conditions in the project instructions, so they are always taken into account”. It is worth checking that they are all there.
:::

::: plegado It refuses to do one part for safety reasons {#se-niega}
The AI’s safety checks also make mistakes and can stop something harmless. There is no need to make up excuses or disguise the request: it just has to be explained well. If the problem is that [student data](publicar.html#datos) is collected, it is better to change what is being asked for.

1. **Ask what is going on**, in the same conversation: “Which part can’t you do, and why? What can you do to achieve the same thing?”.
2. **Say what it is for**: the subject, the age of the students and what they are going to learn. For example: “It is so that 15-year-old students can recognise the dangers in the laboratory and know how to avoid them. I don’t need to know how any substance is prepared”.
3. **Remove whatever is not needed** and ask again. If it still refuses, open a new conversation, attach the app file, if there is one already, and explain what is missing.
4. **Try another AI**, in the same way. What one will not do, another may.

Once that part is done, the whole app is tested. If several refuse, it is best to change what is being asked for.
:::

::: plegado The usage limit has been reached
Free plans—and paid ones too—have limits that reset on their own after a few hours or days. It is possible to wait or continue with another AI by giving it the app’s files and explaining what is left to do. That is why it pays to [save every working version](conversar.html#repetir).

On Claude’s paid plans, [“Settings > Usage”](https://support.claude.com/en/articles/9797557-usage-limit-best-practices) shows when the limit resets. [Claude](https://support.claude.com/en/articles/17007452-what-is-a-limit-reset) and [Codex](https://help.openai.com/en/articles/20001498-how-resets-work-in-codex) occasionally offer a free reset on some plans. It is worth checking the usage section for one: it has to be activated by hand, and it expires.

Switching programs with the same account does not always help: [Claude and Claude Code](https://support.claude.com/en/articles/11145838) share the same limit and, on some plans, so do [ChatGPT and Codex](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan).

**To make it last longer:**

- **Use one conversation per app.** The longer it is, the more it uses. If it grows very long and there is more to do on the same app, open another conversation with the latest version of the file and [a list of what has been decided](#olvida).
- **Talk about the idea first**, and ask for the app once it has been decided.
- **Explain each change fully in a single message**: what happens and what was expected. That way, no extra messages are needed to clarify it.
- **Choose the model, where possible**, because it also affects usage. The most capable one is for creating the app or solving a difficult problem; a lighter one is for text, colours and finishing touches.
- **Before paying for a bigger plan**, note down how many times the limit runs out over a couple of weeks.

Any agents that are running also use up the limit: see [Monitor the remaining usage allowance](agentes-cuidados.html#credito).
:::

::: plegado The response cuts off halfway through
The first step is to type “continue”. If the file ends up incomplete, the AI can be asked for the full file. When this happens often, the app has grown too large for a chat and it is worth moving to [a program on the computer](paso-3.html).
:::

## If it still cannot be solved

Questions can be posted in the [Vibe Coding Educativo Telegram group](https://t.me/vceduca). It helps to mention which AI built the app, what is happening and where it can be viewed.
