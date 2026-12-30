paso: 0
titulo: Preguntar a uns documents (RAG)
entrada: Què és un RAG, què necessita per funcionar i quan val la pena crear-ne un.

## Què és un RAG {#rag}

Un RAG és un programa que respon preguntes a partir d'uns documents concrets: les normes d'un centre, uns apunts, les actes d'un equip. **Primer cerca i després respon**: localitza els fragments que tracten de la pregunta, els passa a una IA i aquesta redacta la resposta amb ells. Si està ben fet, indica d'on surt cada cosa.

Es fa així perquè una IA només pot llegir una quantitat limitada de text cada vegada. Amb unes poques pàgines, n'hi ha prou de donar-les-hi senceres al xat; amb centenars de documents, cal triar què se li dona. Les sigles volen dir, en anglès, «generació augmentada per recuperació».

{{esquema:rag}}

## Què necessita per funcionar {#piezas}

Té cinc peces. Les tres primeres es preparen abans de la primera pregunta; les altres dues treballen cada vegada que algú pregunta.

- **Els documents, en text que es pugui llegir.** Un PDF escanejat és una foto de la pàgina, i cal reconèixer-ne les lletres. Alguns programes ho fan sols; si no, es pot demanar a la IA. Per comprovar-ho, es pregunta per alguna cosa que sigui en aquell document. Si un document està antiquat o mal llegit, la resposta també sortirà malament.
- **Els fragments.** Cada document es divideix en trossos, per exemple d'uns quants paràgrafs, i s'apunta de quin document i de quina pàgina surt cadascun. Així després es pot posar la citació.
- **L'índex.** És com l'índex d'un llibre, però ordenat pel que significa cada fragment i no només per les seves paraules. Per això, en preguntar per «mòbils», pot trobar una norma que diu «telèfons». Quan canvia un document, cal posar-lo al dia.
- **El cercador.** Compara la pregunta amb l'índex i tria els pocs fragments que més s'hi assemblen.
- **La IA que redacta.** Rep la pregunta i aquests fragments, amb la instrucció de respondre només amb ells, citar-los i dir que no ho sap si no hi és.

La IA que redacta només veu el que li ha passat el cercador. Per això, quan una resposta és dolenta, l'error pot venir d'abans: el document es va llegir malament, el tros es va tallar per on no tocava o el cercador en va triar un altre.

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

Si el programa és un servei d'internet, els documents s'envien a l'empresa que l'ofereix: no han de tenir dades de l'alumnat, i cal tenir dret a fer-los servir.

## Quan en cal un de propi {#propio}

Hi ha programes que ja porten totes aquestes peces muntades: es pugen els documents i es pregunta. Dos exemples:

- **[Gemini Notebook](https://notebook.google.com/)**, que abans es deia NotebookLM. El quadern [es pot compartir amb un enllaç](https://support.google.com/gemininotebook/answer/16322204?hl=ca), i aquest enllaç es posa a l'aplicació o al web. Qui l'obri necessita un compte de Google; si és el del centre, [qui l'administra ha d'haver activat el programa](https://support.google.com/gemininotebook/answer/16164461?hl=ca).
- **Els projectes de Claude.** Amb poc material, la IA el llegeix sencer, també en els comptes gratuïts. Quan n'hi ha molt, cerca els fragments, però [només en els plans de pagament](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Un de propi té sentit en tres casos: si els documents no poden sortir de l'ordinador, si la resposta ha d'aparèixer dins de l'aplicació o si els ha de consultar un agent mentre treballa. Abans de començar, convé parlar-ne amb la IA, per exemple així:

«Tinc les normes i els documents del centre en PDF i vull que s'hi puguin fer preguntes. Ha de respondre només amb el que diguin, indicar el document i la pàgina, i dir que no ho sap si no hi és. No facis res encara: digue'm si em serveix un programa que ja ho faci, què guanyaria amb un de propi, si es pot fer gratis i on anirien els documents».

Si després es crea, hi ha tres coses que cal vigilar:

- **La resposta l'escriu una IA.** Pot ser una d'instal·lada a l'ordinador, que no costa res i no envia els documents enlloc, tot i que necessita un equip potent i sol respondre pitjor. Si és un servei d'internet, pot tenir una part gratuïta; a partir d'aquí es paga segons l'ús, i convé posar-hi un límit.
- **Si es fa servir un servei d'internet, la seva clau no pot anar a la pàgina**, perquè qualsevol la podria copiar. Cal un servidor que la guardi.
- **Cal provar-lo amb preguntes de resposta coneguda**, i també amb alguna que no sigui als documents, per veure si ho reconeix o se la inventa.

Si només cal trobar el fragment, sense una resposta redactada, n'hi ha prou amb un [cercador](buscador.html): és més senzill, no costa res i no s'inventa respostes.

## Perquè el consultin els agents {#agentes}

Un [agent](paso-5.html) que treballa a l'ordinador ja pot obrir els fitxers d'una carpeta i buscar-hi paraules. Si són pocs, no cal res més. Amb centenars de documents triga més i se li escapa el que està dit amb altres paraules.

La solució és un cercador que trobi per significat i que l'agent pugui fer servir. Així, quan prepara una activitat, busca primer a les guies, les normes i els materials desats, i diu de quin document i de quina pàgina surt cada cosa. També serveix per preguntar-li directament.

Se li pot demanar així:

«Tinc molts documents en aquesta carpeta i vull que els consultis quan treballis amb mi. Prepara un cercador que trobi també el que està dit amb altres paraules, que funcioni al meu ordinador i sense cost, i que es posi al dia quan hi afegeixi documents. Apunta a les teves instruccions que el facis servir abans de buscar a internet i que citis el document i la pàgina. Abans de fer-ho, explica'm què instal·laràs».

El cercador pot funcionar tot sencer a l'ordinador, però **els fragments que troba els llegeix l'agent**, i gairebé sempre això vol dir enviar-los a l'empresa que l'ofereix. En aquesta carpeta no hi ha d'haver dades de l'alumnat.
