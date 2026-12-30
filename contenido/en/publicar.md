paso: 0
titulo: Where to publish
entrada: For sharing an app that has already been tested. The right place depends on who needs to access it and how long it should stay online.

## Get a link for students {#enlace}

::: paso
### Upload the app

- **If the school has a virtual classroom**, the simplest option is to upload the file there, in [Moodle](#moodle) or [Classroom](#classroom). No other account is needed and only authorised people have access.
- **If it does not**, [Netlify Drop](#netlify) gives a link when the folder is dragged in. Anyone with the link can open the app.
- **If it was created in Google AI Studio** with a personal account, [it can be published from there](#ai-studio), without downloading it.
- **For a quick trial**, [the chatbot’s link](paso-1.html#compartir) is enough, if it offers one. It may require an account.
:::

::: paso
### Test the link before sharing it

The link should be opened in a private browser window and on a mobile phone. The activity must appear and work, without showing the conversation with the AI or any personal data. If sign-in is required, students will have to sign in too.
:::

## Choose another platform

| What is needed | Where | Advantage | Limitation |
|---|---|---|---|
| **A trial with a group today** | The share link from the chatbot or app-building website | Instant | Depends on that platform, which may not offer a link or may require an account to open it |
| **Access for students at the school** | The virtual classroom, such as Moodle or Classroom | Stays alongside the rest of the course | Visible only to people with access to the course |
| **A lasting public website** | [GitHub Pages](github.html) | Free, and keeps every version | On a free account, the files are public |
| **A public website without GitHub** | [Netlify Drop](https://app.netlify.com/drop) | Dropping the folder generates a link | An account is needed: without one, the page asks for a password and lasts an hour |
| **Sharing a ZIP or eXeLearning file** | [Visor Web-ZIP](https://visor-webzip.github.io/) | Opens via a link, without needing a website | The file must be hosted somewhere public, such as cloud storage |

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
3. The link is copied and opened in a private window. If the page does not appear, the project is private and has to be made public in Netlify.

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

The usual link is then opened in a private window to check that the change appears. In a virtual classroom, signing in will be necessary. If the previous version appears, [the update may take a few minutes](si-algo-falla.html#los-cambios-no-aparecen-en-la-web).
:::

## Privacy and control {#privacidad}

A published app is in the hands of the company or institution that runs the site. **If it sends no personal data, the risk is small. If it sends names, answers or marks to a server, that server must be one authorised by the school**, never just any website. To see the class’s work, [there is a simpler way](#recoger).

**To avoid depending on any one site, it is advisable to always keep a copy of the files on a computer.** If the company changes its terms or closes, the app can be moved elsewhere.

The app itself can also send data unnoticed, for example when it loads fonts, videos or visitor counters from other websites. Before publishing it, the AI is asked to check:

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

::: plegado Collect students’ work {#recoger}
No database is needed. At the end, the app shows a summary, and each student hands it in through the virtual classroom, where it is already clear who they are.

1. The AI is asked, for example: “At the end, show a summary with the answers and the attempts, and a button to save it as a PDF or print it. Do not ask for a name or send anything over the internet.”
2. It is tested on the devices that will be used. If the button does not work on one of them, a screenshot of the summary will do.
3. In Moodle or Classroom, an assignment that accepts files is created, and each student attaches their own.

In a fractions exercise, for example, the summary can show which questions needed a second try, which helps decide what to go over again. It is information for the teacher, not a mark given by the app.

**If the answers really do need to be gathered in a database**, it must be on a service authorised by the school, and the school is consulted before creating it.
:::

::: plegado Add the licence and AI-use declaration
The app’s footer should state who created it, under which [licence](ayuda:licencia) it may be reused, and that it was built with AI.

{{prompt:licencia}}
:::

::: plegado Share it with other teachers {#darla-a-conocer-a-otros-docentes}
The [Vibe Coding Educativo](https://vibe-coding-educativo.github.io/) community collects its members’ apps in its [resource repository](https://vibe-coding-educativo.github.io/app_edu/). There are [two conditions](https://vibe-coding-educativo.github.io/app_edu/ayuda.html): the app must be free, with no paid versions, and its code must have an [open licence](ayuda:licencia). For this reason, [the licence and AI-use declaration are added](#anadir-la-licencia-y-el-uso-de-ia) before submitting it.

1. The app is published and the link is checked in a private window: it should open without asking for an account.
2. The next step is joining the community’s [Telegram group](https://t.me/vceduca).
3. The link is sent to the [Bot de IA Educativa](https://t.me/IAEducativa_bot), also on Telegram. The bot reads the app and prepares its entry.
4. The entry is reviewed and approved. It is then published in the repository.

To change or remove it later, “/misrecursos” is sent to the bot.
:::
