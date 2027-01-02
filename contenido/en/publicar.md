paso: 0
titulo: Where to publish
entrada: For sharing an app that has already been tested. The right place depends on who needs to access it and how long it should stay online.

## Get a link for students {#enlace}

::: paso
### Upload the app

**Before uploading it**, in the conversation where it was created, the AI is asked to check what data the app requests and where it sends it. [This example prompt](#privacidad) can be copied: it asks for a list, without changing anything. If something needs correcting, the AI is asked to do it there, and the corrected version is uploaded.

- **If the school has a virtual classroom**, the simplest option is to upload the file there, in [Moodle](#moodle) or [Classroom](#classroom). No other account is needed and only authorised people have access.
- **If it does not**, [Netlify Drop](#netlify) gives a link when the folder is dragged in. Anyone with the link can open the app.
- **If it was created in Google AI Studio** with a personal account, [it can be published from there](#ai-studio), without downloading it.
- **For a quick trial**, [the chatbot’s link](paso-1.html#compartir) is enough, if it offers one. It may require an account.
:::

::: paso
### Test the link before sharing it

The link is tested in a **private window**, which is a browser window with no accounts signed in: it shows what another person will see. In Chrome, on a computer, it opens with Ctrl + Shift + N (Command + Shift + N on a Mac) and is called an “Incognito window”. In other browsers, it can be found in the menu.

The link is pasted there, followed by Enter. It is then opened on a mobile phone too. The activity must appear and work, without showing the conversation with the AI or any personal data. If sign-in is required, students will have to sign in too.
:::

## Choose another platform

| What is needed | Where | Advantage | Limitation |
|---|---|---|---|
| **A trial with a group today** | The share link from the chatbot or app-building website | Instant | Depends on that platform, which may not offer a link or may require an account to open it |
| **Access for students at the school** | The virtual classroom, such as Moodle or Classroom | Stays alongside the rest of the course | Visible only to people with access to the course |
| **A lasting public website** | [GitHub Pages](github.html) | Free, and keeps previous versions in case one is needed again | On a free account, the files are public |
| **A public website without GitHub** | [Netlify Drop](https://app.netlify.com/drop) | Dropping the folder generates a link | An account is needed: without one, the page asks for a password and lasts an hour |
| **Sharing an existing ZIP file (several files bundled into one) or eXeLearning file** | [Visor Web-ZIP](https://visor-webzip.github.io/) | Shows what is inside via a link, without needing a website | The file must be hosted somewhere public, such as cloud storage |

There are many others, such as [Codeberg Pages](https://codeberg.page), run by a non-profit association, or [Cloudflare Pages](https://pages.cloudflare.com). When in doubt, **for something intended to last for years, GitHub Pages is a solid choice**: more than half of the apps in the [Vibe Coding Educativo resource repository](https://vibe-coding-educativo.github.io/app_edu/) are published there.

{{boton:Publish with GitHub, with AI’s help|github.html}}

## How it is done

::: plegado Uploading it to a Moodle virtual classroom {#moodle}
1. Edit mode is turned on in the course.
2. A “File” resource is added to the chosen section.
3. The name is entered and the [HTML file](ayuda:html) is dragged into the files box.
4. In the appearance options, “Open” makes it fill the whole window.
5. The resource is saved and tested with the student role.

{{captura:moodle-recurso.webp|Moodle window for adding an activity or resource, with “Archivo” (File) highlighted|Moodle: with edit mode on, the “+” button in the section opens this window. “File” (“Archivo” in the image) is chosen.}}

{{captura:moodle-apariencia.webp|Resource settings in Moodle: the uploaded file and, under Appearance, the “Abrir” (Open) option highlighted|Moodle: the file is already in the box and, under “Appearance”, “Open” (“Abrir” in the image) has been chosen.}}

If the app has several files, the ZIP is uploaded, unzipped there, and “index.html” is set as the main file.
:::

::: plegado Adding it to Google Classroom {#classroom}
1. An assignment or material is created and, under “Attach”, “Upload” is chosen.
2. The [HTML file](ayuda:html) is added and left on “Students can view file”.
3. It is posted, opened and checked to make sure the activity appears.

{{captura:classroom-adjuntar.webp|A Classroom material with the HTML file attached and the “Subir” (Upload) and “Publicar” (Post) buttons highlighted|Classroom: “Upload” (“Subir”) attaches the file, which appears below the description. Then “Post” (“Publicar”) is clicked.}}

Since December 2026, [Drive shows the app running](https://workspaceupdates.googleblog.com/2026/12/preview-html-files-natively-in-google-drive.html) instead of its code. Everything has to be [in a single file](imagenes.html#comprobar), which the AI can be asked for. Google announced this for the web browser, so it needs testing on a phone first. If it does not display properly, a link can be attached instead, such as the one from [Google Sites](#sites).
:::

::: plegado Adding it to Google Sites {#sites}
1. The HTML file is uploaded to Google Drive and opened.
2. Under “Open with”, “Google Sites” is chosen. This creates a site with the app inside.
3. “Publish” is clicked, and the site is made visible to anyone or only to certain people.
4. The link is copied. It also works in Classroom.

{{captura:drive-sites.webp|An app open in Google Drive, with the “Abrir con” (Open with) menu expanded and “Google Sites” highlighted|Google Drive: the app already works when the file is opened, and “Open with” takes it to Google Sites.}}

{{captura:sites-publicar.webp|Google Sites publishing window, with who can view the site and “Publicar” (Publish) highlighted|Google Sites: the end of the address is typed at the top. “Manage” (“Gestionar”) sets who can view the site.}}

If the site already exists, [the app is embedded in one of its pages](https://support.google.com/sites/answer/90569?hl=en): “Insert”, then “Embed”, then “Embed code”, where the full code is pasted.

When it is opened again, the app may have forgotten what it saved. If that needs to be kept, the AI can be asked for a download button.
:::

::: plegado Publishing it with Netlify Drop {#netlify}
1. [Netlify Drop](https://app.netlify.com/drop) is opened with an account. Without one, the page asks for a password and is deleted after an hour.
2. The app folder is dragged into the frame. The main file must be called “index.html”.
3. The link is copied and opened in a [private window](#probar-el-enlace-antes-de-darlo). If the page does not appear, the project is private and has to be made public in Netlify.

{{captura:netlify-drop.webp|Netlify Drop page with a frame for dragging the project|Netlify Drop: the folder, ZIP or HTML file is dragged into the frame.}}

{{captura:netlify-enlace.webp|Netlify shows the address of the published page, with buttons to copy and open it|Netlify without an account: the link is on the right; the password and the time left are on the left. “Claim this site” saves it to an account.}}
:::

::: plegado Publishing it from Google AI Studio {#ai-studio}
It is free and does not ask for a card, with a maximum of 10 published apps. A personal Google account is needed: school or work accounts (Google Workspace) cannot publish for free, and [neither can some personal ones](https://aistudio.google.com/docs/aistudio-deploying).

1. With the app open, “Publish” is clicked at the top right (it may appear in another language, such as “Publicar”).
2. If “Get started” appears, it is clicked and confirmed with “Continue”. If “Continue with free URL” appears, that option is chosen.
3. “Publish your app” is clicked, and the link appears when publishing finishes. Anyone with the link can open the app.

{{captura:web-publicar.webp|Google AI Studio top bar with the “Publicar” (Publish) button highlighted|Google AI Studio: the button is at the top right.}}

{{captura:web-publicar-empezar.webp|Google AI Studio panel with the “Get started” button highlighted|The first step in publishing. The conversation and the code stay private.}}

{{captura:web-publicar-sin-plan.webp|“You are not eligible for the Starter Tier” notice and a menu for choosing a Google Cloud project|If “You are not eligible for the Starter Tier” appears, that account cannot publish for free: to continue, Google asks for a paid project.}}

If the account does not allow it, the app can be [prepared for another platform](si-algo-falla.html#estatica).

**If the app has AI inside**, for example to make up questions, it is best not to publish it this way. [Google’s terms](https://aistudio.google.com/docs/terms) do not allow it if people under 18 are likely to use it. In addition, in the European Economic Area, Switzerland and the United Kingdom they require the paid service in order to offer it to other people, including adults. The simplest approach is to [include the content inside the app itself](si-algo-falla.html#sin-ia).
:::

::: plegado Changing it later without sharing a new link {#cambiar}
The app is changed in the place where it already is. Publishing it again from scratch creates another link and leaves two versions.

- **Moodle.** The same resource is edited: the old file is deleted, the new one is dragged in and the changes are saved. If there are several files, “index.html” is set as the main file again.
- **Classroom.** The assignment or material is edited, the old file is removed, the new one is added and the changes are saved. If it was posted to several classes, this is repeated in each one.
- **Google Sites.** The existing site is opened, without going through “Open with”, which creates another one. The old app is removed, [the new code is embedded](#sites) and “Publish” is clicked. If the two versions appear side by side for comparison, “Publish” is clicked again.
- **Netlify.** The existing project is opened and the new folder is dragged into the “Production deploys” area.
- **GitHub.** The AI is asked to do it, with the prompt in [Update the page](github.html#actualizar-la-pagina).

The usual link is then opened in a [private window](#probar-el-enlace-antes-de-darlo) to check that the change appears. In a virtual classroom, signing in will be necessary. If the previous version appears, [the update may take a few minutes](si-algo-falla.html#los-cambios-no-aparecen-en-la-web).
:::

## Working with student data {#datos}

The safest option is for the app not to ask for any. If data is needed, the first option that does the job is chosen:

1. **No data.** The app shows a summary and each student [hands it in through the virtual classroom](#recoger), where it is already clear who they are.
2. **Only on the device.** This suits a teacher’s notebook or planner. A device authorised by the school is used, and the AI is asked for two buttons: one to save an encrypted copy, which can only be opened with a password, and another to restore it. If the browser data is cleared, everything may be lost without that copy. Before the app is used for real, restoring a copy is tested with made-up data.
3. **Encrypted submissions.** With a program such as [OpenWorksheets](https://openworksheets.github.io/), the answers to a worksheet arrive in a file or link that can only be opened [with the teacher’s password](#entregas-cifradas).
4. **An online database or spreadsheet.** Only with the school’s authorisation. The spreadsheet [is never published to the web](#hoja-datos).

**Choosing an app that uses student data is not a decision for a teacher to make alone**: it can be [proposed to the school](#proteccion-datos). A code or a register number does not make data anonymous either, if it is possible to tell whose it is.

The app is always created and tested with [made-up data](material.html#hoja). Before it is used, the AI is asked [to check what data it requests and where it goes](#privacidad).

::: plegado Collect students’ work {#recoger}
No database is needed. At the end, the app shows a summary, and each student hands it in through the virtual classroom, where it is already clear who they are.

1. The AI is asked, for example: “At the end, show a summary with the answers and the attempts, and a button to save it as a PDF or print it. Do not ask for a name or send anything over the internet.”
2. It is tested on the devices that will be used. If the button does not work on one of them, a screenshot of the summary will do.
3. In Moodle or Classroom, an assignment that accepts files is created, and each student attaches their own.

In a fractions exercise, for example, the summary can show which questions needed a second try, which helps decide what to go over again. It is information for the teacher, not a mark given by the app.
:::

::: plegado Receive encrypted submissions with OpenWorksheets {#entregas-cifradas}
OpenWorksheets is a free, open-source program, by the same author as this guide, that turns a PDF or an image into an interactive worksheet. It does not receive the answers: each student sends their own to the teacher, preferably through the virtual classroom.

1. With the worksheet open in [the editor](https://openworksheets.github.io/editor.html), “File”, “Worksheet settings” and “Privacy & security” are clicked.
2. “Encrypt the submission file with the student's results” is ticked, a long password is typed under “Encryption password”, and “Save” is clicked. Without this step, submissions are not encrypted.
3. The password is written down somewhere safe. If it is lost, the submissions cannot be recovered.
4. The worksheet is then saved, from “File”, and the file is uploaded to Google Drive. As anyone will be able to open it there, it must not contain names or any other student data. In Drive, it is shared with “Anyone with the link” and that link is copied. In the editor, “Share”, an icon at the top right, is clicked, the link is pasted and “Generate link” is clicked. The resulting link is the one given to students.
5. The submissions received are opened on [the submissions page](https://openworksheets.github.io/entregas.html), with “Open submission files” and the password. The score and the answers appear.

{{captura:openworksheets-menu.webp|OpenWorksheets editor with the “Archivo” (File) menu open and “Ajustes de la ficha” (Worksheet settings) highlighted|OpenWorksheets: the settings are in the “File” menu (“Archivo” in the image).}}

{{captura:openworksheets-cifrar.webp|Worksheet settings in OpenWorksheets, under “Privacidad y seguridad” (Privacy & security), with the box for encrypting submissions and the password highlighted|OpenWorksheets: ticking the box brings up the place to type the password.}}

{{captura:openworksheets-compartir.webp|OpenWorksheets “Compartir con el alumnado” (Share with students) panel, with the “URL pública de la ficha” (Public worksheet URL) box and the “Generar enlace” (Generate link) button highlighted|OpenWorksheets: the “Share” icon (“Compartir”) opens this panel. The Google Drive link is pasted in and the one for students is generated.}}

{{captura:openworksheets-entregas.webp|OpenWorksheets submissions page with the “Abrir archivos de entrega (.owsub)” (Open submission files) button highlighted|OpenWorksheets: this button opens the files sent by students.}}

Encryption stops other people reading the answers, but it does not prove who wrote them: someone with technical knowledge could prepare a fake submission.
:::

::: plegado If a spreadsheet is used {#hoja-datos}
In Google Sheets, [“Publish to web”](https://support.google.com/docs/answer/183965?hl=en) can leave the spreadsheet in full view of anyone. It is not used with student data in any format, including CSV, which is a file with all the data in the table.

With [Apps Script](https://developers.google.com/apps-script/guides/web), Google’s system for programming its documents, the spreadsheet can stay private: the program opens it with its owner’s permission. For this reason, the AI is asked who can read the data through the app, who can write to it and whether anyone could send false data. It is tested with made-up data.
:::

::: plegado Find out more: what data protection rules say {#proteccion-datos}
In Spain, the [guide for education](https://www.aepd.es/guias/guia-proteccion-datos-ambito-educativo.pdf) from the Spanish Data Protection Agency (AEPD), dated November 2026, says that teachers exceed their powers if they decide on their own to use digital platforms in the classroom without meeting the legal requirements. Those requirements are set by the data controller, that is, whoever is legally responsible for how the data is used.

The AEPD also explains that data in which the name has been replaced by a code [is still protected by law](https://www.aepd.es/prensa-y-comunicacion/blog/anonimizacion-y-seudonimizacion). In other countries, the local rules need to be checked.
:::

## Privacy and control {#privacidad}

A published app is in the hands of the company or institution that runs the site. **If it sends no personal data, the risk is small. If it sends names, answers or marks to a server, a computer connected to the internet that receives them, that server must be one authorised by the school**, never just any website. If student data is needed, it is best to look first at [what options there are](#datos).

**To avoid depending on any one site, it is advisable to always keep a copy of the files on a computer.** If the company changes its terms or closes, the app can be moved elsewhere.

The app itself can also send data unnoticed, for example when it loads fonts, videos or visitor counters from other websites. Before publishing it, the AI is asked to check. It also looks for keys, which are like passwords for using a service and must not be published:

{{prompt:revisar-privacidad}}

::: plegado Find out more: what each site knows about its visitors {#que-sabe}
- **Share link from the chatbot or app-building website.** This offers the least control: the company decides how long it works and who can open it. If it requires an account, it also knows who is using it. If the app uses AI, the company also receives whatever is typed into it.
- **Virtual classroom.** This offers the most control, provided it is run by the school or the education authority: the data stays there and only authorised people have access.
- **Classroom and Google Sites.** The files stay with Google. It is best to use the school account and not to ask for student data.
- **GitHub Pages, Netlify and Cloudflare Pages.** These belong to US companies; GitHub is owned by Microsoft. Students do not have to register, but the company receives the IP address of every visit, and [GitHub stores it for security purposes](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages). Anyone can copy what is published, and deleting it does not remove those copies.
- **Codeberg Pages.** It is run by a German association that [truncates IP addresses](https://codeberg.org/codeberg/org/src/branch/main/PrivacyPolicy.md) in its logs. It is also public.
- **Visor Web-ZIP.** The file stays in the cloud storage where it was uploaded, which receives every visit. Its address may also pass through intermediary services, so it must not contain personal data.
:::

## Before sharing the link

::: plegado Add the licence and AI-use declaration
The app’s footer should state who created it, under which [licence](ayuda:licencia) it may be reused, and that it was built with AI.

{{prompt:licencia}}
:::

::: plegado Share it with other teachers {#darla-a-conocer-a-otros-docentes}
The [Vibe Coding Educativo](https://vibe-coding-educativo.github.io/) community collects its members’ apps in its [resource repository](https://vibe-coding-educativo.github.io/app_edu/). There are [two conditions](https://vibe-coding-educativo.github.io/app_edu/ayuda.html): the app must be free, with no paid versions, and its code must have an [open licence](ayuda:licencia). For this reason, [the licence and AI-use declaration are added](#anadir-la-licencia-y-el-uso-de-ia) before submitting it.

1. The app is published and the link is checked in a [private window](#probar-el-enlace-antes-de-darlo): it should open without asking for an account.
2. The next step is joining the community’s [Telegram group](https://t.me/vceduca).
3. The link is sent to the [Bot de IA Educativa](https://t.me/IAEducativa_bot), also on Telegram. The bot reads the app and prepares its entry.
4. The entry is reviewed and approved. It is then published in the repository.

To change or remove it later, “/misrecursos” is sent to the bot.
:::
