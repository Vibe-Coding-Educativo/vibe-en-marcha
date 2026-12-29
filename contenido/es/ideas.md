paso: 0
titulo: Ideas para empezar
entrada: Para cuando no se sabe qué crear. Cada idea tiene un prompt para empezar. Lo que la ajusta a cada grupo es la conversación que viene después.

## Elegir una idea

Se copia el prompt y se pega en un chatbot, como en el [paso 1](paso-1.html), o en cualquiera de los otros pasos. El resultado es un punto de partida: después se prueba y [se sigue hablando con la IA](buenas-practicas.html#conversar).

Cada idea incluye la aplicación que se obtuvo con ese prompt, para probarla antes. Con otra IA, o al repetirlo, el resultado será distinto.

{{ideas}}

## Adaptar una aplicación que ya existe {#adaptar}

Muchas veces es más rápido partir de una aplicación hecha. Sirven las doce de esta página y cualquier otra cuya licencia lo permita. Se abre, se guarda con Ctrl + S (Cmd + S en Mac), se adjunta el archivo en el chatbot y se le cuenta, con palabras propias, **un solo cambio**. Estos prompts son ejemplos:

::: plegado Cambiar la edad
{{prompt:adaptar-edad}}
:::

::: plegado Añadir pistas
{{prompt:adaptar-pistas}}
:::

::: plegado Graduar la dificultad
{{prompt:adaptar-dificultad}}
:::

::: plegado Poner otros ejercicios
{{prompt:adaptar-ejercicios}}
:::

::: plegado Cambiar el idioma
{{prompt:adaptar-idioma}}

**Si no se domina ese idioma**, conviene revisar la traducción antes de publicar la aplicación: la IA puede equivocarse aunque suene muy segura.

1. **Pedir otra revisión.** Se [descarga](paso-1.html#descarga) la versión traducida y se adjunta en otra IA, o al menos en una conversación nueva. Se le dice, por ejemplo: «Revisa el francés de esta aplicación, también los botones, las pistas y los mensajes de error. Haz una lista de lo que esté mal o suene raro, dime en castellano qué significa cada frase y cómo la cambiarías. No cambies nada todavía». Con la lista delante, se decide qué cambiar, se pide y se descarga la versión nueva.
2. **Probarla entera en ese idioma.** Se abre y se usa con aciertos y fallos. Un texto traducido puede ocupar más que el original: se mira que ninguno quede cortado, también estrechando la ventana, como en un móvil. Si se escriben respuestas, se comprueba que da por buenas las correctas, con sus tildes y signos.
3. **Pedir a alguien que hable ese idioma que la use**, por ejemplo otro docente o una familia, y contar a la IA lo que vea mal. Es la comprobación que más vale: la de otra IA no la sustituye.

Si no la ha revisado nadie que hable el idioma, se le pide a la IA que lo diga en la propia aplicación, por ejemplo con «Traducción hecha con IA, sin revisar por un hablante».
:::

::: plegado Facilitar la lectura
{{prompt:adaptar-lectura}}
:::

Después de cada cambio conviene probar un acierto, un fallo seguido de un acierto y dos fallos seguidos. Así se ve si el cambio funciona y si lo demás sigue como estaba.

::: plegado La aplicación está en GitHub {#de-github}
Con Ctrl + S pueden quedarse fuera algunos archivos. Es mejor descargar el proyecto entero.

1. **Ir a su [repositorio](ayuda:repositorio).** Si la dirección de la aplicación es «nombre.github.io/aplicacion», suele estar en «github.com/nombre/aplicacion».
2. **Mirar la [licencia](ayuda:licencia)**, que GitHub suele mostrar en la parte de arriba de esa página. Dice qué se puede hacer y con qué condiciones, como citar a quien la creó. Si no aparece, puede estar indicada en la propia aplicación o en el texto de esa página. Si no la tiene, no se puede publicar una versión propia sin pedir permiso.
3. **Descargarla** con el botón «Code» > «Download ZIP» y descomprimirla en una carpeta nueva.
4. **Abrir esa carpeta** con el programa del [paso 3](paso-3.html) y contar el cambio. Por ejemplo: «Lee esta aplicación y dime qué permite su licencia. Después añade el gallego sin quitar los idiomas que tiene, también en los botones, los mensajes y los ejercicios. Pruébala y dime qué has cambiado». Si es un solo archivo HTML, también se puede adjuntar en un chatbot.
5. **[Publicar la versión propia](publicar.html)**, diciendo en ella de qué aplicación parte, quién la hizo y con qué licencia.
:::

::: plegado Para practicar: un cambio, de principio a fin {#practicar}
Sirve para ensayar la conversación con una aplicación que ya funciona, sin tener antes una idea propia.

1. **Buscar qué se puede mejorar.** Se abre [«Ordenar inventos en el tiempo»](https://vibe-coding-educativo.github.io/vibe-en-marcha/aplicaciones/es/cronologia.html), se colocan las seis tarjetas, dos de ellas mal a propósito, y se pulsa «Comprobar». Enseguida salen el orden correcto y las fechas, sin otro intento para corregirlo.
2. **Contarlo y pedir opinión.** Se guarda la aplicación, se adjunta en un chatbot y se le dice con palabras corrientes. Por ejemplo: «Cuando fallan, ven la solución enseguida y no vuelven a pensar. ¿Qué harías tú? No cambies nada todavía».
3. **Decidir.** Se elige una de sus propuestas o se le lleva la contraria con un motivo, como «Si señalas las que están mal, no tienen que pensar cuáles son. Di solo cuántas hay». Después se pide solo ese cambio.
4. **Comprobar.** Se [descarga la versión nueva](paso-1.html#descarga), se abre y se prueban tres casos: todo bien a la primera, un fallo seguido de un acierto y dos fallos seguidos.

Al primer fallo se tiene que saber que algo está mal, pero sin ver el orden correcto, y tiene que haber otro intento. La explicación con las fechas llega al final. Si no sale así, se le dice a la IA qué se ha visto y qué se esperaba.

Con una aplicación propia se hace lo mismo.
:::

## Partir de un material propio {#material}

Una ficha o unos apuntes pueden convertirse en una actividad interactiva. Se adjunta el documento en el chatbot con este prompt:

{{prompt:material}}

Después hay que comparar los enunciados y las soluciones con el original, porque la IA puede cambiarlos. El documento no debe tener nombres, notas ni otros datos del alumnado, y tiene que ser propio o con una licencia que permita adaptarlo.

::: plegado Partir de una hoja de cálculo {#hoja}
Una hoja que ya se utiliza en clase, aunque sea incómoda, también es un buen comienzo. A la IA se le da una copia con datos inventados.

1. **Preparar la copia.** Se hace una copia de la hoja y la original no se toca. En la copia se borran los datos reales, también los de otras pestañas y los comentarios, y se escriben cinco o seis filas inventadas con las mismas columnas. Las fórmulas se dejan.
2. **Contar qué se hace con ella.** Se adjunta la copia en un chatbot y se dice qué resulta incómodo. Por ejemplo: «Con esta hoja reparto el material del laboratorio y siempre me equivoco al sumar. ¿Cómo sería una página sencilla para hacerlo desde la tableta? Los datos son inventados».
3. **Pedir la primera versión** cuando la idea esté clara, en un solo archivo HTML. Se [descarga](paso-1.html#descarga) y se abre en el ordenador. Para usarla en una tableta conviene [publicarla](publicar.html) y abrirla con el enlace.
4. **Comprobar los resultados.** Se escriben en la aplicación los datos inventados de la copia y se comparan dos o tres resultados con los de esa copia. Tienen que coincidir. Si no coinciden, se le cuenta a la IA qué ha salido y qué se esperaba.
5. **Mirar si guarda lo escrito**, antes de dejar de usar la hoja. Una página puede perderlo al cerrarse. Se le pregunta a la IA si lo guarda y dónde, y se comprueba con los datos inventados: se cierra, se vuelve a abrir y se mira si siguen ahí.

**Las notas, las necesidades educativas y los demás datos reales del alumnado no se le dan a la IA de ninguna forma**, y tampoco se escriben en la vista previa del chat. Cambiar el nombre por un número no basta si se sigue sabiendo de quién es cada fila. Si la aplicación terminada va a utilizar esos datos, antes hay que saber si los envía a un servidor, que [tiene que estar autorizado por el centro](publicar.html#privacidad).
:::

### La misma ficha, para rellenarla en la pantalla {#rellenar}

Si no se quiere un juego, sino la ficha de siempre con huecos donde escribir:

1. Se adjunta la ficha (PDF, documento o foto) en un chatbot y se pide con palabras propias. Por ejemplo: «Convierte esta ficha en una página web para que el alumnado la rellene en la pantalla, en un solo archivo HTML que funcione sin conexión y se lea bien en un móvil. Conserva los enunciados y su orden. No corrijas ni pongas nota. Al final, pon un botón para guardarla en PDF o imprimirla con las respuestas enteras. No pidas el nombre ni envíes nada a internet».
2. Se [descarga el archivo](paso-1.html#descarga), se abre en el navegador y se compara con la ficha original. Después se rellena entera, con alguna respuesta larga, se pulsa el botón y se mira que en el PDF se lea todo.
3. Se [publica](publicar.html) y se prueba en los dispositivos del alumnado. Cada persona guarda su PDF y lo [entrega en el aula virtual](publicar.html#recoger), donde ya se sabe quién es. Si el botón no funciona en algún dispositivo, sirve una captura de pantalla.

Lo escrito puede perderse si se cierra la página antes de guardar el PDF. Conviene avisarlo en clase.

## Encontrar una idea propia

Funcionan mejor las ideas que parten de una dificultad concreta de la clase:

- **Algo que cuesta entender** porque no se ve: una simulación en la que se cambia un dato y se observa el resultado.
- **Algo que requiere práctica** con respuesta inmediata: ejercicios que expliquen los errores.
- **Una tarea que se repite** en el aula: repartir turnos, medir el tiempo o formar grupos.
- **Algo que hay que mirar desde varios lados**: una figura en tres dimensiones (3D) que se gira con el dedo, como un cuerpo geométrico, una molécula o el relieve de un terreno. Más abajo hay [un ejemplo](#ejemplo-3d).

No hace falta tenerla clara para empezar. Se le puede contar la dificultad a la IA y buscarla con ella, como en [esta conversación](buenas-practicas.html#conversar).

{{prompt:idea-propia}}

::: plegado Un ejemplo en 3D: figuras que se giran {#ejemplo-3d}
Sirve cualquier chatbot que pueda crear páginas web. Al principio conviene pedir pocas figuras y sencillas, como en este prompt, que es solo un punto de partida:

«Crea una actividad para que alumnado de 12 años relacione un cuerpo geométrico con sus vistas. Muestra en 3D, de uno en uno, un cubo, un prisma triangular, una pirámide de base cuadrada y un cilindro, que se giran con el ratón, el dedo o las flechas del teclado. Propón seis retos: aparece el dibujo plano de una vista, desde arriba, de frente o de lado, y hay que girar la figura hasta verla así. Al comprobar, di si es correcto; si no lo es, da una pista y deja otro intento, y después explica la solución. Dibuja las figuras sin cargar nada de otras webs. Hazlo como una página HTML, en un solo archivo, que funcione sola en el navegador, en el ordenador y en el móvil, y que no pida ni guarde datos personales.»

1. **Crearla.** Se copia el prompt y se pega en el chatbot, o se cuenta la idea con palabras propias. Tiene que salir una página con una figura que se gira y el dibujo de la vista que hay que buscar.
2. **Probarla en el ordenador.** Se [descarga](paso-1.html#descarga) y se abre en el navegador. Se giran las figuras con el ratón y con las flechas del teclado, y se hace un reto bien y otro mal. Si está bien, la aplicación tiene que decirlo; si no, dar una pista y dejar otro intento.
3. **Probarla en el aparato más antiguo que se vaya a utilizar.** El 3D exige más que una página corriente y puede ir a saltos. Para abrirla en una tableta o en un móvil conviene [publicarla](publicar.html) y usar el enlace. Allí se giran las figuras con el dedo.
4. **Seguir hablando.** Se le cuenta a la IA lo que se ha visto. Por ejemplo: «Al girarla con el dedo se mueve demasiado deprisa», o «En la tableta va a saltos. Dibuja las figuras de forma más sencilla, sin cambiar los retos».

Con otros temas, como una molécula o un relieve, hay que comparar además la figura con una fuente fiable, porque la IA puede equivocarse en la forma.
:::

En el [repositorio de recursos de Vibe Coding Educativo](https://vibe-coding-educativo.github.io/app_edu/) hay aplicaciones de otros docentes que también sirven de inspiración.

## Encontrar o preguntar {#encontrar}

Si una web ya tiene muchas fichas, o si se quiere preguntar a unos documentos, en [Buscar y preguntar](buscar-y-preguntar.html) se explica cómo pedir un buscador que entienda sinónimos y qué es un [RAG](ayuda:rag), como Gemini Notebook.
