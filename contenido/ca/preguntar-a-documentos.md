paso: 0
titulo: Preguntar a uns documents (RAG)
entrada: Què és un RAG, com demanar-ne un a la IA i quins programes ja ho fan.

## Què és un RAG {#rag}

Un RAG és un programa que respon preguntes a partir d'uns documents concrets: les normes d'un centre, uns apunts, les actes d'un equip. **Primer cerca i després respon**: localitza els fragments que tracten de la pregunta i una IA redacta la resposta amb ells. Si està ben fet, indica d'on surt cada cosa. Les sigles volen dir, en anglès, «generació augmentada per recuperació».

{{esquema:rag}}

Amb unes poques pàgines no cal: n'hi ha prou d'adjuntar-les al xat i preguntar. És útil quan hi ha tants documents que la IA no els pot llegir tots d'una vegada.

## Com demanar-lo a la IA {#pedir}

No cal saber com es fa per dins. Cal explicar quins documents hi ha, qui preguntarà i com han de ser les respostes. El més còmode és un programa que treballi amb una carpeta, [a l'ordinador](paso-3.html).

::: paso
### Reunir els documents

Es copien en una carpeta nova, sense dades de l'alumnat: la IA que prepara el RAG els pot llegir, i gairebé sempre això vol dir enviar-los a l'empresa que l'ofereix. També cal tenir dret a fer-los servir. Si no poden sortir de l'ordinador, abans de continuar convé llegir [què cal fer en aquest cas](#sin-salir).
:::

::: paso
### Explicar què es necessita

[S'obre la carpeta al programa](paso-3.html#abrir-la-carpeta) i, al quadre de text, s'escriu una cosa com aquesta. És un exemple: es canvien les dades per les pròpies.

```{=html}
<div class="copiable prompt"><p class="texto" tabindex="0">En aquesta carpeta hi ha uns seixanta PDF amb les normes i els protocols del meu centre. Alguns estan escanejats i canvien un cop l'any. Vull fer-los preguntes amb les meves paraules i rebre la resposta: un RAG. El faré servir només jo, en aquest ordinador. Ha de respondre només amb el que diguin els documents, indicar de quin document i de quina pàgina surt cada cosa i dir que no ho sap si no hi és. No sé programar i prefereixo que no costi diners. No facis res encara: digue'm si en tinc prou amb un programa que ja ho faci, què em proposes, què caldria instal·lar, quant costaria i on s'enviarien els documents. Pregunta'm el que et falti.</p><button type="button" class="copiar"><svg class="icono" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="14" x="8" y="8" rx="2" ry="2" /><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2" /></svg><span>Copiar el prompt</span></button></div>
```

Aquestes són les dades que més ajuden la IA:

- **Quins documents són**: de què tracten, quants n'hi ha, en quin format estan i si algun està escanejat.
- **Cada quant canvien**, perquè sigui fàcil posar-lo al dia.
- **Qui preguntarà i des d'on**: una sola persona al seu ordinador o diverses des d'una pàgina web. És el que més canvia el resultat.
- **Com ha de respondre**: només amb els documents, amb la citació i reconeixent el que no troba.
- **Quins límits hi ha**: quant es pot gastar i si els documents es poden enviar a un servei d'internet.
:::

::: paso
### Parlar de la proposta

La IA respondrà amb una proposta i potser amb preguntes. Si alguna cosa no s'entén, se li diu: «Explica-m'ho sense paraules tècniques», «Hi ha una manera més senzilla?» o «Què hauria de fer jo cada vegada que canviï un document?». Quan convenç, se li demana que comenci amb quatre o cinc documents i que expliqui com s'obre el RAG i on s'escriuen les preguntes.
:::

::: paso
### Provar-lo amb preguntes de resposta coneguda

S'obre com hagi dit la IA i es fan diverses preguntes de les quals se sap la resposta i alguna que no sigui als documents, per veure si ho reconeix o se la inventa. S'obre cada citació i es compara. El que falli s'explica tal com ha passat: «Li he preguntat per les excursions i ha respost amb la norma del menjador. Mira per què ha triat aquest fragment i corregeix-ho». Quan respon bé, se li demana que hi afegeixi la resta de documents.
:::

::: plegado Si l'han de fer servir altres persones des d'un web
Es diu des del principi: «El farà servir el professorat des d'una pàgina web». Canvien dues coses:

- **La clau.** Si la resposta la redacta un servei d'internet, aquest servei dona una clau, que és com una contrasenya. No pot anar a la pàgina, perquè [qualsevol la podria copiar](https://aistudio.google.com/docs/api-key): cal un servidor, un ordinador connectat a internet que la guardi. Es pot preguntar a la IA: «On es guarda la clau i qui la podria veure?».
- **La despesa.** Hi pot haver una part gratuïta; a partir d'aquí es paga segons l'ús, i convé posar-hi un límit.

També cal llegir les condicions del servei: alguns fan servir el que se'ls envia gratis per millorar els seus productes. [Les del servei de Gemini per a aplicacions pròpies](https://aistudio.google.com/docs/terms), per exemple, no permeten les adreçades a menors de 18 anys i exigeixen la modalitat de pagament si les han de fer servir persones de l'Espai Econòmic Europeu, Suïssa o el Regne Unit.
:::

::: plegado Si els documents no poden sortir de l'ordinador {#sin-salir}
Es diu a la IA abans de donar-li cap document, i es prepara tot amb documents inventats. La resposta la pot redactar una IA instal·lada a l'ordinador, que no cobra per l'ús i no envia els documents, tot i que necessita un equip potent i sol respondre pitjor. Els documents de veritat s'afegeixen al final, sense obrir aquesta carpeta amb el programa que ha creat el RAG.
:::

## Què necessita per funcionar {#piezas}

La IA prepara aquestes cinc peces. Conèixer-les ajuda a entendre la seva proposta i a trobar un error.

- **Els documents**, en text que es pugui llegir. Un PDF escanejat és una foto, i abans cal reconèixer-ne les lletres; es pot demanar a la IA.
- **Els fragments**: cada document es divideix en trossos, i s'apunta de quina pàgina surt cadascun.
- **L'índex**, que ordena els fragments pel que signifiquen. Així, en preguntar per «mòbils», pot trobar una norma que diu «telèfons». Quan canvia un document, cal posar-lo al dia.
- **El cercador**, que tria els fragments que més s'assemblen a la pregunta.
- **La IA que redacta**, que respon només amb aquests fragments.

Si una resposta és dolenta, l'error pot venir d'abans de la redacció: el document es va llegir malament, el tros es va tallar per on no tocava o el cercador en va triar un altre.

::: plegado Per saber-ne més: com se cerca per significat
Un altre model d'IA converteix cada fragment en una llista de nombres que representa el que vol dir. Amb la pregunta es fa el mateix, i es trien els fragments amb els nombres més semblants. En anglès, aquestes llistes es diuen «embeddings».

La cerca per significat pot passar per alt una dada exacta, com un codi o el número d'un article. Per això se sol combinar amb la cerca de paraules de sempre.

El tall dels trossos també importa. Si un diu «en aquest cas, s'avisarà la família» i el cas era al tros anterior, ja no s'entén. Per evitar-ho, es pot repetir a cada tros una mica del final de l'anterior.
:::

## Com fer-lo servir millor {#utilizar}

- **Una pregunta concreta funciona millor** que una de general, perquè la cerca encerta més.
- **Que no ho trobi no demostra que no hi sigui.** Es pot preguntar amb altres paraules.
- **Comptar o repassar-ho tot és el que fa pitjor.** Amb «quantes vegades es parla dels mòbils?», pot comptar només els fragments que ha trobat.
- **També s'equivoca.** Abans de donar per bona una resposta, s'obre la citació i es llegeix.

## Programes que ja ho fan {#propio}

Hi ha programes que ja porten totes aquestes peces: es pugen els documents i es pregunta. Els documents s'envien a l'empresa que ofereix el programa, de manera que tampoc no han de tenir dades de l'alumnat. Dos exemples:

- **[Gemini Notebook](https://notebook.google.com/)**, que abans es deia NotebookLM. El quadern [es pot compartir amb un enllaç](https://support.google.com/gemininotebook/answer/16322204?hl=ca), i aquest enllaç es posa a l'aplicació o al web. Qui l'obri necessita un compte de Google; si és el del centre, [qui l'administra ha d'haver activat el programa](https://support.google.com/gemininotebook/answer/16164461?hl=ca).
- **Els projectes de Claude.** Amb poc material, la IA el llegeix sencer, també en els comptes gratuïts. Quan n'hi ha molt, cerca els fragments, però [només en els plans de pagament](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Un de propi té sentit si els documents no poden sortir de l'ordinador, si la resposta ha d'aparèixer dins d'una aplicació o si els ha de consultar un agent mentre treballa. Si només cal trobar el fragment, sense una resposta redactada, n'hi ha prou amb un [cercador](buscador.html): és més senzill i no s'inventa respostes.

## Perquè el consultin els agents {#agentes}

Un [agent](paso-5.html) que treballa a l'ordinador ja pot obrir els fitxers d'una carpeta i buscar-hi paraules. Amb centenars de documents triga més i se li escapa el que està dit d'una altra manera. Per a això serveix un cercador per significat que l'agent pugui fer servir: quan prepara una activitat, busca primer a les guies, les normes i els materials desats, i diu d'on surt cada cosa.

Se li pot demanar així:

«Tinc molts documents en aquesta carpeta i vull que els consultis quan treballis amb mi. Prepara un cercador que trobi també el que està dit amb altres paraules, que funcioni al meu ordinador i sense cost, i que es posi al dia quan hi afegeixi documents. Apunta a les teves instruccions que el facis servir abans de buscar a internet i que citis el document i la pàgina. Abans de fer-ho, explica'm què instal·laràs».

El cercador pot funcionar tot sencer a l'ordinador, però **els fragments que troba els llegeix l'agent**, i gairebé sempre això vol dir enviar-los a l'empresa que l'ofereix. En aquesta carpeta no hi ha d'haver dades de l'alumnat.
