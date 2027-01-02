paso: 0
titulo: Conversar con la IA
entrada: Cómo pasar de un primer prompt a la aplicación que hace falta, con un ejemplo real.

## Una conversación real {#conversar}

**Un prompt sirve para empezar; la aplicación se hace conversando.** La IA conoce la técnica, y cada docente conoce a su grupo. Al hablar se juntan las dos cosas, y eso no cabe en un texto escrito de antemano.

Esta conversación es real. Se hizo para la guía con Claude, sin utilizar ninguna plantilla. Las respuestas de la IA están abreviadas.

{{dialogo}}

{{captura:dialogo-tabla.webp|Tabla con cuatro casillas: objetos grandes y pequeños que flotan, y grandes y pequeños que se hunden|La última pantalla, después de la conversación. La primera versión solo tenía dos listas: los que flotan y los que se hunden.}}

{{boton:Abrir la aplicación|../aplicaciones/es/flota.html}}

Hay cuatro cosas que la hicieron avanzar, y sirven para cualquier otra:

- **Contar la dificultad, no la aplicación.** La idea salió de la conversación.
- **Pedir opinión.** La IA propuso tres opciones, dijo cuál prefería y preguntó cómo se iba a utilizar.
- **Descartar con un motivo.** Una gráfica difícil para esa edad se dejó fuera antes de crearla.
- **Probar y contar las dudas.** Una pregunta sobre lo que podía entender la clase cambió los objetos y la pantalla final.

También hay que saber decidir: la IA propone, a veces con mucha seguridad, y la persona acepta, cambia o rechaza. Una aplicación hecha así corresponde al [nivel 4 del MIAE](evaluar.html#miae), el de la cocreación.

## Repetir hasta que quede bien {#repetir}

Casi ninguna aplicación queda bien a la primera. La primera versión sirve para ver la idea funcionando; las siguientes la convierten en algo que se puede llevar al aula. **La clave está en repetir con orden.**

{{ciclo}}

- **Probar como el alumnado.** Responder mal, dejar huecos, pulsar dos veces, llegar al final y abrirla en un móvil.
- **Hablar de un cambio cada vez.** Con cinco cambios juntos, es difícil saber cuál ha estropeado algo.
- **Decir qué se ve y qué se esperaba.** «No funciona» no ayuda; «al pulsar Siguiente en el último ejercicio no pasa nada, y debería salir el resumen», sí. También se puede pegar una captura de pantalla.
- **Guardar cada versión que funciona**, antes de pedir el cambio siguiente. En un chat, se [descarga](paso-1.html#descarga) el archivo y se le cambia el nombre, con un número: «fracciones-1.html», «fracciones-2.html»… Para volver atrás, se abre una conversación nueva, se adjunta la última que iba bien y se le dice a la IA: «Sigue a partir de esta versión», junto con el cambio que se quiere. Con un programa que trabaja en una carpeta ([en el ordenador](paso-3.html) o [en la terminal](paso-4.html)), se le pide a la IA que guarde una copia antes de cada cambio y, si algo falla, que vuelva a la anterior.
- **Repetir siempre las mismas pruebas.** Se apuntan tres o cuatro cosas que tienen que cumplirse y se comprueban después de cada cambio, [también las que no tienen que ver con él](#comprobar-cambios).
- **Parar a tiempo.** Está terminada cuando sirve para la clase, no cuando es perfecta.

::: plegado Comprobar que no se ha estropeado otra cosa {#comprobar-cambios}
Hay fallos que no se ven al abrir la aplicación, como un recuento de aciertos mal hecho. Una lista corta ayuda a descubrirlos antes de la clase.

1. **Apuntar la lista.** Para una práctica de fracciones, por ejemplo: al primer fallo sale una pista; al segundo, la explicación; el resumen cuenta bien los aciertos; se puede usar en el móvil.
2. **Guardar la versión que funciona**, antes de pedir el cambio, [como se explica más arriba](#repetir).
3. **Recorrer la lista entera después del cambio.** Se abre la versión nueva y se prueba cada punto. Para comprobar el recuento, se fallan dos preguntas a propósito y se mira si el resumen dice lo mismo. Si algo ha dejado de cumplirse, se vuelve a la versión guardada y se pide el cambio de otra manera.
4. **Pedir otra revisión, si la aplicación es larga o calcula resultados.** En otra IA, o al menos en una conversación nueva, se adjuntan las dos versiones, se pega la lista y se cuenta qué cambio se había pedido. Por ejemplo: «Te paso dos versiones de una aplicación, la anterior y la nueva, y la lista de lo que tiene que cumplir. Pedí que la pista se viera más grande. Dime qué ha cambiado, si hay algún cambio que no pedí, qué puntos de la lista no se cumplen y cuáles no has podido comprobar. No arregles nada».
5. **Probar a mano lo que la IA no haya podido comprobar**, y también los fallos que señale. Esta revisión tampoco lo encuentra todo: aunque no señale nada, puede quedar algún fallo.
:::

::: plegado Un ejemplo real: una pista en lugar de la respuesta {#un-ejemplo-real}
{{ejemplo-iteracion}}
:::

::: plegado De la idea al aula: el recorrido completo en siete puntos {#aula}
1. **Elegir una dificultad concreta**, como comparar fracciones. Se tiene que poder decir en una frase qué se va a aprender.
2. **Contársela a la IA**, hablar de cómo podría ser y crear la primera versión, como [en el chat](paso-1.html).
3. **Probar un acierto y un fallo.** En los dos casos tiene que quedar claro qué ha pasado.
4. **Hablar con la IA de un solo problema**, por ejemplo que da la solución al primer fallo, y decidir el cambio.
5. **Repetir las pruebas** y [revisar que el contenido es correcto](evaluar.html).
6. **[Conseguir el enlace](publicar.html#enlace)** y abrirlo desde fuera de la propia cuenta.
7. **Guardar una copia del archivo** para poder seguir otro día.
:::

::: plegado Cuando la IA no acierta: qué hacer si el fallo sigue {#cuando-la-ia-no-acierta}
Si después de dos o tres intentos el fallo sigue, insistir con lo mismo suele empeorarlo. Es mejor volver a la última versión que funcionaba y pedir otro enfoque, o empezar una conversación nueva con la aplicación y una descripción clara del problema.

{{prompt:atasco}}
:::

## Que además quede bonita {#bonita}

No hace falta una IA especial ni saber diseño: sirve cualquier chatbot, como los de [En el chat](paso-1.html). Si no se le dice nada del aspecto, puede salir un diseño parecido a muchos otros. También esto se habla:

1. **Decir para quién es y qué ambiente se busca**: «Que sea visualmente atractiva, para alumnado de 8 años, como un cuento ilustrado».
2. **Pedir varios diseños antes de elegir**: «Enséñame tres estilos distintos de la primera pantalla».
3. **Enseñarle un ejemplo.** Se adjunta una captura de una página que guste y se le dice por qué: los colores, el tipo de letra o el orden. Se toma el estilo, [sin copiar las imágenes](imagenes.html) ni los logotipos.
4. **Contar lo que se ve**, y pedir los cambios de uno en uno: «Todo parece igual de importante» o «Los botones se ven apagados».
5. **Mirarla en un móvil** y comprobar que el texto se lee bien sobre el fondo.

::: plegado Para saber más: señalar en la pantalla lo que se quiere cambiar {#senalar}
En Google AI Studio, una de las webs para [crear sin instalar nada](paso-2.html), hay un [modo de anotación](https://aistudio.google.com/docs/aistudio-build-mode) («Annotation mode»): se marca una parte de la aplicación y se escribe qué cambio se quiere.
:::
