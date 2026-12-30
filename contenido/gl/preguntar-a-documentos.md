paso: 0
titulo: Preguntar a uns documentos (RAG)
entrada: Que é un RAG, que necesita para funcionar e cando paga a pena crear un.

## Que é un RAG {#rag}

Un RAG é un programa que contesta preguntas a partir duns documentos concretos: as normas dun centro, uns apuntamentos, as actas dun equipo. **Primeiro busca e despois contesta**: localiza os fragmentos que tratan da pregunta, pásallos a unha IA e esta redacta a resposta con eles. Se está ben feito, indica de onde sae cada cousa.

Faise así porque unha IA só pode ler unha cantidade limitada de texto cada vez. Cunhas poucas páxinas, abonda con darllas enteiras no chat; con centos de documentos, hai que elixir que se lle dá. As siglas significan, en inglés, «xeración aumentada por recuperación».

{{esquema:rag}}

## Que necesita para funcionar {#piezas}

Ten cinco pezas. As tres primeiras prepáranse antes da primeira pregunta; as outras dúas traballan cada vez que alguén pregunta.

- **Os documentos, en texto que se poida ler.** Un PDF escaneado é unha foto da páxina, e hai que recoñecer as letras. Algúns programas fano sós; se non, pódeselle pedir á IA. Para comprobalo, pregúntase por algo que estea nese documento. Se un documento está anticuado ou mal lido, a resposta tamén sairá mal.
- **Os fragmentos.** Cada documento divídese en anacos, por exemplo duns parágrafos, e apúntase de que documento e páxina sae cada un. Así pódese poñer despois a cita.
- **O índice.** É como o índice dun libro, pero ordenado polo que significa cada fragmento e non só polas súas palabras. Por iso, ao preguntar por «móbiles», pode atopar unha norma que di «teléfonos». Cando cambia un documento, hai que poñelo ao día.
- **O buscador.** Compara a pregunta co índice e elixe os poucos fragmentos que máis se lle parecen.
- **A IA que redacta.** Recibe a pregunta e eses fragmentos, coa instrución de contestar só con eles, citalos e dicir que non o sabe se non está.

A IA que redacta só ve o que lle pasou o buscador. Por iso, cando unha resposta é mala, o fallo pode estar antes: o documento leuse mal, o anaco cortouse por onde non debía ou o buscador elixiu outro.

::: plegado Para saber máis: como se busca por significado
Outro modelo de IA converte cada fragmento nunha lista de números que representa o que quere dicir. Coa pregunta faise o mesmo, e elíxense os fragmentos cuxos números máis se parecen. En inglés, esas listas chámanse «embeddings».

A busca por significado pode pasar por alto un dato exacto, como un código ou o número dun artigo. Por iso adoita combinarse coa busca de palabras de sempre.

O corte dos anacos tamén importa. Se un di «nese caso, avisarase a familia» e o caso estaba no anaco anterior, xa non se entende. Para evitalo, pódese repetir en cada anaco un pouco do final do anterior.
:::

## Como utilizalo mellor {#utilizar}

- **Unha pregunta concreta funciona mellor** ca unha xeral, porque a busca acerta máis.
- **Que non o atope non demostra que non estea.** Pódese preguntar con outras palabras.
- **Contar ou repasalo todo é o que peor fai.** Con «cantas veces se fala dos móbiles?», pode contar só os fragmentos que atopou.
- **Tamén se equivoca.** Antes de dar por boa unha resposta, ábrese a cita e lese.

Se o programa é un servizo de internet, os documentos envíanse á empresa que o ofrece: non deben ter datos do alumnado, e hai que ter dereito a utilizalos.

## Cando fai falta un propio {#propio}

Hai programas que xa traen todas esas pezas montadas: sóbense os documentos e pregúntase. Dous exemplos:

- **[Gemini Notebook](https://notebook.google.com/)**, que antes se chamaba NotebookLM. O caderno [pódese compartir cunha ligazón](https://support.google.com/gemininotebook/answer/16322204?hl=es), e esa ligazón ponse na aplicación ou na web. Quen a abra necesita unha conta de Google; se é a do centro, [quen a administra ten que ter activado o programa](https://support.google.com/gemininotebook/answer/16164461?hl=es).
- **Os proxectos de Claude.** Con pouco material, a IA leo enteiro, tamén nas contas gratuítas. Cando hai moito, busca os fragmentos, pero [só nos plans de pagamento](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Un propio ten sentido en tres casos: se os documentos non poden saír do ordenador, se a resposta ten que aparecer dentro da aplicación ou se os vai consultar un axente mentres traballa. Antes de empezar, convén falalo coa IA, por exemplo así:

«Teño as normas e os documentos do centro en PDF e quero que se lles poidan facer preguntas. Ten que contestar só co que digan, indicar o documento e a páxina, e dicir que non o sabe se non está. Non fagas nada aínda: dime se me serve un programa que xa o faga, que gañaría cun propio, se se pode facer gratis e a onde irían os documentos».

Se despois se crea, hai tres cousas que vixiar:

- **A resposta escríbea unha IA.** Pode ser unha instalada no ordenador, que non custa nada e non envía os documentos a ningún sitio, aínda que necesita un equipo potente e adoita responder peor. Se é un servizo de internet, pode ter unha parte gratuíta; a partir de aí págase segundo o uso, e convén poñer un límite.
- **Se se utiliza un servizo de internet, a súa clave non pode ir na páxina**, porque calquera podería copiala. Fai falta un servidor que a garde.
- **Hai que probalo con preguntas das que se coñece a resposta**, e tamén con algunha que non estea nos documentos, para ver se o recoñece ou a inventa.

Se abonda con atopar o fragmento, sen unha resposta redactada, é suficiente un [buscador](buscador.html): é máis sinxelo, non custa nada e non inventa respostas.

## Para que o consulten os axentes {#agentes}

Un [axente](paso-5.html) que traballa no ordenador xa pode abrir os ficheiros dun cartafol e buscar palabras neles. Se son poucos, non fai falta nada máis. Con centos de documentos tarda máis e escápaselle o que está dito con outras palabras.

A solución é un buscador que atope por significado e que o axente poida utilizar. Así, ao preparar unha actividade, busca primeiro nas guías, nas normas e nos materiais gardados, e di de que documento e páxina sae cada cousa. Tamén serve para preguntarlle directamente.

Pódeselle pedir así:

«Teño moitos documentos neste cartafol e quero que os consultes cando traballes comigo. Prepara un buscador que atope tamén o que está dito con outras palabras, que funcione no meu ordenador e sen custo, e que se poña ao día cando engada documentos. Apunta nas túas instrucións que o utilices antes de buscar en internet e que cites o documento e a páxina. Antes de facelo, explícame que vas instalar».

O buscador pode funcionar enteiro no ordenador, pero **os fragmentos que atopa leos o axente**, e case sempre iso significa envialos á empresa que o ofrece. Nese cartafol non debe haber datos do alumnado.
