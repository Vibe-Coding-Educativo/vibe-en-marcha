paso: 0
titulo: Preguntar a unos documentos (RAG)
entrada: Qué es un RAG, qué necesita para funcionar y cuándo merece la pena crear uno.

## Qué es un RAG {#rag}

Un RAG es un programa que contesta preguntas a partir de unos documentos concretos: las normas de un centro, unos apuntes, las actas de un equipo. **Primero busca y después contesta**: localiza los fragmentos que tratan de la pregunta, se los pasa a una IA y esta redacta la respuesta con ellos. Si está bien hecho, indica de dónde sale cada cosa.

Se hace así porque una IA solo puede leer una cantidad limitada de texto cada vez. Con unas pocas páginas, basta con dárselas enteras en el chat; con cientos de documentos, hay que elegir qué se le da. Las siglas significan, en inglés, «generación aumentada por recuperación».

{{esquema:rag}}

## Qué necesita para funcionar {#piezas}

Tiene cinco piezas. Las tres primeras se preparan antes de la primera pregunta; las otras dos trabajan cada vez que alguien pregunta.

- **Los documentos, en texto que se pueda leer.** Un PDF escaneado es una foto de la página, y hay que reconocer las letras. Algunos programas lo hacen solos; si no, se le puede pedir a la IA. Para comprobarlo, se pregunta por algo que esté en ese documento. Si un documento está anticuado o mal leído, la respuesta también saldrá mal.
- **Los fragmentos.** Cada documento se divide en trozos, por ejemplo de unos párrafos, y se apunta de qué documento y página sale cada uno. Así se puede poner después la cita.
- **El índice.** Es como el índice de un libro, pero ordenado por lo que significa cada fragmento y no solo por sus palabras. Por eso, al preguntar por «móviles», puede encontrar una norma que dice «teléfonos». Cuando cambia un documento, hay que ponerlo al día.
- **El buscador.** Compara la pregunta con el índice y elige los pocos fragmentos que más se le parecen.
- **La IA que redacta.** Recibe la pregunta y esos fragmentos, con la instrucción de contestar solo con ellos, citarlos y decir que no lo sabe si no está.

La IA que redacta solo ve lo que le ha pasado el buscador. Por eso, cuando una respuesta es mala, el fallo puede estar antes: el documento se leyó mal, el trozo se cortó por donde no debía o el buscador eligió otro.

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

Si el programa es un servicio de internet, los documentos se envían a la empresa que lo ofrece: no deben tener datos del alumnado, y hay que tener derecho a utilizarlos.

## Cuándo hace falta uno propio {#propio}

Hay programas que ya traen todas esas piezas montadas: se suben los documentos y se pregunta. Dos ejemplos:

- **[Gemini Notebook](https://notebook.google.com/)**, que antes se llamaba NotebookLM. El cuaderno [se puede compartir con un enlace](https://support.google.com/gemininotebook/answer/16322204?hl=es), y ese enlace se pone en la aplicación o en la web. Quien lo abra necesita una cuenta de Google; si es la del centro, [quien la administra tiene que haber activado el programa](https://support.google.com/gemininotebook/answer/16164461?hl=es).
- **Los proyectos de Claude.** Con poco material, la IA lo lee entero, también en las cuentas gratuitas. Cuando hay mucho, busca los fragmentos, pero [solo en los planes de pago](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Uno propio tiene sentido en tres casos: si los documentos no pueden salir del ordenador, si la respuesta tiene que aparecer dentro de la aplicación o si los va a consultar un agente mientras trabaja. Antes de empezar, conviene hablarlo con la IA, por ejemplo así:

«Tengo las normas y los documentos del centro en PDF y quiero que se les puedan hacer preguntas. Tiene que contestar solo con lo que digan, indicar el documento y la página, y decir que no lo sabe si no está. No hagas nada todavía: dime si me sirve un programa que ya lo haga, qué ganaría con uno propio, si se puede hacer gratis y adónde irían los documentos».

Si después se crea, hay tres cosas que vigilar:

- **La respuesta la escribe una IA.** Puede ser una instalada en el ordenador, que no cuesta nada y no envía los documentos a ningún sitio, aunque necesita un equipo potente y suele responder peor. Si es un servicio de internet, puede tener una parte gratuita; a partir de ahí se paga según el uso, y conviene poner un límite.
- **Si se utiliza un servicio de internet, su clave no puede ir en la página**, porque cualquiera podría copiarla. Hace falta un servidor que la guarde.
- **Hay que probarlo con preguntas cuya respuesta se conoce**, y también con alguna que no esté en los documentos, para ver si lo reconoce o se la inventa.

Si basta con encontrar el fragmento, sin una respuesta redactada, es suficiente un [buscador](buscador.html): es más sencillo, no cuesta nada y no se inventa respuestas.

## Para que lo consulten los agentes {#agentes}

Un [agente](paso-5.html) que trabaja en el ordenador ya puede abrir los archivos de una carpeta y buscar palabras en ellos. Si son pocos, no hace falta nada más. Con cientos de documentos tarda más y se le escapa lo que está dicho con otras palabras.

La solución es un buscador que encuentre por significado y que el agente pueda utilizar. Así, al preparar una actividad, busca primero en las guías, las normas y los materiales guardados, y dice de qué documento y página sale cada cosa. También sirve para preguntarle directamente.

Se le puede pedir así:

«Tengo muchos documentos en esta carpeta y quiero que los consultes cuando trabajes conmigo. Prepara un buscador que encuentre también lo que está dicho con otras palabras, que funcione en mi ordenador y sin coste, y que se ponga al día cuando añada documentos. Apunta en tus instrucciones que lo utilices antes de buscar en internet y que cites el documento y la página. Antes de hacerlo, explícame qué vas a instalar».

El buscador puede funcionar entero en el ordenador, pero **los fragmentos que encuentra los lee el agente**, y casi siempre eso significa enviarlos a la empresa que lo ofrece. En esa carpeta no debe haber datos del alumnado.
