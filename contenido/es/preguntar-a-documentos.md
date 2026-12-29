paso: 0
titulo: Preguntar a unos documentos (RAG)
entrada: Qué es un RAG, con Gemini Notebook como ejemplo, y cuándo merece la pena crear uno.

## Qué es un RAG {#rag}

El ejemplo más conocido es **[Gemini Notebook](https://notebook.google.com/)**, que antes se llamaba NotebookLM. Se le dan unos documentos, se le hace una pregunta y contesta a partir de ellos, con citas que llevan al fragmento original.

Cuando hay muchos documentos, [extrae lo más importante para esa pregunta y con eso prepara la respuesta](https://support.google.com/gemininotebook/answer/16164461?hl=es). Eso es un RAG: **primero busca y después contesta**. Las siglas significan, en inglés, «generación aumentada por recuperación».

{{esquema:rag}}

## Cómo utilizarlo mejor {#utilizar}

- **Una pregunta concreta funciona mejor** que una general, porque la búsqueda acierta más.
- **Que no lo encuentre no demuestra que no esté.** Se puede preguntar con otras palabras.
- **Contar o repasarlo todo es lo que peor hace.** Con «¿cuántas veces se habla de los móviles?», puede contar solo los fragmentos que ha encontrado.
- **También se equivoca.** Antes de dar por buena una respuesta, se abre la cita y se lee.

Los documentos se suben a los servidores de Google: no deben tener datos del alumnado, y hay que tener derecho a utilizarlos.

## Cuándo hace falta uno propio {#propio}

Casi siempre basta con Gemini Notebook. El cuaderno [se puede compartir con un enlace](https://support.google.com/gemininotebook/answer/16322204?hl=es), y ese enlace se pone en la aplicación o en la web. Quien lo abra necesita una cuenta de Google.

Un RAG propio tiene sentido en tres casos: si los documentos no pueden salir del ordenador, si la respuesta tiene que aparecer dentro de la aplicación o si los va a consultar un agente mientras trabaja. Antes de empezar, conviene hablarlo con la IA:

«Tengo las normas y los documentos del centro en PDF y quiero que se les puedan hacer preguntas. Tiene que contestar solo con lo que digan, indicar el documento y la página, y decir que no lo sabe si no está. No hagas nada todavía: dime si me basta con Gemini Notebook, qué ganaría con uno propio, si se puede hacer gratis y adónde irían los documentos».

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
