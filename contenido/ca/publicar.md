paso: 0
titulo: On publicar
entrada: Per compartir una aplicació ja provada. El lloc depèn de qui l'ha de veure i de quant temps ha de durar.

## Aconseguir un enllaç per a l'alumnat {#enlace}

::: paso
### Pujar l'aplicació

- **Si el centre té aula virtual**, el més senzill és pujar-hi el fitxer, a [Moodle](#moodle) o a [Classroom](#classroom). No cal cap altre compte i només hi entren les persones autoritzades.
- **Si no en té**, [Netlify Drop](#netlify) dona un enllaç en arrossegar la carpeta. Qualsevol persona que el tingui la pot obrir.
- **Si s'ha creat a Google AI Studio** amb un compte personal, [es pot publicar des d'allà](#ai-studio), sense descarregar-la.
- **Per a una prova ràpida**, serveix [l'enllaç del xatbot](paso-1.html#compartir), si l'ofereix. Pot demanar un compte.
:::

::: paso
### Provar l'enllaç abans de donar-lo

S'obre en una finestra privada del navegador i en un mòbil. Ha d'aparèixer l'activitat i funcionar, sense mostrar la conversa amb la IA ni dades personals. Si demana iniciar sessió, l'alumnat també ho haurà de fer.
:::

## Triar un altre lloc

| Què cal | On | Avantatge | Límit |
|---|---|---|---|
| **Provar-la avui amb un grup** | L'enllaç que dona el xatbot o la web per compartir l'aplicació | És immediat | Depèn d'aquella plataforma: pot no oferir-lo o demanar un compte per obrir-la |
| **Que la faci servir l'alumnat del centre** | L'aula virtual, com Moodle o Classroom | Queda al costat de la resta de l'assignatura | Només la veuen les persones amb accés a l'aula |
| **Una web pública i duradora** | [GitHub Pages](github.html) | És gratuït, i guarda totes les versions | Amb el compte gratuït, els fitxers són públics |
| **Una web pública sense fer servir GitHub** | [Netlify Drop](https://app.netlify.com/drop) | S'arrossega la carpeta i s'obté un enllaç | Cal entrar amb un compte: sense, la pàgina demana una contrasenya i dura una hora |
| **Compartir un fitxer ZIP o d'eXeLearning** | [Visor Web-ZIP](https://visor-webzip.github.io/) | S'obre amb un enllaç, sense tenir una web | El fitxer ha de ser en un lloc públic, com un núvol |

N'hi ha molts més, com [Codeberg Pages](https://codeberg.page), d'una associació sense ànim de lucre, o [Cloudflare Pages](https://pages.cloudflare.com). En cas de dubte, **per a una aplicació que es farà servir durant anys convé GitHub Pages**: és on hi ha publicades més de la meitat de les aplicacions del [repositori de recursos de Vibe Coding Educativo](https://vibe-coding-educativo.github.io/app_edu/).

{{boton:Publicar amb GitHub, amb ajuda de la IA|github.html}}

## Com es fa

::: plegado Pujar-la a una aula virtual amb Moodle {#moodle}
1. A l'assignatura, s'activa el mode d'edició.
2. Al tema triat, s'afegeix un recurs de tipus «Fitxer».
3. S'escriu el nom i s'arrossega el [fitxer HTML](ayuda:html) al requadre dels fitxers.
4. A les opcions d'aparença, es tria «Obre» perquè ocupi tota la finestra.
5. Es desa i es prova amb el rol d'estudiant.

{{captura:moodle-recurso.webp|Finestra de Moodle per afegir una activitat o un recurs, amb «Archivo» assenyalat|Moodle: amb el mode d'edició activat, el botó «+» del tema obre aquesta finestra. Es tria «Fitxer» («Archivo» a la imatge).}}

{{captura:moodle-apariencia.webp|Configuració del recurs a Moodle: el fitxer ja pujat i, a l'aparença, l'opció «Abrir» assenyalada|Moodle: el fitxer ja és al requadre i, a l'aparença, s'ha triat «Obre» («Abrir» a la imatge).}}

Si l'aplicació té diversos fitxers, es puja el ZIP, es descomprimeix allà mateix i es marca «index.html» com a fitxer principal.
:::

::: plegado Posar-la a Google Classroom {#classroom}
1. Es crea una tasca o un material i, a «Adjunta», es tria «Puja».
2. S'hi afegeix el [fitxer HTML](ayuda:html) i es deixa que l'alumnat només el pugui veure.
3. Es publica, s'obre i es comprova que apareix l'activitat.

{{captura:classroom-adjuntar.webp|Un material de Classroom amb el fitxer HTML adjunt i els botons «Subir» i «Publicar» assenyalats|Classroom: amb «Puja» («Subir») s'adjunta el fitxer, que queda sota la descripció. Després es prem «Publica».}}

Des del desembre del 2026, [Drive mostra l'aplicació en marxa](https://workspaceupdates.googleblog.com/2026/12/preview-html-files-natively-in-google-drive.html), en lloc del codi. Tot ha d'estar [en un sol fitxer](imagenes.html#comprobar), que es pot demanar a la IA. Google ho anuncia per al navegador, així que al mòbil cal provar-ho abans. Si no es veu bé, s'adjunta un enllaç, per exemple el de [Google Sites](#sites).
:::

::: plegado Posar-la a Google Sites {#sites}
1. Es puja el fitxer HTML a Google Drive i s'obre.
2. A «Obre amb», es tria «Google Sites». Es crea un lloc amb l'aplicació a dins.
3. Es prem «Publica» i es decideix si el pot veure qualsevol persona o només algunes.
4. Es copia l'enllaç, que també serveix per a Classroom.

{{captura:drive-sites.webp|Una aplicació oberta a Google Drive, amb el menú «Abrir con» desplegat i «Google Sites» assenyalat|Google Drive: l'aplicació ja funciona en obrir el fitxer, i des d'«Obre amb» passa a Google Sites.}}

{{captura:sites-publicar.webp|Finestra de publicació de Google Sites, amb qui pot veure el lloc i «Publicar» assenyalats|Google Sites: a dalt s'escriu el final de l'adreça. A «Gestiona» («Gestionar») es decideix qui pot veure el lloc.}}

Si el lloc ja existeix, [s'insereix en una de les pàgines](https://support.google.com/sites/answer/90569?hl=ca): «Insereix», «Insereix» una altra vegada, l'opció d'inserir codi, i s'hi enganxa el codi complet.

En tornar-hi a entrar, l'aplicació pot haver oblidat el que va desar. Si cal conservar-ho, es demana a la IA un botó per descarregar-ho.
:::

::: plegado Publicar-la amb Netlify Drop {#netlify}
1. S'entra a [Netlify Drop](https://app.netlify.com/drop) amb un compte. Sense, la pàgina demana una contrasenya i s'esborra al cap d'una hora.
2. S'arrossega la carpeta de l'aplicació. El fitxer principal s'ha de dir «index.html».
3. Es copia l'enllaç i s'obre en una finestra privada. Si no es veu, el projecte està com a privat i cal fer-lo públic a Netlify.

{{captura:netlify-drop.webp|Pàgina de Netlify Drop amb un requadre per arrossegar-hi el projecte|Netlify Drop: la carpeta, el ZIP o el fitxer HTML s'arrossega al requadre.}}

{{captura:netlify-enlace.webp|Netlify mostra l'adreça de la pàgina publicada, amb els botons per copiar-la i obrir-la|Netlify, sense compte: a la dreta hi ha l'enllaç, i a l'esquerra, la contrasenya i el temps que queda. Amb «Claim this site» es desa en un compte.}}
:::

::: plegado Publicar-la des de Google AI Studio {#ai-studio}
És gratuït i no demana targeta, amb un màxim de 10 aplicacions publicades. Cal un compte personal de Google: amb els de centre o de feina (Google Workspace) no es pot publicar gratis, i [tampoc amb tots els personals](https://aistudio.google.com/docs/aistudio-deploying).

1. Amb l'aplicació oberta, es prem «Publish» o «Publicar», a dalt a la dreta.
2. Si apareix «Get started», es prem i es confirma amb «Continue». Si apareix «Continue with free URL», es tria.
3. Es prem «Publish your app» i s'espera que surti l'enllaç. Qualsevol persona que el tingui pot obrir l'aplicació.

{{captura:web-publicar.webp|Barra superior de Google AI Studio amb el botó «Publicar» assenyalat|Google AI Studio: el botó és a dalt a la dreta.}}

{{captura:web-publicar-empezar.webp|Tauler de Google AI Studio amb el botó «Get started» assenyalat|El primer pas per publicar. La conversa i el codi continuen sent privats.}}

{{captura:web-publicar-sin-plan.webp|Avís «You are not eligible for the Starter Tier» i un menú per triar un projecte de Google Cloud|Si apareix «You are not eligible for the Starter Tier», aquest compte no pot publicar gratis: per continuar, Google demana un projecte de pagament.}}

Si el compte no ho permet, es pot [preparar l'aplicació per a un altre lloc](si-algo-falla.html#estatica).

**Si l'aplicació porta IA a dins**, per exemple per inventar preguntes, no convé publicar-la així. [Les condicions de Google](https://aistudio.google.com/docs/terms) no ho permeten si és probable que la facin servir menors de 18 anys. A més, a l'Espai Econòmic Europeu, Suïssa i el Regne Unit exigeixen el servei de pagament per oferir-la a altres persones, també adultes. El més senzill és [que porti els continguts inclosos](si-algo-falla.html#sin-ia).
:::

::: plegado Canviar-la després sense donar un altre enllaç {#cambiar}
Es canvia l'aplicació dins del lloc on ja és. Si es torna a publicar des del principi, surt un altre enllaç i queden dues versions.

- **Moodle.** S'edita el mateix recurs: s'esborra el fitxer antic, s'arrossega el nou i es desa. Si són diversos fitxers, es torna a marcar «index.html» com a principal.
- **Classroom.** S'edita la tasca o el material, es treu el fitxer antic, s'afegeix el nou i es desa. Si es va publicar en diverses classes, es repeteix a cadascuna.
- **Google Sites.** S'obre el lloc ja creat, sense passar per «Obre amb», que en crea un altre. Es treu l'aplicació antiga, [s'insereix el codi nou](#sites) i es prem «Publica». Si apareixen les dues versions per comparar-les, es torna a prémer «Publica».
- **Netlify.** S'entra al projecte que ja existeix i s'arrossega la carpeta nova al requadre de «Production deploys».
- **GitHub.** Es demana a la IA, amb el prompt d'[Actualitzar la pàgina](github.html#actualizar-la-pagina).

Després s'obre l'enllaç de sempre en una finestra privada i es comprova que apareix el canvi. En una aula virtual caldrà iniciar sessió. Si surt la versió anterior, [pot trigar uns minuts](si-algo-falla.html#los-cambios-no-aparecen-en-la-web).
:::

## Privacitat i control {#privacidad}

Una aplicació publicada queda en mans de l'empresa o la institució que gestiona el lloc. **Si no envia dades personals, el risc és petit. Si envia noms, respostes o notes a un servidor, ha de ser un d'autoritzat pel centre**, mai una web qualsevol. Per veure la feina de la classe, [hi ha una manera més senzilla](#recoger).

**Per no dependre de cap lloc, convé desar sempre una còpia dels fitxers a l'ordinador.** Si l'empresa canvia les condicions o tanca, l'aplicació es pot portar a un altre lloc.

La mateixa aplicació també pot enviar dades sense que es noti, per exemple en carregar tipus de lletra, vídeos o comptadors d'altres webs. Abans de publicar-la, es demana a la IA que ho revisi:

{{prompt:revisar-privacidad}}

::: plegado Per saber-ne més: què sap cada lloc de qui hi entra {#que-sabe}
- **Enllaç del xatbot o de la web on s'ha creat.** És on es té menys control: l'empresa decideix quant de temps funciona i quines persones el poden obrir. Si demana un compte, a més sap qui hi entra. Si l'aplicació utilitza IA, també rep el que s'hi escriu.
- **Aula virtual.** És on hi ha més control, sempre que la gestioni el centre o l'administració educativa: les dades es queden allà i només hi entren les persones autoritzades.
- **Classroom i Google Sites.** Els fitxers queden a Google. Convé fer servir el compte del centre i no demanar dades de l'alumnat.
- **GitHub Pages, Netlify i Cloudflare Pages.** Són d'empreses estatunidenques; GitHub pertany a Microsoft. L'alumnat no s'ha de registrar, però l'empresa rep l'adreça IP de cada visita, i [GitHub la desa per seguretat](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages). Qualsevol persona pot copiar el que es publica, i en esborrar-ho no desapareixen aquestes còpies.
- **Codeberg Pages.** És d'una associació alemanya, que [retalla l'adreça IP](https://codeberg.org/codeberg/org/src/branch/main/PrivacyPolicy.md) als seus registres. També és públic.
- **Visor Web-ZIP.** El fitxer continua al núvol on s'ha pujat, que rep cada visita. A més, la seva adreça pot passar per serveis intermedis, de manera que no ha de contenir dades personals.
:::

## Abans de donar l'enllaç

::: plegado Recollir la feina de l'alumnat {#recoger}
No cal cap base de dades. En acabar, l'aplicació mostra un resum, i cada persona el lliura a l'aula virtual, on ja se sap qui és.

1. Es demana a la IA, per exemple: «En acabar, mostra un resum amb les respostes i els intents, i un botó per desar-lo en PDF o imprimir-lo. No demanis el nom ni enviïs res a internet».
2. Es prova en els dispositius que es faran servir. Si el botó no funciona en algun, serveix una captura de pantalla del resum.
3. A Moodle o a Classroom es crea una tasca que permeti lliurar fitxers, i cada persona hi adjunta el seu.

En una pràctica de fraccions, per exemple, el resum pot mostrar quins exercicis han necessitat una segona oportunitat, i amb això es decideix què cal repassar. És informació per al docent, no una nota posada per l'aplicació.

**Si de debò cal reunir les respostes en una base de dades**, ha de ser en un servei autoritzat pel centre, i es consulta abans de crear-la.
:::

::: plegado Afegir la llicència i l'ús d'IA
El peu de l'aplicació ha de dir qui l'ha feta, amb quina [llicència](ayuda:licencia) es pot reutilitzar i que s'ha creat amb IA.

{{prompt:licencia}}
:::

::: plegado Donar-la a conèixer a altres docents {#darla-a-conocer-a-otros-docentes}
La comunitat [Vibe Coding Educativo](https://vibe-coding-educativo.github.io/) reuneix aplicacions dels seus membres al seu [repositori de recursos](https://vibe-coding-educativo.github.io/app_edu/). Hi ha [dues condicions](https://vibe-coding-educativo.github.io/app_edu/ayuda.html): que l'aplicació sigui gratuïta, sense versions de pagament, i que el seu codi tingui una [llicència oberta](ayuda:licencia). Per això, abans d'enviar-la s'hi [afegeixen la llicència i l'ús d'IA](#anadir-la-licencia-y-el-uso-de-ia).

1. Es publica l'aplicació i es comprova que l'enllaç s'obre en una finestra privada, sense demanar cap compte.
2. S'entra al [grup de Telegram](https://t.me/vceduca) de la comunitat.
3. S'envia l'enllaç al [Bot de IA Educativa](https://t.me/IAEducativa_bot), també a Telegram. El bot llegeix l'aplicació i en prepara la fitxa.
4. Es revisa la fitxa i s'hi dona el vistiplau. Aleshores es publica al repositori.

Per canviar-la o treure-la més endavant, s'escriu «/misrecursos» al bot.
:::
