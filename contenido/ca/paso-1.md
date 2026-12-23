paso: 1
titulo: Una pàgina al xat
entrada: Per començar de zero. Només cal un navegador i un compte en un xat d'IA.

{{info:camino}}

## Crear la primera aplicació

::: paso
### Preparar el prompt

Només cal indicar el tema i l'edat. La resta del [prompt](ayuda:prompt) ja està escrita. Si no se sap què crear, hi ha [idees per començar](ideas.html).

{{formulario:paso-1-crear}}
:::

::: paso
### Enganxar-lo en un xatbot

Serveix qualsevol xatbot que pugui crear pàgines web, també amb un compte gratuït. Aquests són alguns dels més coneguts:

{{chatbots}}

N'hi ha molts més, com Qwen, DeepSeek, Copilot o Mistral. Per triar-ne un, es poden consultar les característiques de cadascun a la [comparativa de xatbots gratuïts](https://jjdeharo.github.io/comparativa-chatbots/).

{{captura:chat-prompt.webp|El prompt escrit al quadre de ChatGPT|El prompt a ChatGPT, abans d'enviar-lo.}}
:::

::: paso
### Provar l'aplicació

Segons el xatbot, l'aplicació s'obre al costat de la conversa o es descarrega com a [fitxer HTML](ayuda:html), que s'obre amb doble clic. De vegades el xat ensenya només una imatge de mostra, com en aquest exemple, i l'aplicació s'obté amb el botó de descàrrega.

Convé respondre bé i malament a diverses preguntes per veure com reacciona.

{{captura:chat-resultado.webp|Resposta de ChatGPT amb una mostra de l'activitat i el botó Descargar página HTML|Resposta de ChatGPT a aquest prompt. L'aplicació s'obté amb «Descargar página HTML».}}
:::


::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Què fer ara

Quan l'aplicació estigui bé, es pot [compartir amb l'alumnat](#compartir) o, si queda curta, [passar al pas següent](#siguiente).

::: plegado Comprovar que el contingut és correcte
La IA es pot equivocar en una resposta o en una explicació. Aquest prompt li demana una revisió, que no substitueix la del docent.

{{prompt:revisar}}
:::

::: plegado Corregir un error
Funciona millor descriure un sol error cada vegada, amb el resultat que s'esperava.

{{prompt:fallo}}
:::

::: plegado Compartir-la amb l'alumnat {#compartir}
El botó de compartir del xatbot dona un enllaç. Per no dependre d'aquella plataforma, es descarrega el [fitxer HTML](ayuda:html) i es tria [on publicar-lo](publicar.html). Abans de difondre-la convé consultar les recomanacions de [Vibe coding responsable](https://vibe-coding-educativo.github.io/vibe-responsable/ca/guia.html).

A Claude, per exemple, es desa com a artefacte, es prem «Compartir» i es canvia «Solo tú» per «Cualquier persona con el enlace».

{{captura:chat-compartir.webp|Finestra de compartir de Claude amb les opcions Solo personas invitadas i Cualquier persona con el enlace|Compartir a Claude. Amb la primera opció, l'enllaç no s'obre fora del compte propi.}}
:::

::: plegado Quan convé passar al pas següent {#siguiente}
El xat resulta suficient per a una activitat d'una pàgina. Per a una aplicació amb diverses pantalles és més còmode el [pas 2](paso-2.html). Si creix molt, o la IA comença a espatllar unes parts en canviar-ne d'altres, convé que treballi amb els fitxers de l'ordinador, com al [pas 3](paso-3.html).
:::
