paso: 0
titulo: Add images
entrada: Photos, drawings and maps that may be used, that are accurate and that still show when the resource is shared.

## Choose where the image comes from {#elegir}

The example is a suggested Science activity for 11-year-old students: pointing out the parts of a flower on a real photo. The image can come from three places:

- **A photo of one's own.** This is the simplest option, if it shows no people or data that identifies anyone.
- **A photo or drawing by someone else, with a [licence](ayuda:licencia) that allows it to be reused.** This is best for seeing something real.
- **A drawing made by the AI.** This works for simple diagrams and decoration. For learning a detail, as with anatomy, maps or devices, a reliable photo or drawing is better.

Finding an image through a search engine does not give permission to use it.

## Find it and note down whose it is {#licencia}

Photos by other people can be found on [Wikimedia Commons](https://commons.wikimedia.org/), without creating an account.

::: paso
### Search for the image

For example, “flower stamens” is typed in the search box. The best choice is a photo that clearly shows the parts to be pointed out and has no recognisable people. To follow the example, use [the photo in the screenshots](https://commons.wikimedia.org/wiki/File:RanunculusRepens-FoxRoost-Newfoundland.jpg).

The photo is clicked and then, in the box with its details, “More Details”. The file page opens.

{{captura:commons-buscar.webp|Wikimedia Commons search with a photo selected and the “Más detalles” (More Details) button highlighted|Wikimedia Commons: the “More Details” button (“Más detalles” in the image). Photo by Jefficus, public domain.}}
:::

::: paso
### Check the licence

It is further down, under “Licensing”. The easiest choice is a photo in the public domain, CC0 or CC BY. The first two have no conditions; with CC BY, the credit must be included, along with any change made to the image. CC BY-SA is explained [further down](#que-pide).

{{captura:commons-licencia.webp|The photo's page, with the heading “Licencia” (Licensing) highlighted and the public domain notice below it|Wikimedia Commons: this photo, by Jefficus, is in the public domain.}}
:::

::: paso
### Copy the credit and download the image

Back at the top, “Download” is clicked. In the window that opens, “Attribution” has the credit ready to use. There are two “Copy” buttons. The lower one is clicked, next to a line with symbols such as “\<a href=…”: it looks odd, but it includes the links and the AI understands it. It is pasted into a document.

The size is chosen below. The one closest to 1000 pixels wide is usually enough.

{{captura:commons-archivo.webp|The photo's page, with the “Descargar el archivo” (Download) button highlighted|Wikimedia Commons: the “Download” button (“Descargar el archivo” in the image).}}

{{captura:commons-tamanos.webp|Download window, with the second “Copy” button and the list of sizes highlighted|Wikimedia Commons: the credit is copied at the top and the size is chosen below.}}
:::

::: plegado If the image opens instead of downloading {#no-descarga}
It is right-clicked and the option to save it is chosen.
:::

::: plegado Find out more: a sample credit and what each licence requires {#que-pide}
With made-up details, the credit could look like this: “Anna Example, CC BY 4.0, via Wikimedia Commons. Reduced in size”. The name links to the file page, and the licence to its text. If either link is missing, its address is copied: the first is that of the file page, and the other is under “Licensing”.

The credit goes to whoever made the image, who may not be the person who uploaded it. If the credit does not include the name, it is on that page, under “Author”.

- **Public domain or CC0**: the image can be used without conditions. A credit is not usually compulsory, but it is good practice.
- **CC BY**: the author must be credited, the licence linked and any changes to the image mentioned. Versions before 4.0 also require the title, if it has one.
- **CC BY-SA**: the same and, if the image is transformed or something is created from it, the result must be shared under that licence.
:::

## Give it to the AI {#pedir}

1. **Attach the photo** in a chatbot, such as [those listed in “In a chat”](paso-1.html#pegarlo-en-un-chatbot). The button is usually a “+” or a paper clip, next to the text box.
2. **Explain the idea** in everyday words and paste the copied credit underneath. For example: “I'm attaching a photo of a flower. I want 11-year-old students to point out the petals, the stamens and the greenish centre, where the pistils are. Use this photo, do not draw another one. Reduce it and embed it in the HTML file, so that it still shows if I move the file to another folder. Underneath, put the credit I'm pasting, with its links, and add that the size has been reduced. Also include a description for anyone who cannot see it. Before you start, tell me which parts you can make out in the photo”. The sepals are not mentioned because in the example photo they are behind the petals. With a different flower, name the parts that can be seen in it.
3. **Compare its answer with the photo.** If it gets a part wrong, it is corrected, or another photo is found.
4. **Ask it to make the activity**, if it has not done so already: “The parts are right. Make the activity and give me the HTML file”. The result is a page, in an [HTML file](ayuda:html), with that photo and its credit.

In December 2026, this example worked in ChatGPT and in Claude, with paid accounts. With another chatbot, a free account or an incognito chat, the AI may reply that it cannot embed the photo.

::: plegado If there are several photos or the chat cannot embed them {#varias}
[A program on the computer](paso-3.html) is more convenient: the photos are copied into the same folder as the app and the same request is made.

With many photos, a single file may be too large. In that case, the program is asked to keep them separate and the whole folder is published, for example with [Netlify Drop](publicar.html#netlify). For the test in the next section, the whole folder is then moved.
:::

## Check that it does not disappear {#comprobar}

If the photo is not inside the file, it leaves an empty space once the file is shared. To find out:

1. The file is downloaded with the button in the chat ([if there isn't one, help is available](paso-1.html#descarga)) and moved, on its own, from “Downloads” to an empty folder.
2. The internet is disconnected and the file is opened with a double click. All the images must show.
3. The activity is done, also with the window made narrow, as on a phone: each area must still be in the right place.
4. The internet is reconnected, the file is [uploaded to the virtual classroom or another site](publicar.html#enlace) and it is opened where students will see it.

::: plegado If an image is missing {#falta}
The AI is told: “When I move the file to another folder, the photo does not show. Embed it in the HTML”. The test is then repeated.
:::

::: plegado If the AI makes the drawing {#dibujo-ia}
A drawing can look right and still contain mistakes. It is compared with a book or another reliable source, checking:

- **The number of parts**: none missing and none extra.
- **The labels and arrows**: each name must point to what it says.
- **The proportions** and, on maps, **the borders**.
- **Any text inside the image**: it may have wrong letters or words that do not exist.

It is best to ask for the labels to be text on the page rather than part of the drawing: that way they can be corrected and translated without redoing it.

Mistakes are described one at a time, for example: “The arrow for the pistil points to a stamen. Correct only that”.
:::
