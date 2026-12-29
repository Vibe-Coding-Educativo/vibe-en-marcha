paso: 0
titulo: Buscar y preguntar
entrada: Cómo pedirle a la IA un buscador que entienda sinónimos y qué es un RAG, con Gemini Notebook como ejemplo.

## Qué hace falta en cada caso {#elegir}

- **Encontrar algo entre muchas fichas, actividades o recursos de una web**: un [buscador que entienda sinónimos](#sinonimos). Lleva al sitio donde está.
- **Preguntar a unos documentos y recibir una respuesta redactada**: un [RAG](#rag). Gemini Notebook ya lo hace, sin crear nada.
- **Que una aplicación propia conteste a partir de unos documentos**: un [RAG propio](#propio). Es lo más difícil, y casi nunca hace falta.

## Un buscador que entienda sinónimos {#sinonimos}

Un buscador sencillo solo encuentra las palabras exactas. Si una ficha se titula «Sorteo de turnos», quien escribe «elegir a alguien al azar» no la ve y piensa que no existe.

La IA puede arreglarlo con una lista de palabras que significan lo mismo y con las preguntas que haría la gente. Todo va dentro de la página: no hace falta un servidor ni una cuenta, y lo que se escribe no se envía a ningún sitio. El buscador de esta guía funciona así.

1. **Contar quién va a buscar y qué pasa ahora.** Por ejemplo: «Quiero que el buscador de esta web encuentre las fichas aunque se escriba con otras palabras, sin tildes o con alguna errata. Piensa cómo lo pediría alguien que no conoce el título. Lo que se escriba no puede salir de la página».
2. **Pedir que lo pruebe.** «Inventa veinte búsquedas como las que haría la gente, pruébalas y enséñame las que fallan».
3. **Probarlo con otra persona.** Se le dice qué tiene que encontrar, sin decirle el título, y se mira qué escribe. Lo que no encuentre se le cuenta a la IA: «Ha escrito "a quién le toca" y no sale el sorteo».

Al añadir una ficha nueva, hay que pedirle también sus sinónimos.

::: plegado Cuando la lista de sinónimos no basta {#significado}
Con miles de textos, o si cambian cada día, es difícil prever todas las palabras. Existe otra forma, la **búsqueda por significado**: un modelo de IA compara lo que quiere decir la pregunta con lo que dice cada texto, sin ninguna lista.

A cambio, hay que descargar ese modelo o tener un servidor. Para la web de una clase o de un centro no suele compensar. Ante la duda, se le pregunta a la IA: «Tengo unos trescientos textos. ¿Me basta con sinónimos o necesito buscar por significado? Dime qué cambia para quien usa la página y qué tendría que mantener yo».
:::

## Preguntar a unos documentos: qué es un RAG {#rag}

El ejemplo más conocido es **[Gemini Notebook](https://notebook.google.com/)**, que antes se llamaba NotebookLM. Se le dan unos documentos, se le hace una pregunta y contesta a partir de ellos, con citas que llevan al fragmento original.

Cuando hay muchos documentos, [extrae lo más importante para esa pregunta y con eso prepara la respuesta](https://support.google.com/gemininotebook/answer/16164461?hl=es). Eso es un RAG: **primero busca y después contesta**. Las siglas significan, en inglés, «generación aumentada por recuperación».

{{esquema:rag}}

Saberlo ayuda a utilizarlo mejor:

- **Una pregunta concreta funciona mejor** que una general, porque la búsqueda acierta más.
- **Que no lo encuentre no demuestra que no esté.** Se puede preguntar con otras palabras.
- **Contar o repasarlo todo es lo que peor hace.** Con «¿cuántas veces se habla de los móviles?», puede contar solo los fragmentos que ha encontrado.
- **También se equivoca.** Antes de dar por buena una respuesta, se abre la cita y se lee.

Los documentos se suben a los servidores de Google: no deben tener datos del alumnado, y hay que tener derecho a utilizarlos.

## Cuándo hace falta uno propio {#propio}

Casi siempre basta con Gemini Notebook. El cuaderno [se puede compartir con un enlace](https://support.google.com/gemininotebook/answer/16322204?hl=es), y ese enlace se pone en la aplicación o en la web. Quien lo abra necesita una cuenta de Google.

Un RAG propio tiene sentido en dos casos: si los documentos no pueden salir del ordenador o si la respuesta tiene que aparecer dentro de la aplicación. Antes de empezar, conviene hablarlo con la IA:

«Tengo las normas y los documentos del centro en PDF y quiero que se les puedan hacer preguntas. Tiene que contestar solo con lo que digan, indicar el documento y la página, y decir que no lo sabe si no está. No hagas nada todavía: dime si me basta con Gemini Notebook, qué ganaría con uno propio, cuánto costaría cada mes y adónde irían los documentos».

Si después se crea, hay tres cosas que vigilar:

- **La respuesta la escribe una IA**, y ese servicio suele pagarse según el uso. Con la aplicación abierta a todo el mundo, el gasto también lo está: hay que poner un límite.
- **La clave de ese servicio no puede ir en la página**, porque cualquiera podría copiarla. Hace falta un servidor que la guarde.
- **Hay que probarlo con preguntas cuya respuesta se conoce**, y también con alguna que no esté en los documentos, para ver si lo reconoce o se la inventa.

Si basta con encontrar el fragmento, sin una respuesta redactada, es suficiente un [buscador](#sinonimos): es más sencillo, no cuesta nada y no se inventa respuestas.
