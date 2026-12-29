paso: 0
titulo: Cercar i preguntar
entrada: Com demanar a la IA un cercador que entengui sinònims i què és un RAG, amb Gemini Notebook com a exemple.

## Què cal en cada cas {#elegir}

- **Trobar alguna cosa entre moltes fitxes, activitats o recursos d'un web**: un [cercador que entengui sinònims](#sinonimos). Porta al lloc on és.
- **Preguntar a uns documents i rebre una resposta redactada**: un [RAG](#rag). Gemini Notebook ja ho fa, sense crear res.
- **Que una aplicació pròpia respongui a partir d'uns documents**: un [RAG propi](#propio). És el més difícil, i gairebé mai no cal.

## Un cercador que entengui sinònims {#sinonimos}

Un cercador senzill només troba les paraules exactes. Si una fitxa es titula «Sorteig de torns», qui escriu «triar algú a l'atzar» no la veu i pensa que no existeix.

La IA ho pot arreglar amb una llista de paraules que volen dir el mateix i amb les preguntes que faria la gent. Tot va dins de la pàgina: no cal cap servidor ni cap compte, i el que s'escriu no s'envia enlloc. El cercador d'aquesta guia funciona així.

1. **Explicar qui cercarà i què passa ara.** Per exemple: «Vull que el cercador d'aquest web trobi les fitxes encara que s'escrigui amb altres paraules, sense accents o amb alguna errada. Pensa com ho demanaria algú que no coneix el títol. El que s'escrigui no pot sortir de la pàgina».
2. **Demanar que ho provi.** «Inventa vint cerques com les que faria la gent, prova-les i ensenya'm les que fallen».
3. **Provar-ho amb una altra persona.** Se li diu què ha de trobar, sense dir-li el títol, i es mira què escriu. El que no trobi s'explica a la IA: «Ha escrit "a qui li toca" i no surt el sorteig».

En afegir una fitxa nova, cal demanar-li també els sinònims.

::: plegado Quan la llista de sinònims no és suficient {#significado}
Amb milers de textos, o si canvien cada dia, és difícil preveure totes les paraules. Hi ha una altra manera, la **cerca per significat**: un model d'IA compara el que vol dir la pregunta amb el que diu cada text, sense cap llista.

A canvi, cal descarregar aquest model o tenir un servidor. Per al web d'una classe o d'un centre no sol compensar. En cas de dubte, es pregunta a la IA: «Tinc uns tres-cents textos. En tinc prou amb sinònims o necessito cercar per significat? Digue'm què canvia per a qui fa servir la pàgina i què hauria de mantenir jo».
:::

## Preguntar a uns documents: què és un RAG {#rag}

L'exemple més conegut és **[Gemini Notebook](https://notebook.google.com/)**, que abans es deia NotebookLM. Se li donen uns documents, se li fa una pregunta i respon a partir d'aquests documents, amb citacions que porten al fragment original.

Quan hi ha molts documents, [n'extreu el més important per a aquella pregunta i amb això prepara la resposta](https://support.google.com/gemininotebook/answer/16164461?hl=ca). Això és un RAG: **primer cerca i després respon**. Les sigles volen dir, en anglès, «generació augmentada per recuperació».

{{esquema:rag}}

Saber-ho ajuda a fer-lo servir millor:

- **Una pregunta concreta funciona millor** que una de general, perquè la cerca encerta més.
- **Que no ho trobi no demostra que no hi sigui.** Es pot preguntar amb altres paraules.
- **Comptar o repassar-ho tot és el que fa pitjor.** Amb «quantes vegades es parla dels mòbils?», pot comptar només els fragments que ha trobat.
- **També s'equivoca.** Abans de donar per bona una resposta, s'obre la citació i es llegeix.

Els documents es pugen als servidors de Google: no han de tenir dades de l'alumnat, i cal tenir dret a fer-los servir.

## Quan en cal un de propi {#propio}

Gairebé sempre n'hi ha prou amb Gemini Notebook. El quadern [es pot compartir amb un enllaç](https://support.google.com/gemininotebook/answer/16322204?hl=ca), i aquest enllaç es posa a l'aplicació o al web. Qui l'obri necessita un compte de Google.

Un RAG propi té sentit en dos casos: si els documents no poden sortir de l'ordinador o si la resposta ha d'aparèixer dins de l'aplicació. Abans de començar, convé parlar-ne amb la IA:

«Tinc les normes i els documents del centre en PDF i vull que s'hi puguin fer preguntes. Ha de respondre només amb el que diguin, indicar el document i la pàgina, i dir que no ho sap si no hi és. No facis res encara: digue'm si en tinc prou amb Gemini Notebook, què guanyaria amb un de propi, quant costaria cada mes i on anirien els documents».

Si després es crea, hi ha tres coses que cal vigilar:

- **La resposta l'escriu una IA**, i aquest servei se sol pagar segons l'ús. Amb l'aplicació oberta a tothom, la despesa també ho està: cal posar-hi un límit.
- **La clau d'aquest servei no pot anar a la pàgina**, perquè qualsevol la podria copiar. Cal un servidor que la guardi.
- **Cal provar-lo amb preguntes de resposta coneguda**, i també amb alguna que no sigui als documents, per veure si ho reconeix o se la inventa.

Si només cal trobar el fragment, sense una resposta redactada, n'hi ha prou amb un [cercador](#sinonimos): és més senzill, no costa res i no s'inventa respostes.
