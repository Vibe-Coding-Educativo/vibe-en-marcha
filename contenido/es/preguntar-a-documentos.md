paso: 0
titulo: Preguntar a unos documentos (RAG)
entrada: Qué es un RAG, cómo pedirle uno a la IA y qué programas ya lo hacen.

## Qué es un RAG {#rag}

Un RAG es un programa que contesta preguntas a partir de unos documentos concretos: las normas de un centro, unos apuntes, las actas de un equipo. **Primero busca y después contesta**: localiza los fragmentos que tratan de la pregunta y una IA redacta la respuesta con ellos. Si está bien hecho, indica de dónde sale cada cosa. Las siglas significan, en inglés, «generación aumentada por recuperación».

{{esquema:rag}}

Con unas pocas páginas no hace falta: basta con adjuntarlas en el chat y preguntar. Es útil cuando hay tantos documentos que la IA no puede leerlos todos de una vez.

## Cómo pedírselo a la IA {#pedir}

No hay que saber cómo se hace por dentro. Hay que contar qué documentos hay, quién va a preguntar y cómo tienen que ser las respuestas. Lo más cómodo es un programa que trabaje con una carpeta, [en el ordenador](paso-3.html).

::: paso
### Reunir los documentos

Se copian en una carpeta nueva, sin datos del alumnado: la IA que prepara el RAG puede leerlos, y casi siempre eso significa enviarlos a la empresa que la ofrece. También hay que tener derecho a utilizarlos. Si no pueden salir del ordenador, antes de seguir conviene leer [qué hacer en ese caso](#sin-salir).
:::

::: paso
### Contar qué se necesita

[Se abre la carpeta en el programa](paso-3.html#abrir-la-carpeta) y, en el cuadro de texto, se escribe algo como esto. Es un ejemplo: se cambian los datos por los propios.

```{=html}
<div class="copiable prompt"><p class="texto" tabindex="0">En esta carpeta hay unos sesenta PDF con las normas y los protocolos de mi centro. Algunos están escaneados y cambian una vez al año. Quiero hacerles preguntas con mis palabras y recibir la respuesta: un RAG. Lo utilizaré solo yo, en este ordenador. Tiene que contestar solo con lo que digan los documentos, indicar de qué documento y página sale cada cosa y decir que no lo sabe si no está. No sé programar y prefiero que no cueste dinero. No hagas nada todavía: dime si me basta con un programa que ya lo haga, qué me propones, qué habría que instalar, cuánto costaría y adónde se enviarían los documentos. Pregúntame lo que te falte.</p><button type="button" class="copiar"><svg class="icono" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="14" x="8" y="8" rx="2" ry="2" /><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2" /></svg><span>Copiar el prompt</span></button></div>
```

Estos son los datos que más ayudan a la IA:

- **Qué documentos son**: de qué tratan, cuántos hay, en qué formato están y si alguno está escaneado.
- **Cada cuánto cambian**, para que sea fácil ponerlo al día.
- **Quién va a preguntar y desde dónde**: una sola persona en su ordenador o varias desde una página web. Es lo que más cambia el resultado.
- **Cómo tiene que contestar**: solo con los documentos, con la cita y reconociendo lo que no encuentra.
- **Qué límites hay**: cuánto se puede gastar y si los documentos pueden enviarse a un servicio de internet.
:::

::: paso
### Hablar de la propuesta

La IA contestará con una propuesta y quizá con preguntas. Si algo no se entiende, se le dice: «Explícamelo sin palabras técnicas», «¿Hay una forma más sencilla?» o «¿Qué tendría que hacer yo cada vez que cambie un documento?». Cuando convence, se le pide que empiece con cuatro o cinco documentos y que explique cómo se abre el RAG y dónde se escriben las preguntas.
:::

::: paso
### Probarlo con preguntas de respuesta conocida

Se abre como haya dicho la IA y se hacen varias preguntas cuya respuesta se sabe y alguna que no esté en los documentos, para ver si lo reconoce o se la inventa. Se abre cada cita y se compara. Lo que falle se cuenta tal como ha pasado: «Le he preguntado por las excursiones y ha contestado con la norma del comedor. Mira por qué ha elegido ese fragmento y corrígelo». Cuando responde bien, se le pide que añada los demás documentos.
:::

::: plegado Si lo van a utilizar otras personas desde una web
Se dice desde el principio: «Lo utilizará el profesorado desde una página web». Cambian dos cosas:

- **La clave.** Si la respuesta la redacta un servicio de internet, ese servicio da una clave, que es como una contraseña. No puede ir en la página, porque [cualquiera podría copiarla](https://aistudio.google.com/docs/api-key): hace falta un servidor, un ordenador conectado a internet que la guarde. Se le puede preguntar a la IA: «¿Dónde se guarda la clave y quién podría verla?».
- **El gasto.** Puede haber una parte gratuita; a partir de ahí se paga según el uso, y conviene poner un límite.

También hay que leer las condiciones del servicio: algunos utilizan lo que se les envía gratis para mejorar sus productos. [Las del servicio de Gemini para aplicaciones propias](https://aistudio.google.com/docs/terms), por ejemplo, no permiten las dirigidas a menores de 18 años y exigen la modalidad de pago si las van a utilizar personas del Espacio Económico Europeo, Suiza o el Reino Unido.
:::

::: plegado Si los documentos no pueden salir del ordenador {#sin-salir}
Se le dice a la IA antes de darle ningún documento, y se prepara todo con documentos inventados. La respuesta puede redactarla una IA instalada en el ordenador, que no cobra por el uso y no envía los documentos, aunque necesita un equipo potente y suele responder peor. Los documentos de verdad se añaden al final, sin abrir esa carpeta con el programa que ha creado el RAG.
:::

## Qué necesita para funcionar {#piezas}

La IA prepara estas cinco piezas. Conocerlas ayuda a entender su propuesta y a encontrar un fallo.

- **Los documentos**, en texto que se pueda leer. Un PDF escaneado es una foto, y antes hay que reconocer las letras; se le puede pedir a la IA.
- **Los fragmentos**: cada documento se divide en trozos, y se apunta de qué página sale cada uno.
- **El índice**, que ordena los fragmentos por lo que significan. Así, al preguntar por «móviles», puede encontrar una norma que dice «teléfonos». Cuando cambia un documento, hay que ponerlo al día.
- **El buscador**, que elige los fragmentos que más se parecen a la pregunta.
- **La IA que redacta**, que contesta solo con esos fragmentos.

Si una respuesta es mala, el fallo puede estar antes de la redacción: el documento se leyó mal, el trozo se cortó por donde no debía o el buscador eligió otro.

::: plegado Para saber más: cómo se busca por significado
Otro modelo de IA convierte cada fragmento en una lista de números que representa lo que quiere decir. Con la pregunta se hace lo mismo, y se eligen los fragmentos cuyos números más se parecen. En inglés, esas listas se llaman «embeddings».

La búsqueda por significado puede pasar por alto un dato exacto, como un código o el número de un artículo. Por eso se suele combinar con la búsqueda de palabras de siempre.

El corte de los trozos también importa. Si uno dice «en ese caso, se avisará a la familia» y el caso estaba en el trozo anterior, ya no se entiende. Para evitarlo, se puede repetir en cada trozo un poco del final del anterior.
:::

## Cómo utilizarlo mejor {#utilizar}

- **Una pregunta concreta funciona mejor** que una general, porque la búsqueda acierta más.
- **Que no lo encuentre no demuestra que no esté.** Se puede preguntar con otras palabras.
- **Contar o repasarlo todo es lo que peor hace.** Con «¿cuántas veces se habla de los móviles?», puede contar solo los fragmentos que ha encontrado.
- **También se equivoca.** Antes de dar por buena una respuesta, se abre la cita y se lee.

## Programas que ya lo hacen {#propio}

Hay programas que ya traen todas esas piezas: se suben los documentos y se pregunta. Los documentos se envían a la empresa que los ofrece, así que tampoco deben tener datos del alumnado. Dos ejemplos:

- **[Gemini Notebook](https://notebook.google.com/)**, que antes se llamaba NotebookLM. El cuaderno [se puede compartir con un enlace](https://support.google.com/gemininotebook/answer/16322204?hl=es), y ese enlace se pone en la aplicación o en la web. Quien lo abra necesita una cuenta de Google; si es la del centro, [quien la administra tiene que haber activado el programa](https://support.google.com/gemininotebook/answer/16164461?hl=es).
- **Los proyectos de Claude.** Con poco material, la IA lo lee entero, también en las cuentas gratuitas. Cuando hay mucho, busca los fragmentos, pero [solo en los planes de pago](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Uno propio tiene sentido si los documentos no pueden salir del ordenador, si la respuesta tiene que aparecer dentro de una aplicación o si los va a consultar un agente mientras trabaja. Si basta con encontrar el fragmento, sin una respuesta redactada, es suficiente un [buscador](buscador.html): es más sencillo y no se inventa respuestas.

## Para que lo consulten los agentes {#agentes}

Un [agente](paso-5.html) que trabaja en el ordenador ya puede abrir los archivos de una carpeta y buscar palabras en ellos. Con cientos de documentos tarda más y se le escapa lo que está dicho de otra manera. Para eso sirve un buscador por significado que el agente pueda utilizar: al preparar una actividad, busca primero en las guías, las normas y los materiales guardados, y dice de dónde sale cada cosa.

Se le puede pedir así:

«Tengo muchos documentos en esta carpeta y quiero que los consultes cuando trabajes conmigo. Prepara un buscador que encuentre también lo que está dicho con otras palabras, que funcione en mi ordenador y sin coste, y que se ponga al día cuando añada documentos. Apunta en tus instrucciones que lo utilices antes de buscar en internet y que cites el documento y la página. Antes de hacerlo, explícame qué vas a instalar».

El buscador puede funcionar entero en el ordenador, pero **los fragmentos que encuentra los lee el agente**, y casi siempre eso significa enviarlos a la empresa que lo ofrece. En esa carpeta no debe haber datos del alumnado.
