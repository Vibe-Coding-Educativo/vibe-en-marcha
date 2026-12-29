paso: 0
titulo: Buscar e preguntar
entrada: Como pedirlle á IA un buscador que entenda sinónimos e que é un RAG, con Gemini Notebook como exemplo.

## Que fai falta en cada caso {#elegir}

- **Atopar algo entre moitas fichas, actividades ou recursos dunha web**: un [buscador que entenda sinónimos](#sinonimos). Leva ao sitio onde está.
- **Preguntar a uns documentos e recibir unha resposta redactada**: un [RAG](#rag). Gemini Notebook xa o fai, sen crear nada.
- **Que unha aplicación propia conteste a partir duns documentos**: un [RAG propio](#propio). É o máis difícil, e case nunca fai falta.

## Un buscador que entenda sinónimos {#sinonimos}

Un buscador sinxelo só atopa as palabras exactas. Se unha ficha se titula «Sorteo de quendas», quen escribe «elixir a alguén ao chou» non a ve e pensa que non existe.

A IA pode arranxalo cunha lista de palabras que significan o mesmo e coas preguntas que faría a xente. Todo vai dentro da páxina: non fai falta un servidor nin unha conta, e o que se escribe non se envía a ningures. O buscador desta guía funciona así.

1. **Contar quen vai buscar e que pasa agora.** Por exemplo: «Quero que o buscador desta web atope as fichas aínda que se escriba con outras palabras, sen tiles ou con algunha errata. Pensa como o pediría alguén que non coñece o título. O que se escriba non pode saír da páxina».
2. **Pedir que o probe.** «Inventa vinte buscas como as que faría a xente, próbaas e ensíname as que fallan».
3. **Probalo con outra persoa.** Dise que ten que atopar, sen dicirlle o título, e mírase que escribe. O que non atope cóntaselle á IA: «Escribiu "a quen lle toca" e non sae o sorteo».

Ao engadir unha ficha nova, hai que pedirlle tamén os seus sinónimos.

::: plegado Cando a lista de sinónimos non abonda {#significado}
Con miles de textos, ou se cambian cada día, é difícil prever todas as palabras. Existe outra forma, a **busca por significado**: un modelo de IA compara o que quere dicir a pregunta co que di cada texto, sen ningunha lista.

A cambio, hai que descargar ese modelo ou ter un servidor. Para a web dunha clase ou dun centro non adoita compensar. Ante a dúbida, pregúntaselle á IA: «Teño uns trescentos textos. Chégame con sinónimos ou necesito buscar por significado? Dime que cambia para quen usa a páxina e que tería que manter eu».
:::

## Preguntar a uns documentos: que é un RAG {#rag}

O exemplo máis coñecido é **[Gemini Notebook](https://notebook.google.com/)**, que antes se chamaba NotebookLM. Dánselle uns documentos, faise unha pregunta e contesta a partir deles, con citas que levan ao fragmento orixinal.

Cando hai moitos documentos, [extrae o máis importante para esa pregunta e con iso prepara a resposta](https://support.google.com/gemininotebook/answer/16164461?hl=es). Iso é un RAG: **primeiro busca e despois contesta**. As siglas significan, en inglés, «xeración aumentada por recuperación».

{{esquema:rag}}

Sabelo axuda a utilizalo mellor:

- **Unha pregunta concreta funciona mellor** ca unha xeral, porque a busca acerta máis.
- **Que non o atope non demostra que non estea.** Pódese preguntar con outras palabras.
- **Contar ou repasalo todo é o que peor fai.** Con «cantas veces se fala dos móbiles?», pode contar só os fragmentos que atopou.
- **Tamén se equivoca.** Antes de dar por boa unha resposta, ábrese a cita e lese.

Os documentos sóbense aos servidores de Google: non deben ter datos do alumnado, e hai que ter dereito a utilizalos.

## Cando fai falta un propio {#propio}

Case sempre abonda con Gemini Notebook. O caderno [pódese compartir cunha ligazón](https://support.google.com/gemininotebook/answer/16322204?hl=es), e esa ligazón ponse na aplicación ou na web. Quen a abra necesita unha conta de Google.

Un RAG propio ten sentido en dous casos: se os documentos non poden saír do ordenador ou se a resposta ten que aparecer dentro da aplicación. Antes de empezar, convén falalo coa IA:

«Teño as normas e os documentos do centro en PDF e quero que se lles poidan facer preguntas. Ten que contestar só co que digan, indicar o documento e a páxina, e dicir que non o sabe se non está. Non fagas nada aínda: dime se me chega con Gemini Notebook, que gañaría cun propio, canto custaría cada mes e a onde irían os documentos».

Se despois se crea, hai tres cousas que vixiar:

- **A resposta escríbea unha IA**, e ese servizo adoita pagarse segundo o uso. Coa aplicación aberta a todo o mundo, o gasto tamén o está: hai que poñer un límite.
- **A clave dese servizo non pode ir na páxina**, porque calquera podería copiala. Fai falta un servidor que a garde.
- **Hai que probalo con preguntas das que se coñece a resposta**, e tamén con algunha que non estea nos documentos, para ver se o recoñece ou a inventa.

Se abonda con atopar o fragmento, sen unha resposta redactada, é suficiente un [buscador](#sinonimos): é máis sinxelo, non custa nada e non inventa respostas.
