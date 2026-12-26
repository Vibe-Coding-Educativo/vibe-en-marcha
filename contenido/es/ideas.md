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

No hace falta tenerla clara para empezar. Se le puede contar la dificultad a la IA y buscarla con ella, como en [esta conversación](buenas-practicas.html#conversar).

{{prompt:idea-propia}}

En el [repositorio de recursos de Vibe Coding Educativo](https://vibe-coding-educativo.github.io/app_edu/) hay aplicaciones de otros docentes que también sirven de inspiración.
