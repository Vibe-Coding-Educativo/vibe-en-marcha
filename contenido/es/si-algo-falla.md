paso: 0
titulo: Si algo falla
entrada: Los problemas más habituales, muchos de ellos consultados en el grupo de Vibe Coding Educativo, y qué decirle a la IA en cada caso.

## Contar bien el fallo

Casi todos los fallos se arreglan explicando a la IA qué se ha hecho, qué ha pasado y qué se esperaba. Una captura de pantalla ayuda mucho. Por ejemplo: «Al pulsar Siguiente en el último ejercicio no pasa nada, y debería salir el resumen. ¿A qué crees que se debe?».

Si la explicación no convence, se le dice. También se le puede pedir que compruebe que lo demás sigue funcionando.

::: plegado Encontrar el mensaje de error
En el ordenador, con la aplicación abierta, se pulsa la tecla F12 y se elige la pestaña «Consola». En algunos portátiles hay que pulsar también la tecla Fn. Los mensajes en rojo son los errores: se copian y se pegan en la conversación con la IA, aunque no se entiendan.

{{captura:error-consola.webp|Aplicación abierta en el navegador con la pestaña Consola al lado y un error en rojo|La consola de Chrome, con el error que aparece al pulsar un botón que no funciona.}}
:::

## Al abrir la aplicación

