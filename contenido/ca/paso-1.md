paso: 1
titulo: Una pàgina al xat
entrada: Per començar de zero. Només cal un navegador i un compte en un xat d'IA.

{{info:camino}}

## Crear el primer recurs {#crear-la-primera-aplicacion}

El recurs serà una aplicació: una pàgina interactiva que s'obre al navegador.

::: paso
### Preparar el prompt

Per començar només cal indicar el tema i l'edat: la resta del [prompt](ayuda:prompt) ja està escrita. No és una fórmula, i també es pot explicar la idea amb paraules pròpies. Si no se sap què crear, hi ha [idees per començar](ideas.html).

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

Convé respondre bé i malament a diverses preguntes per veure com reacciona. Si no s'obre o no apareix el fitxer, hi ha ajuda [una mica més avall](#no-abre).

{{captura:chat-resultado.webp|Resposta de ChatGPT amb una mostra de l'activitat i el botó Descargar página HTML|Resposta de ChatGPT a aquest prompt. L'aplicació s'obté amb «Descargar página HTML».}}
:::


::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Si l'aplicació no s'obre {#no-abre}

::: plegado La IA ha donat codi i no un fitxer {#codigo}
Se li demana el fitxer amb aquest prompt:

{{prompt:rescate}}

Si el xat no pot crear fitxers, es copia tot el codi, s'enganxa en un editor de text senzill, com el Bloc de notes, i es desa amb un nom acabat en .html, per exemple «fraccions.html». Al Mac, TextEdit ha d'estar en mode de text sense format. També es pot provar amb un altre xatbot.
:::

::: plegado No apareix cap botó per descarregar {#descarga}
Si l'aplicació es veu al costat de la conversa, és una vista prèvia i ja es pot provar. Per desar-la, es busca una fletxa cap avall o un menú al costat. Si no n'hi ha cap, serveix el prompt de l'apartat anterior.

{{captura:chat-descargar.webp|Menú de Claude amb les opcions Descargar como HTML i Guardar como artefacto|A Claude, la fletxa al costat de «Copiar» permet descarregar el fitxer.}}
:::

::: plegado El fitxer no es troba o no se sap obrir {#abrir}
- **A l'ordinador** sol quedar a la carpeta «Baixades» i s'obre amb doble clic. Si s'obre amb un altre programa, es prem amb el botó dret i es tria obrir-lo amb el navegador.
- **A Android** és a l'aplicació de fitxers, a «Baixades», i s'obre amb el navegador.
- **A l'iPhone i l'iPad**, la vista prèvia de «Fitxers» pot mostrar la pàgina sense que funcionin els botons. És més segur obrir-la amb un enllaç, com en [compartir-la](#compartir).

Si es veu el codi en lloc de l'aplicació, la solució és a [Si alguna cosa falla](si-algo-falla.html).
:::

## Què fer ara

Quan l'aplicació estigui bé, es pot [compartir amb l'alumnat](#compartir) o, si queda curta, [veure altres opcions](#siguiente).

::: plegado Comprovar que el contingut és correcte
La IA es pot equivocar en una resposta o en una explicació. Aquest prompt li demana una revisió, que no substitueix la del docent.

{{prompt:revisar}}
:::

::: plegado Compartir-la amb l'alumnat {#compartir}
Es comparteix l'aplicació, no l'adreça que es veu a dalt al navegador mentre es conversa. El més segur és descarregar el [fitxer HTML](ayuda:html) i, abans de pujar-lo enlloc, [revisar quines dades demana](publicar.html#privacidad). Després es tria segons el cas:

- **Amb aula virtual**: es puja el fitxer a [Moodle](publicar.html#moodle) o a [Classroom](publicar.html#classroom).
- **Sense aula virtual**: es canvia el nom del fitxer a «index.html», s'arrossega a [Netlify Drop](publicar.html#netlify), entrant-hi amb un compte, i s'obté un enllaç.
- **Per a una prova ràpida**: serveix el botó de compartir del xatbot, si dona un enllaç. Pot demanar un compte. Amb un compte de centre pot estar desactivat: a Gemini, [ho decideix qui administra els comptes](https://support.google.com/gemini/answer/13743730?hl=ca).

A Claude, per exemple, amb un pla de pagament es desa com a artefacte, es prem «Compartir» i es canvia «Solo tú» per «Cualquier persona con el enlace». Amb el compte gratuït, aquest enllaç no s'ofereix per a una aplicació, només per a documents, presentacions i fulls de càlcul.

{{captura:chat-compartir.webp|Finestra de compartir de Claude amb les opcions Solo personas invitadas i Cualquier persona con el enlace|Compartir a Claude. Amb la primera opció, l'enllaç no s'obre fora del compte propi.}}

Abans de donar l'enllaç, s'obre en una [finestra privada](publicar.html#probar-el-enlace-antes-de-darlo): així es veu el mateix que veurà l'alumnat. Abans de difondre-la convé consultar les recomanacions de [Vibe coding responsable](https://vibe-coding-educativo.github.io/vibe-responsable/ca/guia.html).
:::

::: plegado Si cal alguna cosa més {#siguiente}
Per a moltes activitats, el xat és suficient. Per a diverses pantalles sense instal·lar res, [un web per crear](paso-2.html). Per tenir els fitxers a l'ordinador, o si la IA comença a espatllar unes parts en canviar-ne d'altres, [un programa a l'ordinador](paso-3.html) o, si es prefereix, [el terminal](paso-4.html). No cal passar per un per arribar a un altre.
:::
