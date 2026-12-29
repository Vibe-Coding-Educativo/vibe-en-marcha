paso: 0
titulo: Preguntar a uns documentos (RAG)
entrada: Que é un RAG, con Gemini Notebook como exemplo, e cando paga a pena crear un.

## Que é un RAG {#rag}

O exemplo máis coñecido é **[Gemini Notebook](https://notebook.google.com/)**, que antes se chamaba NotebookLM. Dánselle uns documentos, faise unha pregunta e contesta a partir deles, con citas que levan ao fragmento orixinal.

Cando hai moitos documentos, [extrae o máis importante para esa pregunta e con iso prepara a resposta](https://support.google.com/gemininotebook/answer/16164461?hl=es). Iso é un RAG: **primeiro busca e despois contesta**. As siglas significan, en inglés, «xeración aumentada por recuperación».

{{esquema:rag}}

## Como utilizalo mellor {#utilizar}

- **Unha pregunta concreta funciona mellor** ca unha xeral, porque a busca acerta máis.
- **Que non o atope non demostra que non estea.** Pódese preguntar con outras palabras.
- **Contar ou repasalo todo é o que peor fai.** Con «cantas veces se fala dos móbiles?», pode contar só os fragmentos que atopou.
- **Tamén se equivoca.** Antes de dar por boa unha resposta, ábrese a cita e lese.

Os documentos sóbense aos servidores de Google: non deben ter datos do alumnado, e hai que ter dereito a utilizalos.

## Cando fai falta un propio {#propio}

Case sempre abonda con Gemini Notebook. O caderno [pódese compartir cunha ligazón](https://support.google.com/gemininotebook/answer/16322204?hl=es), e esa ligazón ponse na aplicación ou na web. Quen a abra necesita unha conta de Google.

Un RAG propio ten sentido en dous casos: se os documentos non poden saír do ordenador ou se a resposta ten que aparecer dentro da aplicación. Antes de empezar, convén falalo coa IA:

«Teño as normas e os documentos do centro en PDF e quero que se lles poidan facer preguntas. Ten que contestar só co que digan, indicar o documento e a páxina, e dicir que non o sabe se non está. Non fagas nada aínda: dime se me chega con Gemini Notebook, que gañaría cun propio, se se pode facer gratis e a onde irían os documentos».

Se despois se crea, hai tres cousas que vixiar:

- **A resposta escríbea unha IA.** Pode ser unha instalada no ordenador, que non custa nada e non envía os documentos a ningún sitio, aínda que necesita un equipo potente e adoita responder peor. Se é un servizo de internet, pode ter unha parte gratuíta; a partir de aí págase segundo o uso, e convén poñer un límite.
- **Se se utiliza un servizo de internet, a súa clave non pode ir na páxina**, porque calquera podería copiala. Fai falta un servidor que a garde.
- **Hai que probalo con preguntas das que se coñece a resposta**, e tamén con algunha que non estea nos documentos, para ver se o recoñece ou a inventa.

Se abonda con atopar o fragmento, sen unha resposta redactada, é suficiente un [buscador](buscador.html): é máis sinxelo, non custa nada e non inventa respostas.
