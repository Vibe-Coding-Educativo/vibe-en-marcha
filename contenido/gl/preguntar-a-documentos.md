paso: 0
titulo: Preguntar a uns documentos (RAG)
entrada: Que é un RAG, como pedirlle un á IA e que programas xa o fan.

## Que é un RAG {#rag}

Un RAG é un programa que contesta preguntas a partir duns documentos concretos: as normas dun centro, uns apuntamentos, as actas dun equipo. **Primeiro busca e despois contesta**: localiza os fragmentos que tratan da pregunta e unha IA redacta a resposta con eles. Se está ben feito, indica de onde sae cada cousa. As siglas significan, en inglés, «xeración aumentada por recuperación».

{{esquema:rag}}

Cunhas poucas páxinas non fai falta: abonda con achegalas no chat e preguntar. É útil cando hai tantos documentos que a IA non pode lelos todos dunha vez.

## Como pedirllo á IA {#pedir}

Non hai que saber como se fai por dentro. Hai que contar que documentos hai, quen vai preguntar e como teñen que ser as respostas. O máis cómodo é un programa que traballe cun cartafol, [no ordenador](paso-3.html).

::: paso
### Reunir os documentos

Cópianse nun cartafol novo, sen datos do alumnado: a IA que prepara o RAG pode lelos, e case sempre iso significa envialos á empresa que a ofrece. Tamén hai que ter dereito a utilizalos. Se non poden saír do ordenador, antes de seguir convén ler [que facer nese caso](#sin-salir).
:::

::: paso
### Contar que se necesita

[Ábrese o cartafol no programa](paso-3.html#abrir-la-carpeta) e, no cadro de texto, escríbese algo como isto. É un exemplo: cámbianse os datos polos propios.

```{=html}
<div class="copiable prompt"><p class="texto" tabindex="0">Neste cartafol hai uns sesenta PDF coas normas e os protocolos do meu centro. Algúns están escaneados e cambian unha vez ao ano. Quero facerlles preguntas coas miñas palabras e recibir a resposta: un RAG. Utilizareino só eu, neste ordenador. Ten que contestar só co que digan os documentos, indicar de que documento e páxina sae cada cousa e dicir que non o sabe se non está. Non sei programar e prefiro que non custe diñeiro. Non fagas nada aínda: dime se me abonda cun programa que xa o faga, que me propós, que habería que instalar, canto custaría e a onde se enviarían os documentos. Pregúntame o que che falte.</p><button type="button" class="copiar"><svg class="icono" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="14" x="8" y="8" rx="2" ry="2" /><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2" /></svg><span>Copiar o prompt</span></button></div>
```

Estes son os datos que máis lle axudan á IA:

- **Que documentos son**: de que tratan, cantos hai, en que formato están e se algún está escaneado.
- **Cada canto cambian**, para que sexa doado poñelo ao día.
- **Quen vai preguntar e desde onde**: unha soa persoa no seu ordenador ou varias desde unha páxina web. É o que máis cambia o resultado.
- **Como ten que contestar**: só cos documentos, coa cita e recoñecendo o que non atopa.
- **Que límites hai**: canto se pode gastar e se os documentos se poden enviar a un servizo de internet.
:::

::: paso
### Falar da proposta

A IA contestará cunha proposta e quizais con preguntas. Se algo non se entende, díselle: «Explícamo sen palabras técnicas», «Hai unha forma máis sinxela?» ou «Que tería que facer eu cada vez que cambie un documento?». Cando convence, pídeselle que empece con catro ou cinco documentos e que explique como se abre o RAG e onde se escriben as preguntas.
:::

::: paso
### Probalo con preguntas de resposta coñecida

Ábrese como dixese a IA e fanse varias preguntas das que se sabe a resposta e algunha que non estea nos documentos, para ver se o recoñece ou a inventa. Ábrese cada cita e compárase. O que falle cóntase tal como pasou: «Pregunteille polas excursións e contestou coa norma do comedor. Mira por que elixiu ese fragmento e corríxeo». Cando responde ben, pídeselle que engada os demais documentos.
:::

::: plegado Se o van utilizar outras persoas desde unha web
Dise desde o principio: «Utilizarao o profesorado desde unha páxina web». Cambian dúas cousas:

- **A clave.** Se a resposta a redacta un servizo de internet, ese servizo dá unha clave, que é como un contrasinal. Non pode ir na páxina, porque [calquera podería copiala](https://aistudio.google.com/docs/api-key): fai falta un servidor, un ordenador conectado a internet que a garde. Pódeselle preguntar á IA: «Onde se garda a clave e quen podería vela?».
- **O gasto.** Pode haber unha parte gratuíta; a partir de aí págase segundo o uso, e convén poñer un límite.

Tamén hai que ler as condicións do servizo: algúns utilizan o que se lles envía gratis para mellorar os seus produtos. [As do servizo de Gemini para aplicacións propias](https://aistudio.google.com/docs/terms), por exemplo, non permiten as dirixidas a menores de 18 anos e esixen a modalidade de pagamento se as van utilizar persoas do Espazo Económico Europeo, Suíza ou o Reino Unido.
:::

::: plegado Se os documentos non poden saír do ordenador {#sin-salir}
Díselle á IA antes de darlle ningún documento, e prepárase todo con documentos inventados. A resposta pode redactala unha IA instalada no ordenador, que non cobra polo uso e non envía os documentos, aínda que necesita un equipo potente e adoita responder peor. Os documentos de verdade engádense ao final, sen abrir ese cartafol co programa que creou o RAG.
:::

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

## Como utilizalo mellor {#utilizar}

- **Unha pregunta concreta funciona mellor** ca unha xeral, porque a busca acerta máis.
- **Que non o atope non demostra que non estea.** Pódese preguntar con outras palabras.
- **Contar ou repasalo todo é o que peor fai.** Con «cantas veces se fala dos móbiles?», pode contar só os fragmentos que atopou.
- **Tamén se equivoca.** Antes de dar por boa unha resposta, ábrese a cita e lese.

## Programas que xa o fan {#propio}

Hai programas que xa traen todas esas pezas: sóbense os documentos e pregúntase. Os documentos envíanse á empresa que ofrece o programa, así que tampouco deben ter datos do alumnado. Dous exemplos:

- **[Gemini Notebook](https://notebook.google.com/)**, que antes se chamaba NotebookLM. O caderno [pódese compartir cunha ligazón](https://support.google.com/gemininotebook/answer/16322204?hl=es), e esa ligazón ponse na aplicación ou na web. Quen a abra necesita unha conta de Google; se é a do centro, [quen a administra ten que ter activado o programa](https://support.google.com/gemininotebook/answer/16164461?hl=es).
- **Os proxectos de Claude.** Con pouco material, a IA leo enteiro, tamén nas contas gratuítas. Cando hai moito, busca os fragmentos, pero [só nos plans de pagamento](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Un propio ten sentido se os documentos non poden saír do ordenador, se a resposta ten que aparecer dentro dunha aplicación ou se os vai consultar un axente mentres traballa. Se abonda con atopar o fragmento, sen unha resposta redactada, é suficiente un [buscador](buscador.html): é máis sinxelo e non inventa respostas.

## Para que o consulten os axentes {#agentes}

Un [axente](paso-5.html) que traballa no ordenador xa pode abrir os ficheiros dun cartafol e buscar palabras neles. Con centos de documentos tarda máis e escápaselle o que está dito doutra maneira. Para iso serve un buscador por significado que o axente poida utilizar: ao preparar unha actividade, busca primeiro nas guías, nas normas e nos materiais gardados, e di de onde sae cada cousa.

Pódeselle pedir así:

«Teño moitos documentos neste cartafol e quero que os consultes cando traballes comigo. Prepara un buscador que atope tamén o que está dito con outras palabras, que funcione no meu ordenador e sen custo, e que se poña ao día cando engada documentos. Apunta nas túas instrucións que o utilices antes de buscar en internet e que cites o documento e a páxina. Antes de facelo, explícame que vas instalar».

O buscador pode funcionar enteiro no ordenador, pero **os fragmentos que atopa leos o axente**, e case sempre iso significa envialos á empresa que o ofrece. Nese cartafol non debe haber datos do alumnado.
