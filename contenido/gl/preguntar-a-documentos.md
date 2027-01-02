paso: 0
titulo: Preguntar a uns documentos (RAG)
entrada: Un buscador propio para que os axentes consulten os documentos antes de contestar.

## Que é un RAG {#rag}

Un RAG busca nuns documentos e contesta co que atopa. Os documentos poden ser as normas dun centro, uns apuntamentos ou as actas dun equipo. **Primeiro busca e despois contesta**: localiza os fragmentos que tratan da pregunta, aínda que o digan con outras palabras, e unha IA redacta a resposta e indica de onde sae. As siglas significan, en inglés, «xeración aumentada por recuperación».

{{esquema:rag}}

Cunhas poucas páxinas non fai falta: abonda con achegalas no chat e preguntar.

## Un buscador propio para os axentes {#agentes}

Un [axente](paso-5.html) que traballa no ordenador xa pode abrir ficheiros e buscar palabras neles. Con centos de documentos tarda máis e non atopa o que está dito doutra maneira. Cun RAG ten o seu propio buscador: ao preparar unha actividade, consulta primeiro as guías, as normas e os materiais gardados, e di de onde sae cada cousa.

Tamén serve para preguntar directamente. Díselle ao axente «Que din as normas sobre os móbiles nas excursións?», e el busca e contesta.

## Como pedirllo á IA {#pedir}

Pídese nun programa que traballe [no ordenador](paso-3.html): por exemplo, Antigravity, ChatGPT (na parte de **Codex**) ou Claude (na lapela **Code**, con subscrición de pago). Escríbese: **«Quero montar un RAG cos meus documentos»**, e dise onde están. Non fai falta movelos nin reunilos: poden estar nun cartafol ou en varios. A IA pregunta o que necesite, prepárao e explica como se utiliza.

Cando estea feito, pódeselle dicir: «Consúltao sempre que traballes comigo». E se se engaden documentos: «Pon ao día o RAG».

Para probalo, pregúntase algo do que se sabe a resposta e algo que non estea nos documentos. Se falla, cóntaselle: «Pregunteille polas excursións e contestou coa norma do comedor».

**Os cartafoles non deben ter datos do alumnado.** Aínda que o RAG estea no ordenador, a IA le os fragmentos que atopa, e case sempre iso significa envialos á empresa que a ofrece.

::: plegado Se o van utilizar outras persoas desde unha web
Dise desde o principio: «Utilizarao o profesorado desde unha páxina web». Cambian dúas cousas:

- **A clave.** Se a resposta a redacta un servizo de internet, ese servizo dá unha clave, que é como un contrasinal. Non pode ir na páxina, porque [calquera podería copiala](https://aistudio.google.com/docs/api-key): fai falta un servidor, un ordenador conectado a internet que a garde. Pódeselle preguntar á IA: «Onde se garda a clave e quen podería vela?».
- **O gasto.** Pode haber unha parte gratuíta; a partir de aí págase segundo o uso, e convén poñer un límite.

Tamén hai que ler as condicións do servizo: algúns utilizan o que se lles envía gratis para mellorar os seus produtos. [As do servizo de Gemini para aplicacións propias](https://aistudio.google.com/docs/terms), por exemplo, non permiten as dirixidas a menores de 18 anos e esixen a modalidade de pagamento se as van utilizar persoas do Espazo Económico Europeo, Suíza ou o Reino Unido.
:::

::: plegado Se os documentos non poden saír do ordenador {#sin-salir}
Díselle á IA antes de darlle ningún documento: «Os documentos non poden saír do meu ordenador». Prepárase todo con documentos inventados. A resposta pode redactala unha IA instalada no ordenador, que non cobra polo uso e non envía os documentos, aínda que necesita un equipo potente e adoita responder peor. Os documentos de verdade engádense ao final, sen abrir ese cartafol co programa que creou o RAG.
:::

## Programas que xa o fan {#propio}

Hai programas que xa levan un RAG dentro: sóbense os documentos e pregúntase. Os documentos envíanse á empresa que ofrece o programa, así que tampouco deben ter datos do alumnado. Dous exemplos:

- **[Gemini Notebook](https://notebook.google.com/)**, que antes se chamaba NotebookLM. O caderno [pódese compartir cunha ligazón](https://support.google.com/gemininotebook/answer/16322204?hl=es), e esa ligazón ponse na aplicación ou na web. Quen a abra necesita unha conta de Google; se é a do centro, [quen a administra ten que ter activado o programa](https://support.google.com/gemininotebook/answer/16164461?hl=es).
- **Os proxectos de Claude.** Con pouco material, a IA leo enteiro, tamén nas contas gratuítas. Cando hai moito, busca os fragmentos, pero [só nos plans de pagamento](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Un propio ten sentido se o van consultar os axentes, se os documentos non poden saír do ordenador ou se a resposta ten que aparecer dentro dunha aplicación.

## Como utilizalo mellor {#utilizar}

- **Unha pregunta concreta funciona mellor** ca unha xeral, porque a busca acerta máis.
- **Que non o atope non demostra que non estea.** Pódese preguntar con outras palabras.
- **Contar ou repasalo todo é o que peor fai.** Con «cantas veces se fala dos móbiles?», pode contar só os fragmentos que atopou.
- **Tamén se equivoca.** Antes de dar por boa unha resposta, ábrese a cita e lese.

## Que necesita para funcionar {#piezas}

A IA prepara estas cinco pezas. Coñecelas axuda a entender a súa proposta e a atopar un fallo.

- **Os documentos**, en texto que se poida ler. Un PDF escaneado é unha foto, e antes hai que recoñecer as letras; pódeselle pedir á IA.
- **Os fragmentos**: cada documento divídese en anacos, e apúntase de que páxina sae cada un.
- **O índice**, que ordena os fragmentos polo que significan. Así, ao preguntar por «móbiles», pode atopar unha norma que di «teléfonos». Cando cambia un documento, hai que poñelo ao día.
- **O buscador**, que elixe os fragmentos que máis se parecen á pregunta.
- **A IA que redacta**, que contesta só con eses fragmentos.

Se unha resposta é mala, o fallo pode estar antes da redacción: o documento leuse mal, o anaco cortouse por onde non debía ou o buscador elixiu outro.

::: plegado Para saber máis: como se busca por significado
Outro modelo de IA converte cada fragmento nunha lista de números que representa o que quere dicir. Coa pregunta faise o mesmo, e elíxense os fragmentos cuxos números máis se parecen. En inglés, esas listas chámanse «embeddings».

A busca por significado pode pasar por alto un dato exacto, como un código ou o número dun artigo. Por iso adoita combinarse coa busca de palabras de sempre.

O corte dos anacos tamén importa. Se un di «nese caso, avisarase a familia» e o caso estaba no anaco anterior, xa non se entende. Para evitalo, pódese repetir en cada anaco un pouco do final do anterior.
:::