::: plegado La página sale en blanco {#blanco}
Suele ocurrir al descargar una aplicación que dependía del chatbot o de la web donde se creó. También ocurre al abrir directamente un proyecto que necesita prepararse antes, como los de Google AI Studio.

{{prompt:blanco}}
:::

::: plegado Se ve el código en lugar de la aplicación
El archivo se ha guardado como texto. Su nombre debe terminar en .html, y no en .txt ni en .html.txt. En algunas nubes las páginas web no se abren y hay que descargar el archivo; Google Drive sí las muestra en marcha desde diciembre de 2026. Para compartirlo, se puede elegir otro sitio en [Dónde publicar](publicar.html).
:::

::: plegado Funciona en un ordenador y en el centro no
La red del centro puede bloquear la web en la que está publicada o algo que la aplicación carga de otra web. Conviene probarla allí antes de la clase.

**Para saber qué pasa:**

1. Se abre en otro aparato del centro, conectado a la misma red. Un móvil con sus propios datos no sirve para esta prueba. Si allí funciona bien, el problema puede estar en el primer aparato: se prueba en él con otro navegador.
2. Si falla en los dos, se mira qué ocurre. Si la página no se abre, puede estar bloqueado el sitio donde está publicada. Si se abre descolocada o le faltan partes, puede estar bloqueado algo que carga de otra web.

**Si se abre descolocada o incompleta:**

1. En la conversación en la que se creó, se le dice a la IA: «En la red del centro esta aplicación se ve descolocada. Mira si carga algo de otras webs, como tipos de letra, estilos o programas, y mételo todo dentro del archivo HTML. Si algo necesita internet para funcionar, dímelo».
2. En casa, se descarga el [archivo HTML](ayuda:html) nuevo, se desconecta internet y se arrastra el archivo a una [ventana privada](publicar.html#probar-el-enlace-antes-de-darlo) recién abierta. Tiene que verse y funcionar igual, salvo lo que la IA haya dicho que necesita internet.
3. Se conecta internet, se [cambia la aplicación publicada](publicar.html#cambiar) por la nueva y se prueba en el centro.

**Si no se abre**, no hay que intentar saltarse el bloqueo. Hay dos salidas:

- **Subir el archivo al aula virtual del centro**, como se explica en [Dónde publicar](publicar.html#enlace). Tiene que llevarlo todo dentro: sirve el mismo mensaje a la IA.
- **Pedir a quien administra la red que autorice la web.** Se le da la dirección y se le explica para qué sirve.
:::

::: plegado Windows no deja abrir el programa en el centro {#windows-bloquea}
Windows, o quien administra los equipos, puede impedir que se abran programas desconocidos o sin autorizar, como uno recién creado con IA. En los ordenadores del centro no hay que intentar saltarse el bloqueo, ni con archivos .bat ni desactivando la protección.

**Lo más sencillo es no necesitar un programa.** Muchas actividades de aula pueden ser una página web en un solo [archivo HTML](ayuda:html), que se abre con el navegador sin instalar nada:

1. Se le cuenta a la IA que creó el programa. Por ejemplo: «En los ordenadores del centro, Windows no deja abrir este programa. Quiero lo mismo como página web en un solo archivo HTML, sin instalar nada. Antes de hacerlo, dime qué funciones se perderían».
2. Se prueba la página en un ordenador del centro.
3. Se hace llegar al alumnado como se explica en [Dónde publicar](publicar.html).

**Si tiene que ser un programa**, porque necesita hacer en el ordenador algo que una página no puede, se pide a quien administra los equipos que lo revise y lo autorice. Conviene explicarle para qué sirve y entregarle el código.
:::

::: plegado Funciona en unas pantallas digitales del aula y en otras no {#pantallas}
Cada pantalla puede llevar un navegador distinto, a veces más antiguo que el del ordenador, y además se maneja con el dedo.

**Para salir del paso**, se abre la aplicación en un ordenador conectado a la pantalla.

**Para arreglarlo:**

1. En la pantalla que falla se mira qué navegador es y su versión. En Chrome para Android: menú de los tres puntos > «Configuración» > «Información de Chrome».
2. Se actualiza, si se puede. Las versiones actuales de Chrome [necesitan Android 10 o posterior](https://support.google.com/chrome/answer/95346?hl=es&co=GENIE.Platform%3DAndroid).
3. Si sigue fallando, se le dice a la IA el modelo de la pantalla, el navegador, su versión y qué ocurre. Por ejemplo: «En la pantalla digital del aula no puedo arrastrar las piezas con el dedo, y en el ordenador sí. El navegador es antiguo y no se puede actualizar. Haz que funcione también ahí».
4. Se prueba en cada modelo de pantalla en el que se vaya a utilizar.
:::

## Al utilizarla

::: plegado La parte que utiliza IA ha dejado de funcionar {#sin-ia}
Una aplicación que pide preguntas o respuestas a una IA solo funciona dentro de la plataforma en la que se creó, o con una clave que no debe publicarse. Lo más sencillo es que lleve los contenidos incluidos.

{{prompt:sin-ia}}
:::

::: plegado El texto no se lee en modo oscuro
El fondo cambia con el tema del dispositivo y el texto no, o al revés. Se puede pedir así: «En modo oscuro hay texto que no se lee. Revisa todos los colores en los dos temas y corrige los que tengan poco contraste».
:::

::: plegado En el móvil no se ve bien
Se envía una captura del móvil y se dice qué queda cortado o demasiado pequeño. Conviene indicar el modelo del móvil o su tamaño de pantalla.
:::

::: plegado No recuerda el trabajo hecho
Muchas aplicaciones no guardan nada, y algunas webs, como Google Sites, pueden impedirlo. Para conservar el resultado sin recoger datos, se puede pedir un botón que lo descargue en un archivo y otro que lo recupere. Si es para que lo vea el docente, basta con [entregar un resumen](publicar.html#recoger).
:::

::: plegado La voz lee con otro acento o pronuncia mal {#voz}
Cada aparato y cada navegador tienen sus propias voces. Por eso una aplicación puede sonar bien en un ordenador y con otro acento en una tableta.

1. **Decir a la IA qué variante se quiere**, en la conversación en la que se creó la aplicación. Por ejemplo: «La voz lee con acento estadounidense y en clase practicamos el británico. Pide la voz en inglés británico (en-GB), deja elegir entre las que tenga el aparato y, si no hay ninguna, avisa en lugar de usar otra».
2. **Probar la versión nueva en los aparatos del aula**: pulsar los botones de escuchar y oír todas las frases enteras. Tienen que sonar con la variante pedida o, si el aparato no la tiene, salir el aviso.
3. **Si falla una palabra**, pedir que cambie solo lo que lee la voz. Por ejemplo: «La voz pronuncia mal este nombre. Escríbelo de otra forma solo para la voz, sin cambiar lo que se ve en pantalla».
4. **Si sigue sin sonar bien, usar audios grabados**, que suenan igual en todos los aparatos, como se explica debajo.

**Grabar los audios.** La voz identifica a quien habla: conviene que grabe una persona adulta que hable esa variante y sepa dónde se va a oír, no el alumnado.

1. Con la grabadora del móvil, se graba un audio por frase.
2. Se pasan al ordenador, a la carpeta de la aplicación, con el número de cada frase como nombre: 1, 2, 3…
3. Con un programa que trabaje en esa carpeta, como los que se instalan [en el ordenador](paso-3.html), se le dice: «Usa estas grabaciones en lugar de la voz del navegador. El número de cada archivo es el de su frase».
4. Se prueba: al pulsar para escuchar, tiene que sonar la voz grabada. Si después falla una frase, basta con repetir ese audio con el mismo nombre.

**Al publicarla**, tienen que ir también los audios: se sube la carpeta entera o, si tiene que ser un solo archivo, se le pide a la IA que los meta dentro del HTML.

**Para el catalán**, los audios se pueden crear sin grabar nada con la [demostración de Matxa](https://huggingface.co/spaces/projecte-aina/matxa-alvocat-tts-ca), del Projecte Aina. Es gratuita, solo para usos no comerciales, y tiene voces central, valenciana, balear y noroccidental. El texto se envía a esa web: no debe llevar datos del alumnado. La página está en inglés: se elige la variante en «Accent», se escribe el texto (hasta 500 caracteres) en «Input text» y se pulsa «Submit», el botón de enviar. Se escucha el audio y, si el reproductor permite descargarlo, sirve como las grabaciones.
:::

## Al publicarla

::: plegado Funcionaba en Google AI Studio y en GitHub no {#estatica}
Algunas aplicaciones hay que prepararlas antes de publicarlas, y otras necesitan un servidor. GitHub Pages solo admite páginas ya preparadas. Se puede pedir a una IA que trabaje con los archivos, como [en el ordenador](paso-3.html) o [en la terminal](paso-4.html):

{{prompt:estatica}}

Si basta con un enlace y se utiliza una cuenta personal de Google, también se puede probar a [publicarla desde Google AI Studio](publicar.html#ai-studio), sin preparar nada.
:::

::: plegado Los cambios no aparecen en la web
La publicación puede tardar unos minutos, y el navegador puede mostrar la versión anterior. Se prueba en una [ventana privada](publicar.html#probar-el-enlace-antes-de-darlo). Si allí tampoco aparecen, se le pide a la IA que compruebe si la última versión está publicada.
:::

## Al trabajar con la IA

::: plegado Arregla una cosa y estropea otra {#atasco}
Es la señal de que conviene volver a la última versión que funcionaba y pedir los cambios de uno en uno, como se explica en [Conversar con la IA](conversar.html#repetir). Para descubrirlo a tiempo, conviene [repetir las mismas pruebas después de cada cambio](conversar.html#comprobar-cambios).

{{prompt:atasco}}
:::

::: plegado Olvida lo que se le había pedido {#olvida}
En una conversación muy larga, la IA puede resumir lo anterior y perder alguna condición del principio.

**En un chat:**

1. Se le pide: «Haz una lista de lo que hemos decidido y de las condiciones que te he puesto». Se revisa y se añade lo que falte.
2. Se descarga la última versión de la aplicación que funciona.
3. Se abre una conversación nueva, se adjunta ese archivo y se pega la lista.

**Con un programa que trabaja en una carpeta** ([en el ordenador](paso-3.html) o [en la terminal](paso-4.html)), las condiciones se dejan escritas en un archivo que la IA lee al empezar. Basta con decirle: «Apunta estas condiciones en las instrucciones del proyecto, para tenerlas siempre en cuenta». Conviene comprobar que están todas.
:::

::: plegado Se niega a hacer una parte por seguridad {#se-niega}
Los controles de seguridad de la IA también se equivocan y pueden frenar algo inofensivo. No hay que inventar excusas ni disfrazar la petición, sino explicarla bien. Si la pega es que se recogen [datos del alumnado](publicar.html#datos), es mejor cambiar lo que se pide.

1. **Preguntar qué pasa**, en la misma conversación: «¿Qué parte no puedes hacer y por qué? ¿Qué sí puedes hacer para conseguir lo mismo?».
2. **Contar para qué es**: la materia, la edad del alumnado y lo que se va a aprender. Por ejemplo: «Es para que alumnado de 15 años reconozca los peligros del laboratorio y sepa evitarlos. No necesito saber cómo se prepara ninguna sustancia».
3. **Quitar lo que no haga falta** y volver a pedirlo. Si se sigue negando, abrir una conversación nueva, adjuntar el archivo de la aplicación, si ya lo hay, y explicar lo que falta.
4. **Probar con otra IA**, de la misma manera. Lo que una no hace, otra puede hacerlo.

Cuando la parte esté hecha, se prueba la aplicación entera. Si varias se niegan, conviene cambiar lo que se pide.
:::

::: plegado Se ha agotado el límite de uso
Los planes gratuitos, y también los de pago, tienen un límite que se renueva solo, pasadas unas horas o unos días. Se puede esperar o continuar con otra IA: basta con darle los archivos de la aplicación y contarle qué falta. Por eso conviene [guardar cada versión](conversar.html#repetir).

En los planes de pago de Claude, el apartado [«Settings > Usage»](https://support.claude.com/en/articles/9797557-usage-limit-best-practices) indica cuándo se renueva. A veces, [Claude](https://support.claude.com/en/articles/17007452-what-is-a-limit-reset) y [Codex](https://help.openai.com/en/articles/20001498-how-resets-work-in-codex) ofrecen en algunos planes un reinicio gratuito. Conviene mirar si hay uno en el apartado de uso: hay que activarlo a mano y caduca.

Cambiar de programa con la misma cuenta no siempre sirve: [Claude y Claude Code](https://support.claude.com/en/articles/11145838) gastan del mismo límite y, en algunos planes, también [ChatGPT y Codex](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan).

**Para que dure más:**

- **Una conversación para cada aplicación.** Cuanto más larga es, más gasta. Si se alarga mucho y se quiere seguir con la misma aplicación, se abre otra conversación con la última versión del archivo y [una lista de lo decidido](#olvida).
- **Primero hablar de la idea** y pedir la aplicación cuando ya esté decidida.
- **Contar cada cambio completo en un solo mensaje**: qué se ve y qué se esperaba. Así no hacen falta más mensajes para aclararlo.
- **Elegir el modelo, si se puede**, porque también influye en el gasto. El más capaz, para crear la aplicación o resolver un fallo difícil; uno más ligero, para textos, colores y retoques.
- **Antes de pagar un plan mayor**, apuntar durante un par de semanas cuántas veces se agota el límite.

Si hay agentes trabajando, también gastan: se explica en [Controlar el crédito disponible](agentes-cuidados.html#credito).
:::

::: plegado La respuesta se corta a la mitad
Se escribe «continúa». Si el archivo queda incompleto, se le pide que lo entregue entero. Cuando ocurre a menudo, la aplicación es demasiado larga para el chat y conviene pasar a [un programa en el ordenador](paso-3.html).
:::

## Si no se resuelve

En el [grupo de Telegram de Vibe Coding Educativo](https://t.me/vceduca) se puede preguntar. Ayuda decir con qué IA se ha creado la aplicación, qué ocurre y dónde se puede ver.
