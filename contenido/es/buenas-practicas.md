paso: 0
titulo: Buenas prácticas
entrada: Costumbres que ahorran tiempo y evitan problemas. Sirven para los cinco pasos.

## Conversar con la IA {#conversar}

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

### Que además quede bonita {#bonita}

No hace falta una IA especial ni saber diseño: sirve cualquier chatbot, como los del [paso 1](paso-1.html). Si no se le dice nada del aspecto, puede salir un diseño parecido a muchos otros. También esto se habla:

1. **Decir para quién es y qué ambiente se busca**: «Que sea visualmente atractiva, para alumnado de 8 años, como un cuento ilustrado».
2. **Pedir varios diseños antes de elegir**: «Enséñame tres estilos distintos de la primera pantalla».
3. **Enseñarle un ejemplo.** Se adjunta una captura de una página que guste y se le dice por qué: los colores, el tipo de letra o el orden. Se toma el estilo, sin copiar las imágenes ni los logotipos.
4. **Contar lo que se ve**, y pedir los cambios de uno en uno: «Todo parece igual de importante» o «Los botones se ven apagados».
5. **Mirarla en un móvil** y comprobar que el texto se lee bien sobre el fondo.

::: plegado Para saber más: señalar en la pantalla lo que se quiere cambiar {#senalar}
En Google AI Studio, la web del [paso 2](paso-2.html), hay un [modo de anotación](https://aistudio.google.com/docs/aistudio-build-mode) («Annotation mode»): se marca una parte de la aplicación y se escribe qué cambio se quiere.
:::

## Repetir hasta que quede bien {#repetir}

Casi ninguna aplicación queda bien a la primera. La primera versión sirve para ver la idea funcionando; las siguientes la convierten en algo que se puede llevar al aula. **La clave está en repetir con orden.**

{{ciclo}}

- **Probar como el alumnado.** Responder mal, dejar huecos, pulsar dos veces, llegar al final y abrirla en un móvil.
- **Hablar de un cambio cada vez.** Con cinco cambios juntos, es difícil saber cuál ha estropeado algo.
- **Decir qué se ve y qué se esperaba.** «No funciona» no ayuda; «al pulsar Siguiente en el último ejercicio no pasa nada, y debería salir el resumen», sí. También se puede pegar una captura de pantalla.
- **Guardar cada versión que funciona**, antes de pedir el cambio siguiente.
- **Parar a tiempo.** Está terminada cuando sirve para la clase, no cuando es perfecta.

### Un ejemplo real

{{ejemplo-iteracion}}

### De la idea al aula {#aula}

1. **Elegir una dificultad concreta**, como comparar fracciones. Se tiene que poder decir en una frase qué se va a aprender.
2. **Contársela a la IA**, hablar de cómo podría ser y crear la primera versión, como en el [paso 1](paso-1.html).
3. **Probar un acierto y un fallo.** En los dos casos tiene que quedar claro qué ha pasado.
4. **Hablar con la IA de un solo problema**, por ejemplo que da la solución al primer fallo, y decidir el cambio.
5. **Repetir las pruebas** y [revisar que el contenido es correcto](evaluar.html).
6. **[Conseguir el enlace](publicar.html#enlace)** y abrirlo desde fuera de la propia cuenta.
7. **Guardar una copia del archivo** para poder seguir otro día.

### Cuando la IA no acierta

Si después de dos o tres intentos el fallo sigue, insistir con lo mismo suele empeorarlo. Es mejor volver a la última versión que funcionaba y pedir otro enfoque, o empezar una conversación nueva con la aplicación y una descripción clara del problema.

{{prompt:atasco}}

## Antes de empezar

- **Pensar primero en la actividad**: qué tiene que aprender el alumnado, cuánto tiempo hay y qué verá al equivocarse.
- **Concretar en lugar de asignar un papel.** No hace falta empezar con «actúa como un experto»: mejora más el resultado explicar qué hará el alumnado y qué debe ocurrir cuando falle.
- **Empezar por poco.** Una actividad pequeña que funciona se amplía mejor que una grande a medias.
- **Buscar si ya existe.** En el [repositorio de recursos](https://vibe-coding-educativo.github.io/app_edu/) puede haber una que sirva o que se pueda adaptar.

## Mientras se crea

- **Revisar los contenidos en persona.** La IA escribe con la misma seguridad lo correcto y lo erróneo.
- **No escribir datos del alumnado**, ni en el prompt ni en los archivos.
- **Desconfiar de lo que no se ha pedido**: registros, contadores o conexiones con otros servicios.
- **Comprobar que se puede usar** con el teclado, con letra grande y sin depender solo del color.
- [**Instalar solo extensiones de confianza.**]{#skills} Las «skills» son instrucciones que se añaden a la IA, y las obedece sin más. Algunas son falsas: en diciembre de 2026, la empresa de seguridad JFrog [encontró unas 10.000](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/), hechas para robar contraseñas en Windows. Conviene instalarlas desde la web de su autor, sin fiarse del número de descargas, y descartar las que pidan ejecutar algo al instalarse.

{{prompt:revisar}}

## Evaluarla con la VCER {#vcer}

La VCER (vibe coding educativo responsable) es una evaluación que hace una IA para saber si una aplicación es adecuada para el aula. Revisa diez aspectos, entre ellos el contenido, los datos personales, el funcionamiento, la accesibilidad y la licencia, y termina con un resultado: recomendable, mejorable o no recomendable.

1. **Abrir una conversación nueva**, mejor en una IA distinta de la que creó la aplicación, para que no dé por bueno su propio trabajo.
2. **Adjuntar dos archivos**: el [archivo HTML](ayuda:html) de la aplicación y el [archivo de evaluación]({{vcer-md}}), que contiene las instrucciones para la IA.
3. **Enviar este prompt**:

{{prompt:evaluar}}

4. **Pedir las mejoras que propone el informe**, de una en una, y volver a evaluar.

La IA puede equivocarse, así que el contenido lo revisa siempre una persona que conozca la materia. En [Evaluar y declarar](evaluar.html#vcer) está el detalle, con un ejemplo real.

## Antes de llevarla al aula

- **Probarla en los aparatos del centro** y con su conexión, que puede bloquear algunas webs.
- **Pedir a otra persona que la use** sin explicarle nada: donde duda, falta algo.
- **Tener una alternativa** por si ese día no funciona.
- **Consultar las diez recomendaciones** de [Vibe coding responsable](https://vibe-coding-educativo.github.io/vibe-responsable/es/guia.html) antes de publicarla.
