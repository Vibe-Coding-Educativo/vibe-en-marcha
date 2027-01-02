paso: 0
titulo: On publicar
entrada: Per compartir una aplicació ja provada. El lloc depèn de qui l'ha de veure i de quant temps ha de durar.

## Aconseguir un enllaç per a l'alumnat {#enlace}

::: paso
### Pujar l'aplicació

**Abans de pujar-la**, a la conversa on es va crear, es demana a la IA que revisi quines dades demana l'aplicació i on les envia. Es pot copiar [aquest prompt d'exemple](#privacidad), que demana una llista sense canviar res. Si cal corregir alguna cosa, es demana allà mateix i es puja la versió corregida.

- **Si el centre té aula virtual**, el més senzill és pujar-hi el fitxer, a [Moodle](#moodle) o a [Classroom](#classroom). No cal cap altre compte i només hi entren les persones autoritzades.
- **Si no en té**, [Netlify Drop](#netlify) dona un enllaç en arrossegar la carpeta. Qualsevol persona que el tingui la pot obrir.
- **Si s'ha creat a Google AI Studio** amb un compte personal, [es pot publicar des d'allà](#ai-studio), sense descarregar-la.
- **Per a una prova ràpida**, serveix [l'enllaç del xatbot](paso-1.html#compartir), si l'ofereix. Pot demanar un compte.
:::

::: paso
### Provar l'enllaç abans de donar-lo

Es prova en una **finestra privada**, que és una finestra del navegador sense els comptes oberts: així es veu el mateix que veurà una altra persona. A Chrome, a l'ordinador, s'obre amb Ctrl + Majúscules + N (Ordre + Majúscules + N a Mac) i s'anomena «finestra d'incògnit». En altres navegadors, es busca al menú.

S'hi enganxa l'enllaç i es prem Retorn. Després s'obre també en un mòbil. Ha d'aparèixer l'activitat i funcionar, sense mostrar la conversa amb la IA ni dades personals. Si demana iniciar sessió, l'alumnat també ho haurà de fer.
:::

## Triar un altre lloc

| Què cal | On | Avantatge | Límit |
|---|---|---|---|
| **Provar-la avui amb un grup** | L'enllaç que dona el xatbot o la web per compartir l'aplicació | És immediat | Depèn d'aquella plataforma: pot no oferir-lo o demanar un compte per obrir-la |
| **Que la faci servir l'alumnat del centre** | L'aula virtual, com Moodle o Classroom | Queda al costat de la resta de l'assignatura | Només la veuen les persones amb accés a l'aula |
| **Una web pública i duradora** | [GitHub Pages](github.html) | És gratuït, i guarda les versions anteriors, per si cal tornar a una | Amb el compte gratuït, els fitxers són públics |
| **Una web pública sense fer servir GitHub** | [Netlify Drop](https://app.netlify.com/drop) | S'arrossega la carpeta i s'obté un enllaç | Cal entrar amb un compte: sense, la pàgina demana una contrasenya i dura una hora |
| **Compartir un fitxer ZIP (diversos fitxers reunits en un) o d'eXeLearning que ja es té** | [Visor Web-ZIP](https://visor-webzip.github.io/) | Mostra el que hi ha a dins amb un enllaç, sense tenir una web | El fitxer ha de ser en un lloc públic, com un núvol |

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
3. Es copia l'enllaç i s'obre en una [finestra privada](#probar-el-enlace-antes-de-darlo). Si no es veu, el projecte està com a privat i cal fer-lo públic a Netlify.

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

Després s'obre l'enllaç de sempre en una [finestra privada](#probar-el-enlace-antes-de-darlo) i es comprova que apareix el canvi. En una aula virtual caldrà iniciar sessió. Si surt la versió anterior, [pot trigar uns minuts](si-algo-falla.html#los-cambios-no-aparecen-en-la-web).
:::

## Treballar amb dades de l'alumnat {#datos}

El més segur és que l'aplicació no les demani. Si calen, es tria la primera opció que serveixi:

1. **Sense dades.** L'aplicació mostra un resum i cada persona [el lliura a l'aula virtual](#recoger), on ja se sap qui és.
2. **Només al dispositiu.** Serveix per a un quadern o una agenda del docent. Es fa servir un equip autoritzat pel centre i es demanen a la IA dos botons: un per desar una còpia xifrada, que només s'obre amb una contrasenya, i un altre per recuperar-la. Si s'esborren les dades del navegador, sense aquesta còpia es pot perdre tot. Abans de fer servir l'aplicació de debò, es prova de recuperar una còpia amb dades inventades.
3. **Lliuraments xifrats.** Amb un programa com [OpenWorksheets](https://openworksheets.github.io/), les respostes d'una fitxa arriben en un fitxer o un enllaç que només s'obre [amb la contrasenya del professorat](#entregas-cifradas).
4. **Una base de dades o un full de càlcul a internet.** Només amb autorització del centre. El full [no es publica mai al web](#hoja-datos).

**Triar una aplicació que faci servir dades de l'alumnat no correspon al docent en solitari**: pot [proposar-la al centre](#proteccion-datos). Un codi o un número de llista tampoc fa anònimes les dades, si es pot saber de qui són.

Per crear i provar l'aplicació es fan servir sempre [dades inventades](material.html#hoja). Abans d'utilitzar-la, es demana a la IA [que revisi quines dades demana i on van](#privacidad).

::: plegado Recollir la feina de l'alumnat {#recoger}
No cal cap base de dades. En acabar, l'aplicació mostra un resum, i cada persona el lliura a l'aula virtual, on ja se sap qui és.

1. Es demana a la IA, per exemple: «En acabar, mostra un resum amb les respostes i els intents, i un botó per desar-lo en PDF o imprimir-lo. No demanis el nom ni enviïs res a internet».
2. Es prova en els dispositius que es faran servir. Si el botó no funciona en algun, serveix una captura de pantalla del resum.
3. A Moodle o a Classroom es crea una tasca que permeti lliurar fitxers, i cada persona hi adjunta el seu.

En una pràctica de fraccions, per exemple, el resum pot mostrar quins exercicis han necessitat una segona oportunitat, i amb això es decideix què cal repassar. És informació per al docent, no una nota posada per l'aplicació.
:::

::: plegado Rebre lliuraments xifrats amb OpenWorksheets {#entregas-cifradas}
OpenWorksheets és un programa lliure, del mateix autor que aquesta guia, que converteix un PDF o una imatge en una fitxa interactiva. No rep les respostes: cada persona envia les seves al docent, millor per l'aula virtual.

1. Amb la fitxa oberta a [l'editor](https://openworksheets.github.io/editor.html), s'entra a «Arxiu», «Ajustos de la fitxa» i «Privacitat i seguretat».
2. Es marca «Xifrar l'arxiu de lliurament amb els resultats de l'alumnat», s'escriu una contrasenya llarga a «Contrasenya de xifratge» i es prem «Desar». Sense aquest pas, els lliuraments no van xifrats.
3. La contrasenya s'apunta en un lloc segur. Si es perd, els lliuraments no es poden recuperar.
4. Després es desa la fitxa, des d'«Arxiu», i el fitxer es puja a Google Drive. Com que allà la podrà obrir qualsevol persona, no ha de portar noms ni altres dades de l'alumnat. A Drive es comparteix amb qualsevol persona que tingui l'enllaç i es copia aquest enllaç. A l'editor es prem «Compartir», una icona de dalt a la dreta, s'hi enganxa l'enllaç i es prem «Generar enllaç». El que surt és el que es dona a l'alumnat.
5. Els lliuraments rebuts s'obren a [la pàgina de lliuraments](https://openworksheets.github.io/entregas.html), amb «Obrir fitxers de lliurament» i la contrasenya. Hi apareixen la puntuació i les respostes.

{{captura:openworksheets-menu.webp|Editor d'OpenWorksheets amb el menú «Archivo» obert i «Ajustes de la ficha» assenyalat|OpenWorksheets: els ajustos són al menú «Arxiu» («Archivo» a la imatge).}}

{{captura:openworksheets-cifrar.webp|Ajustos de la fitxa a OpenWorksheets, a «Privacidad y seguridad», amb la casella per xifrar els lliuraments i la contrasenya assenyalades|OpenWorksheets: en marcar la casella apareix el lloc per escriure la contrasenya.}}

{{captura:openworksheets-compartir.webp|Tauler «Compartir con el alumnado» d'OpenWorksheets, amb la casella «URL pública de la ficha» i el botó «Generar enlace» assenyalats|OpenWorksheets: la icona «Compartir» obre aquest tauler. S'hi enganxa l'enllaç de Google Drive i es genera el de l'alumnat.}}

{{captura:openworksheets-entregas.webp|Pàgina de lliuraments d'OpenWorksheets amb el botó «Abrir archivos de entrega (.owsub)» assenyalat|OpenWorksheets: amb aquest botó s'obren els fitxers que envia l'alumnat.}}

El xifratge impedeix que altres persones llegeixin les respostes, però no demostra qui les ha escrit: una persona amb coneixements tècnics podria preparar un lliurament fals.
:::

::: plegado Si es fa servir un full de càlcul {#hoja-datos}
Als fulls de Google, [«Publica al web»](https://support.google.com/docs/answer/183965?hl=ca) pot deixar el full a la vista de qualsevol persona. No es fa servir amb dades de l'alumnat en cap format, tampoc en CSV, que és un fitxer amb totes les dades de la taula.

Amb [Apps Script](https://developers.google.com/apps-script/guides/web), el sistema de Google per programar els seus documents, el full pot continuar sent privat: el programa l'obre amb el permís del seu propietari. Per això es pregunta a la IA qui pot llegir les dades a través de l'aplicació, qui hi pot escriure i si algú podria enviar dades falses. Es prova amb dades inventades.
:::

::: plegado Per saber-ne més: què diu la protecció de dades {#proteccion-datos}
A Espanya, la [guia per a l'àmbit educatiu](https://www.aepd.es/guias/guia-proteccion-datos-ambito-educativo.pdf) de l'Agència Espanyola de Protecció de Dades (AEPD), del novembre del 2026, diu que un docent excedeix les seves competències si decideix pel seu compte fer servir plataformes digitals a l'aula sense complir els requisits legals. Aquests requisits els fixa el responsable del tractament, és a dir, qui respon davant la llei de l'ús de les dades.

L'AEPD també explica que les dades en què el nom s'ha canviat per un codi [continuen protegides per la llei](https://www.aepd.es/prensa-y-comunicacion/blog/anonimizacion-y-seudonimizacion). En altres països cal consultar les normes pròpies.
:::

## Privacitat i control {#privacidad}

Una aplicació publicada queda en mans de l'empresa o la institució que gestiona el lloc. **Si no envia dades personals, el risc és petit. Si envia noms, respostes o notes a un servidor, un ordinador connectat a internet que els rep, ha de ser un d'autoritzat pel centre**, mai una web qualsevol. Si calen dades de l'alumnat, convé veure abans [quines opcions hi ha](#datos).

**Per no dependre de cap lloc, convé desar sempre una còpia dels fitxers a l'ordinador.** Si l'empresa canvia les condicions o tanca, l'aplicació es pot portar a un altre lloc.

La mateixa aplicació també pot enviar dades sense que es noti, per exemple en carregar tipus de lletra, vídeos o comptadors d'altres webs. Abans de publicar-la, es demana a la IA que ho revisi. També busca claus, que són com contrasenyes per fer servir un servei i no s'han de publicar:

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

::: plegado Afegir la llicència i l'ús d'IA
El peu de l'aplicació ha de dir qui l'ha feta, amb quina [llicència](ayuda:licencia) es pot reutilitzar i que s'ha creat amb IA.

{{prompt:licencia}}
:::

::: plegado Donar-la a conèixer a altres docents {#darla-a-conocer-a-otros-docentes}
La comunitat [Vibe Coding Educativo](https://vibe-coding-educativo.github.io/) reuneix aplicacions dels seus membres al seu [repositori de recursos](https://vibe-coding-educativo.github.io/app_edu/). Hi ha [dues condicions](https://vibe-coding-educativo.github.io/app_edu/ayuda.html): que l'aplicació sigui gratuïta, sense versions de pagament, i que el seu codi tingui una [llicència oberta](ayuda:licencia). Per això, abans d'enviar-la s'hi [afegeixen la llicència i l'ús d'IA](#anadir-la-licencia-y-el-uso-de-ia).

1. Es publica l'aplicació i es comprova que l'enllaç s'obre en una [finestra privada](#probar-el-enlace-antes-de-darlo), sense demanar cap compte.
2. S'entra al [grup de Telegram](https://t.me/vceduca) de la comunitat.
3. S'envia l'enllaç al [Bot de IA Educativa](https://t.me/IAEducativa_bot), també a Telegram. El bot llegeix l'aplicació i en prepara la fitxa.
4. Es revisa la fitxa i s'hi dona el vistiplau. Aleshores es publica al repositori.

Per canviar-la o treure-la més endavant, s'escriu «/misrecursos» al bot.
:::
