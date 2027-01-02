paso: 0
titulo: Preguntar a unos documentos (RAG)
entrada: Un buscador propio para que los agentes consulten los documentos antes de contestar.

## Qué es un RAG {#rag}

Un RAG busca en unos documentos y contesta con lo que encuentra. Los documentos pueden ser las normas de un centro, unos apuntes o las actas de un equipo. **Primero busca y después contesta**: localiza los fragmentos que tratan de la pregunta, aunque lo digan con otras palabras, y una IA redacta la respuesta e indica de dónde sale. Las siglas significan, en inglés, «generación aumentada por recuperación».

{{esquema:rag}}

Con unas pocas páginas no hace falta: basta con adjuntarlas en el chat y preguntar.

## Un buscador propio para los agentes {#agentes}

Un [agente](paso-5.html) que trabaja en el ordenador ya puede abrir archivos y buscar palabras en ellos. Con cientos de documentos tarda más y no encuentra lo que está dicho de otra manera. Con un RAG tiene su propio buscador: al preparar una actividad, consulta primero las guías, las normas y los materiales guardados, y dice de dónde sale cada cosa.

También sirve para preguntar directamente. Se le dice al agente «¿Qué dicen las normas sobre los móviles en las excursiones?», y él busca y contesta.

## Cómo pedírselo a la IA {#pedir}

Se pide en un programa que trabaje [en el ordenador](paso-3.html): por ejemplo, Antigravity, ChatGPT (en la parte de **Codex**) o Claude (en la pestaña **Code**, con suscripción de pago). Se escribe: **«Quiero montar un RAG con mis documentos»**, y se dice dónde están. No hace falta moverlos ni reunirlos: pueden estar en una carpeta o en varias. La IA pregunta lo que necesite, lo prepara y explica cómo se utiliza.

Cuando esté hecho, se le puede decir: «Consúltalo siempre que trabajes conmigo». Y si se añaden documentos: «Pon al día el RAG».

Para probarlo, se pregunta algo cuya respuesta se sabe y algo que no esté en los documentos. Si falla, se le cuenta: «Le he preguntado por las excursiones y ha contestado con la norma del comedor».

**Las carpetas no deben tener datos del alumnado.** Aunque el RAG esté en el ordenador, la IA lee los fragmentos que encuentra, y casi siempre eso significa enviarlos a la empresa que la ofrece.

::: plegado Si lo van a utilizar otras personas desde una web
Se dice desde el principio: «Lo utilizará el profesorado desde una página web». Cambian dos cosas:

- **La clave.** Si la respuesta la redacta un servicio de internet, ese servicio da una clave, que es como una contraseña. No puede ir en la página, porque [cualquiera podría copiarla](https://aistudio.google.com/docs/api-key): hace falta un servidor, un ordenador conectado a internet que la guarde. Se le puede preguntar a la IA: «¿Dónde se guarda la clave y quién podría verla?».
- **El gasto.** Puede haber una parte gratuita; a partir de ahí se paga según el uso, y conviene poner un límite.

También hay que leer las condiciones del servicio: algunos utilizan lo que se les envía gratis para mejorar sus productos. [Las del servicio de Gemini para aplicaciones propias](https://aistudio.google.com/docs/terms), por ejemplo, no permiten las dirigidas a menores de 18 años y exigen la modalidad de pago si las van a utilizar personas del Espacio Económico Europeo, Suiza o el Reino Unido.
:::

::: plegado Si los documentos no pueden salir del ordenador {#sin-salir}
Se le dice a la IA antes de darle ningún documento: «Los documentos no pueden salir de mi ordenador». Se prepara todo con documentos inventados. La respuesta puede redactarla una IA instalada en el ordenador, que no cobra por el uso y no envía los documentos, aunque necesita un equipo potente y suele responder peor. Los documentos de verdad se añaden al final, sin abrir esa carpeta con el programa que ha creado el RAG.
:::

## Programas que ya lo hacen {#propio}

Hay programas que ya llevan un RAG dentro: se suben los documentos y se pregunta. Los documentos se envían a la empresa que los ofrece, así que tampoco deben tener datos del alumnado. Dos ejemplos:

- **[Gemini Notebook](https://notebook.google.com/)**, que antes se llamaba NotebookLM. El cuaderno [se puede compartir con un enlace](https://support.google.com/gemininotebook/answer/16322204?hl=es), y ese enlace se pone en la aplicación o en la web. Quien lo abra necesita una cuenta de Google; si es la del centro, [quien la administra tiene que haber activado el programa](https://support.google.com/gemininotebook/answer/16164461?hl=es).
- **Los proyectos de Claude.** Con poco material, la IA lo lee entero, también en las cuentas gratuitas. Cuando hay mucho, busca los fragmentos, pero [solo en los planes de pago](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Uno propio tiene sentido si lo van a consultar los agentes, si los documentos no pueden salir del ordenador o si la respuesta tiene que aparecer dentro de una aplicación.

## Cómo utilizarlo mejor {#utilizar}

- **Una pregunta concreta funciona mejor** que una general, porque la búsqueda acierta más.
- **Que no lo encuentre no demuestra que no esté.** Se puede preguntar con otras palabras.
- **Contar o repasarlo todo es lo que peor hace.** Con «¿cuántas veces se habla de los móviles?», puede contar solo los fragmentos que ha encontrado.
- **También se equivoca.** Antes de dar por buena una respuesta, se abre la cita y se lee.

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
