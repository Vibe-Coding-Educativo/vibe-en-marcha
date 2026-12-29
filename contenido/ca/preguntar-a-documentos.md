paso: 0
titulo: Preguntar a uns documents (RAG)
entrada: Què és un RAG, amb Gemini Notebook com a exemple, i quan val la pena crear-ne un.

## Què és un RAG {#rag}

L'exemple més conegut és **[Gemini Notebook](https://notebook.google.com/)**, que abans es deia NotebookLM. Se li donen uns documents, se li fa una pregunta i respon a partir d'aquests documents, amb citacions que porten al fragment original.

Quan hi ha molts documents, [n'extreu el més important per a aquella pregunta i amb això prepara la resposta](https://support.google.com/gemininotebook/answer/16164461?hl=ca). Això és un RAG: **primer cerca i després respon**. Les sigles volen dir, en anglès, «generació augmentada per recuperació».

{{esquema:rag}}

## Com fer-lo servir millor {#utilizar}

- **Una pregunta concreta funciona millor** que una de general, perquè la cerca encerta més.
- **Que no ho trobi no demostra que no hi sigui.** Es pot preguntar amb altres paraules.
- **Comptar o repassar-ho tot és el que fa pitjor.** Amb «quantes vegades es parla dels mòbils?», pot comptar només els fragments que ha trobat.
- **També s'equivoca.** Abans de donar per bona una resposta, s'obre la citació i es llegeix.

Els documents es pugen als servidors de Google: no han de tenir dades de l'alumnat, i cal tenir dret a fer-los servir.

## Quan en cal un de propi {#propio}

Gairebé sempre n'hi ha prou amb Gemini Notebook. El quadern [es pot compartir amb un enllaç](https://support.google.com/gemininotebook/answer/16322204?hl=ca), i aquest enllaç es posa a l'aplicació o al web. Qui l'obri necessita un compte de Google.

Un RAG propi té sentit en dos casos: si els documents no poden sortir de l'ordinador o si la resposta ha d'aparèixer dins de l'aplicació. Abans de començar, convé parlar-ne amb la IA:

«Tinc les normes i els documents del centre en PDF i vull que s'hi puguin fer preguntes. Ha de respondre només amb el que diguin, indicar el document i la pàgina, i dir que no ho sap si no hi és. No facis res encara: digue'm si en tinc prou amb Gemini Notebook, què guanyaria amb un de propi, si es pot fer gratis i on anirien els documents».

Si després es crea, hi ha tres coses que cal vigilar:

- **La resposta l'escriu una IA.** Pot ser una d'instal·lada a l'ordinador, que no costa res i no envia els documents enlloc, tot i que necessita un equip potent i sol respondre pitjor. Si és un servei d'internet, pot tenir una part gratuïta; a partir d'aquí es paga segons l'ús, i convé posar-hi un límit.
- **Si es fa servir un servei d'internet, la seva clau no pot anar a la pàgina**, perquè qualsevol la podria copiar. Cal un servidor que la guardi.
- **Cal provar-lo amb preguntes de resposta coneguda**, i també amb alguna que no sigui als documents, per veure si ho reconeix o se la inventa.

Si només cal trobar el fragment, sense una resposta redactada, n'hi ha prou amb un [cercador](buscador.html): és més senzill, no costa res i no s'inventa respostes.
