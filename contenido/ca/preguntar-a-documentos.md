paso: 0
titulo: Preguntar a uns documents (RAG)
entrada: Un cercador propi perquè els agents consultin els documents abans de respondre.

## Què és un RAG {#rag}

Un RAG cerca en uns documents i respon amb el que hi troba. Els documents poden ser les normes d'un centre, uns apunts o les actes d'un equip. **Primer cerca i després respon**: localitza els fragments que tracten de la pregunta, encara que ho diguin amb altres paraules, i una IA redacta la resposta i indica d'on surt. Les sigles volen dir, en anglès, «generació augmentada per recuperació».

{{esquema:rag}}

Amb unes poques pàgines no cal: n'hi ha prou d'adjuntar-les al xat i preguntar.

## Un cercador propi per als agents {#agentes}

Un [agent](paso-5.html) que treballa a l'ordinador ja pot obrir fitxers i buscar-hi paraules. Amb centenars de documents triga més i no troba el que està dit d'una altra manera. Amb un RAG té el seu propi cercador: quan prepara una activitat, consulta primer les guies, les normes i els materials desats, i diu d'on surt cada cosa.

També serveix per preguntar directament. Es diu a l'agent «Què diuen les normes sobre els mòbils a les excursions?», i ell cerca i respon.

## Com demanar-lo a la IA {#pedir}

Es demana en un programa que treballi [a l'ordinador](paso-3.html): per exemple, Antigravity, ChatGPT (a l'apartat de **Codex**) o Claude (a la pestanya **Code**, amb subscripció de pagament). S'escriu: **«Vull muntar un RAG amb els meus documents»**, i es diu on són. No cal moure'ls ni reunir-los: poden ser en una carpeta o en diverses. La IA pregunta el que necessiti, el prepara i explica com es fa servir.

Quan estigui fet, se li pot dir: «Consulta'l sempre que treballis amb mi». I si s'afegeixen documents: «Posa al dia el RAG».

Per provar-lo, es pregunta alguna cosa de la qual se sap la resposta i alguna que no sigui als documents. Si falla, se li explica: «Li he preguntat per les excursions i ha respost amb la norma del menjador».

**Les carpetes no han de tenir dades de l'alumnat.** Encara que el RAG sigui a l'ordinador, la IA llegeix els fragments que troba, i gairebé sempre això vol dir enviar-los a l'empresa que l'ofereix.

::: plegado Si l'han de fer servir altres persones des d'un web
Es diu des del principi: «El farà servir el professorat des d'una pàgina web». Canvien dues coses:

- **La clau.** Si la resposta la redacta un servei d'internet, aquest servei dona una clau, que és com una contrasenya. No pot anar a la pàgina, perquè [qualsevol la podria copiar](https://aistudio.google.com/docs/api-key): cal un servidor, un ordinador connectat a internet que la guardi. Es pot preguntar a la IA: «On es guarda la clau i qui la podria veure?».
- **La despesa.** Hi pot haver una part gratuïta; a partir d'aquí es paga segons l'ús, i convé posar-hi un límit.

També cal llegir les condicions del servei: alguns fan servir el que se'ls envia gratis per millorar els seus productes. [Les del servei de Gemini per a aplicacions pròpies](https://aistudio.google.com/docs/terms), per exemple, no permeten les adreçades a menors de 18 anys i exigeixen la modalitat de pagament si les han de fer servir persones de l'Espai Econòmic Europeu, Suïssa o el Regne Unit.
:::

::: plegado Si els documents no poden sortir de l'ordinador {#sin-salir}
Es diu a la IA abans de donar-li cap document: «Els documents no poden sortir del meu ordinador». Es prepara tot amb documents inventats. La resposta la pot redactar una IA instal·lada a l'ordinador, que no cobra per l'ús i no envia els documents, tot i que necessita un equip potent i sol respondre pitjor. Els documents de veritat s'afegeixen al final, sense obrir aquesta carpeta amb el programa que ha creat el RAG.
:::

## Programes que ja ho fan {#propio}

Hi ha programes que ja porten un RAG a dins: es pugen els documents i es pregunta. Els documents s'envien a l'empresa que ofereix el programa, de manera que tampoc no han de tenir dades de l'alumnat. Dos exemples:

- **[Gemini Notebook](https://notebook.google.com/)**, que abans es deia NotebookLM. El quadern [es pot compartir amb un enllaç](https://support.google.com/gemininotebook/answer/16322204?hl=ca), i aquest enllaç es posa a l'aplicació o al web. Qui l'obri necessita un compte de Google; si és el del centre, [qui l'administra ha d'haver activat el programa](https://support.google.com/gemininotebook/answer/16164461?hl=ca).
- **Els projectes de Claude.** Amb poc material, la IA el llegeix sencer, també en els comptes gratuïts. Quan n'hi ha molt, cerca els fragments, però [només en els plans de pagament](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Un de propi té sentit si l'han de consultar els agents, si els documents no poden sortir de l'ordinador o si la resposta ha d'aparèixer dins d'una aplicació.

## Com fer-lo servir millor {#utilizar}

- **Una pregunta concreta funciona millor** que una de general, perquè la cerca encerta més.
- **Que no ho trobi no demostra que no hi sigui.** Es pot preguntar amb altres paraules.
- **Comptar o repassar-ho tot és el que fa pitjor.** Amb «quantes vegades es parla dels mòbils?», pot comptar només els fragments que ha trobat.
- **També s'equivoca.** Abans de donar per bona una resposta, s'obre la citació i es llegeix.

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
