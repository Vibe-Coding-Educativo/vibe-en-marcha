paso: 0
titulo: Dónde publicar
entrada: Para compartir una aplicación ya probada. El sitio depende de quién tiene que verla y de cuánto tiempo debe durar.

## Conseguir un enlace para el alumnado {#enlace}

::: paso
### Subir la aplicación

**Antes de subirla**, en la conversación donde se creó, se le pide a la IA que revise qué datos pide la aplicación y adónde los envía. Se puede copiar [este prompt de ejemplo](#privacidad), que pide una lista sin cambiar nada. Si hay algo que corregir, se le pide allí mismo y se sube la versión corregida.

- **Si el centro tiene aula virtual**, lo más sencillo es subir allí el archivo, en [Moodle](#moodle) o en [Classroom](#classroom). No hace falta otra cuenta y solo entran las personas autorizadas.
- **Si no la tiene**, [Netlify Drop](#netlify) da un enlace al arrastrar la carpeta. Cualquiera que lo tenga puede abrirla.
- **Si se ha creado en Google AI Studio** con una cuenta personal, [se puede publicar desde allí](#ai-studio), sin descargarla.
- **Para una prueba rápida**, sirve [el enlace del chatbot](paso-1.html#compartir), si lo ofrece. Puede pedir una cuenta.
:::

::: paso
### Probar el enlace antes de darlo

Se prueba en una **ventana privada**, que es una ventana del navegador sin las cuentas abiertas: así se ve lo mismo que verá otra persona. En Chrome, en el ordenador, se abre con Ctrl + Mayúsculas + N (Comando + Mayúsculas + N en Mac) y se llama «ventana de Incógnito». En otros navegadores, se busca en el menú.

Se pega allí el enlace y se pulsa Intro. Después se abre también en un móvil. Tiene que aparecer la actividad y funcionar, sin mostrar la conversación con la IA ni datos personales. Si pide iniciar sesión, el alumnado también tendrá que hacerlo.
:::

## Elegir otro sitio

| Qué se necesita | Dónde | Ventaja | Límite |
|---|---|---|---|
| **Probarla hoy con un grupo** | El enlace para compartir del chatbot o de la web donde se ha creado | Es inmediato | Depende de esa plataforma: puede no ofrecerlo o pedir una cuenta para abrirla |
| **Que la use el alumnado del centro** | El aula virtual, como Moodle o Classroom | Queda junto al resto de la asignatura | Solo la ven las personas con acceso al aula |
| **Una web pública y duradera** | [GitHub Pages](github.html) | Es gratis, y guarda las versiones anteriores, por si hay que volver a una | Con la cuenta gratuita, los archivos son públicos |
| **Una web pública sin utilizar GitHub** | [Netlify Drop](https://app.netlify.com/drop) | Se arrastra la carpeta y se obtiene un enlace | Hay que entrar con una cuenta: sin ella, la página pide una contraseña y dura una hora |
| **Compartir un archivo ZIP (varios archivos reunidos en uno) o de eXeLearning que ya se tiene** | [Visor Web-ZIP](https://visor-webzip.github.io/) | Muestra lo que hay dentro con un enlace, sin tener una web | El archivo debe estar en un sitio público, como una nube |

Hay muchos más, como [Codeberg Pages](https://codeberg.page), de una asociación sin ánimo de lucro, o [Cloudflare Pages](https://pages.cloudflare.com). Ante la duda, **para algo que se va a utilizar durante años conviene GitHub Pages**: es donde están publicadas más de la mitad de las aplicaciones del [repositorio de recursos de Vibe Coding Educativo](https://vibe-coding-educativo.github.io/app_edu/).

{{boton:Publicar con GitHub, con ayuda de la IA|github.html}}

## Cómo se hace

::: plegado Subirla a un aula virtual con Moodle {#moodle}
1. En la asignatura, se activa el modo de edición.
2. En el tema elegido, se añade un recurso de tipo «Archivo».
3. Se escribe el nombre y se arrastra el [archivo HTML](ayuda:html) al recuadro de los archivos.
4. En las opciones de apariencia, se elige «Abrir» para que ocupe toda la ventana.
5. Se guarda y se prueba con el rol de estudiante.

{{captura:moodle-recurso.webp|Ventana de Moodle para añadir una actividad o un recurso, con «Archivo» señalado|Moodle: con el modo de edición activado, el botón «+» del tema abre esta ventana. Se elige «Archivo».}}

{{captura:moodle-apariencia.webp|Ajustes del recurso en Moodle: el archivo ya subido y, en Apariencia, la opción «Abrir» señalada|Moodle: el archivo ya está en el recuadro y, en «Apariencia», se ha elegido «Abrir».}}

Si la aplicación tiene varios archivos, se sube el ZIP, se descomprime allí mismo y se marca «index.html» como archivo principal.
:::

::: plegado Ponerla en Google Classroom {#classroom}
1. Se crea una tarea o un material y, en «Adjuntar», se elige «Subir».
2. Se añade el [archivo HTML](ayuda:html) y se deja en «Los alumnos pueden ver el archivo».
3. Se publica, se abre y se comprueba que aparece la actividad.

{{captura:classroom-adjuntar.webp|Un material de Classroom con el archivo HTML adjunto y los botones «Subir» y «Publicar» señalados|Classroom: con «Subir» se adjunta el archivo, que queda debajo de la descripción. Después se pulsa «Publicar».}}

Desde diciembre de 2026, [Drive muestra la aplicación en marcha](https://workspaceupdates.googleblog.com/2026/12/preview-html-files-natively-in-google-drive.html), en vez de su código. Todo tiene que estar [en un solo archivo](imagenes.html#comprobar), que se le puede pedir a la IA. Google lo anuncia para el navegador, así que en el móvil hay que probarlo antes. Si no se ve bien, se adjunta un enlace, por ejemplo el de [Google Sites](#sites).
:::

::: plegado Ponerla en Google Sites {#sites}
1. Se sube el archivo HTML a Google Drive y se abre.
2. En «Abrir con», se elige «Google Sites». Se crea un sitio con la aplicación dentro.
3. Se pulsa «Publicar» y se decide si puede verlo cualquiera o solo algunas personas.
4. Se copia el enlace, que también sirve para Classroom.

{{captura:drive-sites.webp|Una aplicación abierta en Google Drive, con el menú «Abrir con» desplegado y «Google Sites» señalado|Google Drive: la aplicación ya funciona al abrir el archivo, y desde «Abrir con» pasa a Google Sites.}}

{{captura:sites-publicar.webp|Ventana «Publicar en la Web» de Google Sites, con «Quién puede ver mi sitio web» y «Publicar» señalados|Google Sites: arriba se escribe el final de la dirección. En «Gestionar» se decide quién puede ver el sitio.}}

Si el sitio ya existe, [se inserta en una de sus páginas](https://support.google.com/sites/answer/90569?hl=es): «Insertar», otra vez «Insertar», «Insertar código», y se pega el código completo.

Al volver a entrar, la aplicación puede haber olvidado lo que guardó. Si hace falta conservarlo, se pide a la IA un botón para descargarlo.
:::

::: plegado Publicarla con Netlify Drop {#netlify}
1. Se entra en [Netlify Drop](https://app.netlify.com/drop) con una cuenta. Sin ella, la página pide una contraseña y se borra al cabo de una hora.
2. Se arrastra la carpeta de la aplicación. El archivo principal debe llamarse «index.html».
3. Se copia el enlace y se abre en una [ventana privada](#probar-el-enlace-antes-de-darlo). Si no se ve, el proyecto está como privado y hay que hacerlo público en Netlify.

{{captura:netlify-drop.webp|Página de Netlify Drop con un recuadro para arrastrar el proyecto|Netlify Drop: la carpeta, el ZIP o el archivo HTML se arrastra al recuadro.}}

{{captura:netlify-enlace.webp|Netlify muestra la dirección de la página publicada, con los botones para copiarla y abrirla|Netlify, sin cuenta: a la derecha está el enlace, y a la izquierda, la contraseña y el tiempo que queda. Con «Claim this site» se guarda en una cuenta.}}
:::

::: plegado Publicarla desde Google AI Studio {#ai-studio}
Es gratis y no pide tarjeta, con un máximo de 10 aplicaciones publicadas. Hace falta una cuenta personal de Google: con las de centro o de trabajo (Google Workspace) no se puede publicar gratis, y [tampoco con todas las personales](https://aistudio.google.com/docs/aistudio-deploying).

1. Con la aplicación abierta, se pulsa «Publish» o «Publicar», arriba a la derecha.
2. Si aparece «Get started», se pulsa y se confirma con «Continue». Si aparece «Continue with free URL», se elige.
3. Se pulsa «Publish your app» y se espera a que salga el enlace. Cualquiera que lo tenga puede abrir la aplicación.

{{captura:web-publicar.webp|Barra superior de Google AI Studio con el botón «Publicar» señalado|Google AI Studio: el botón está arriba a la derecha.}}

{{captura:web-publicar-empezar.webp|Panel de Google AI Studio con el botón «Get started» señalado|El primer paso para publicar. La conversación y el código siguen siendo privados.}}

{{captura:web-publicar-sin-plan.webp|Aviso «You are not eligible for the Starter Tier» y un menú para elegir un proyecto de Google Cloud|Si aparece «You are not eligible for the Starter Tier», esa cuenta no puede publicar gratis: para seguir, Google pide un proyecto de pago.}}

Si la cuenta no lo permite, se puede [preparar la aplicación para otro sitio](si-algo-falla.html#estatica).

**Si la aplicación lleva IA dentro**, por ejemplo para inventar preguntas, no conviene publicarla así. [Las condiciones de Google](https://aistudio.google.com/docs/terms) no lo permiten si es probable que la usen menores de 18 años. Además, en el Espacio Económico Europeo, Suiza y el Reino Unido exigen el servicio de pago para ofrecerla a otras personas, también adultas. Lo más sencillo es [que lleve los contenidos incluidos](si-algo-falla.html#sin-ia).
:::

::: plegado Cambiarla después sin dar otro enlace {#cambiar}
Se cambia la aplicación dentro del sitio donde ya está. Si se publica otra vez desde el principio, sale otro enlace y quedan dos versiones.

- **Moodle.** Se edita el mismo recurso: se borra el archivo antiguo, se arrastra el nuevo y se guarda. Si son varios archivos, se vuelve a marcar «index.html» como principal.
- **Classroom.** Se edita la tarea o el material, se quita el archivo antiguo, se añade el nuevo y se guarda. Si se publicó en varias clases, se repite en cada una.
- **Google Sites.** Se abre el sitio ya creado, sin pasar por «Abrir con», que crea otro. Se quita la aplicación antigua, [se inserta el código nuevo](#sites) y se pulsa «Publicar». Si aparecen las dos versiones para compararlas, se pulsa «Publicar» otra vez.
- **Netlify.** Se entra en el proyecto que ya existe y se arrastra la carpeta nueva al recuadro de «Production deploys».
- **GitHub.** Se le pide a la IA, con el prompt de [Actualizar la página](github.html#actualizar-la-pagina).

Después se abre el enlace de siempre en una [ventana privada](#probar-el-enlace-antes-de-darlo) y se comprueba que aparece el cambio. En un aula virtual habrá que iniciar sesión. Si sale la versión anterior, [puede tardar unos minutos](si-algo-falla.html#los-cambios-no-aparecen-en-la-web).
:::

## Trabajar con datos del alumnado {#datos}

Lo más seguro es que la aplicación no los pida. Si hacen falta, se elige la primera opción que sirva:

1. **Sin datos.** La aplicación muestra un resumen y cada persona [lo entrega en el aula virtual](#recoger), donde ya se sabe quién es.
2. **Solo en el dispositivo.** Sirve para un cuaderno o una agenda del docente. Se usa un equipo autorizado por el centro y se le piden a la IA dos botones: uno para guardar una copia cifrada, que solo se abre con una contraseña, y otro para recuperarla. Si se borran los datos del navegador, sin esa copia se puede perder todo. Antes de usar la aplicación de verdad, se prueba a recuperar una copia con datos inventados.
3. **Entregas cifradas.** Con un programa como [OpenWorksheets](https://openworksheets.github.io/), las respuestas de una ficha llegan en un archivo o un enlace que solo se abre [con la contraseña del profesorado](#entregas-cifradas).
4. **Una base de datos o una hoja de cálculo en internet.** Solo con autorización del centro. La hoja [no se publica nunca en la Web](#hoja-datos).

**Elegir una aplicación que use datos del alumnado no le corresponde al docente en solitario**: puede [proponerla al centro](#proteccion-datos). Un código o un número de lista tampoco hace anónimos los datos, si se puede saber de quién son.

Para crear y probar la aplicación se usan siempre [datos inventados](material.html#hoja). Antes de utilizarla, se le pide a la IA [que revise qué datos pide y adónde van](#privacidad).

::: plegado Recoger el trabajo del alumnado {#recoger}
No hace falta una base de datos. Al terminar, la aplicación muestra un resumen, y cada persona lo entrega en el aula virtual, donde ya se sabe quién es.

1. Se le pide a la IA, por ejemplo: «Al terminar, muestra un resumen con las respuestas y los intentos, y un botón para guardarlo en PDF o imprimirlo. No pidas el nombre ni envíes nada a internet».
2. Se prueba en los dispositivos que se van a utilizar. Si el botón no funciona en alguno, sirve una captura de pantalla del resumen.
3. En Moodle o en Classroom se crea una tarea que permita entregar archivos, y cada persona adjunta allí el suyo.

En una práctica de fracciones, por ejemplo, el resumen puede enseñar qué ejercicios han necesitado una segunda oportunidad, y con eso se decide qué repasar. Es información para el docente, no una nota puesta por la aplicación.
:::

::: plegado Recibir entregas cifradas con OpenWorksheets {#entregas-cifradas}
OpenWorksheets es un programa libre, del mismo autor que esta guía, que convierte un PDF o una imagen en una ficha interactiva. No recibe las respuestas: cada persona envía las suyas al docente, mejor por el aula virtual.

1. Con la ficha abierta en [el editor](https://openworksheets.github.io/editor.html), se entra en «Archivo», «Ajustes de la ficha» y «Privacidad y seguridad».
2. Se marca «Cifrar el archivo de entrega con los resultados del alumnado», se escribe una contraseña larga en «Contraseña de cifrado» y se pulsa «Guardar». Sin este paso, las entregas no van cifradas.
3. La contraseña se apunta en un lugar seguro. Si se pierde, las entregas no se pueden recuperar.
4. Después se guarda la ficha, desde «Archivo», y el archivo se sube a Google Drive. Como allí podrá abrirla cualquiera, no debe llevar nombres ni otros datos del alumnado. En Drive se comparte con «Cualquier persona con el enlace» y se copia ese enlace. En el editor se pulsa «Compartir», un icono de arriba a la derecha, se pega el enlace y se pulsa «Generar enlace». El que sale es el que se da al alumnado.
5. Las entregas recibidas se abren en [la página de entregas](https://openworksheets.github.io/entregas.html), con «Abrir archivos de entrega» y la contraseña. Aparecen la puntuación y las respuestas.

{{captura:openworksheets-menu.webp|Editor de OpenWorksheets con el menú «Archivo» abierto y «Ajustes de la ficha» señalado|OpenWorksheets: los ajustes están en el menú «Archivo».}}

{{captura:openworksheets-cifrar.webp|Ajustes de la ficha en OpenWorksheets, en «Privacidad y seguridad», con la casilla para cifrar las entregas y la contraseña señaladas|OpenWorksheets: al marcar la casilla aparece el sitio para escribir la contraseña.}}

{{captura:openworksheets-compartir.webp|Panel «Compartir con el alumnado» de OpenWorksheets, con la casilla «URL pública de la ficha» y el botón «Generar enlace» señalados|OpenWorksheets: el icono «Compartir» abre este panel. Se pega el enlace de Google Drive y se genera el del alumnado.}}

{{captura:openworksheets-entregas.webp|Página de entregas de OpenWorksheets con el botón «Abrir archivos de entrega (.owsub)» señalado|OpenWorksheets: con este botón se abren los archivos que envía el alumnado.}}

El cifrado impide que otros lean las respuestas, pero no demuestra quién las ha escrito: una persona con conocimientos técnicos podría preparar una entrega falsa.
:::

::: plegado Si se usa una hoja de cálculo {#hoja-datos}
En las hojas de Google, [«Publicar en la Web»](https://support.google.com/docs/answer/183965?hl=es) puede dejar la hoja a la vista de cualquiera. No se usa con datos del alumnado en ningún formato, tampoco en CSV, que es un archivo con todos los datos de la tabla.

Con [Apps Script](https://developers.google.com/apps-script/guides/web?hl=es), el sistema de Google para programar sus documentos, la hoja puede seguir siendo privada: el programa la abre con el permiso de su dueño. Por eso se le pregunta a la IA quién puede leer los datos a través de la aplicación, quién puede escribir y si alguien podría enviar datos falsos. Se prueba con datos inventados.
:::

::: plegado Para saber más: qué dice la protección de datos {#proteccion-datos}
En España, la [guía para el ámbito educativo](https://www.aepd.es/guias/guia-proteccion-datos-ambito-educativo.pdf) de la Agencia Española de Protección de Datos (AEPD), de noviembre de 2026, dice que un docente excede sus competencias si decide por su cuenta usar plataformas digitales en el aula sin cumplir los requisitos legales. Esos requisitos los fija el responsable del tratamiento, es decir, quien responde ante la ley del uso de los datos.

La AEPD también explica que los datos en los que el nombre se ha cambiado por un código [siguen protegidos por la ley](https://www.aepd.es/prensa-y-comunicacion/blog/anonimizacion-y-seudonimizacion). En otros países hay que consultar las normas propias.
:::

## Privacidad y control {#privacidad}

Una aplicación publicada queda en manos de la empresa o la institución que gestiona el sitio. **Si no envía datos personales, el riesgo es pequeño. Si envía nombres, respuestas o notas a un servidor, un ordenador conectado a internet que los recibe, tiene que ser uno autorizado por el centro**, nunca una web cualquiera. Si hacen falta datos del alumnado, conviene ver antes [qué opciones hay](#datos).

**Para no depender de ningún sitio, conviene guardar siempre una copia de los archivos en el ordenador.** Si la empresa cambia las condiciones o cierra, la aplicación se puede llevar a otro lugar.

La propia aplicación también puede enviar datos sin que se note, por ejemplo al cargar tipos de letra, vídeos o contadores de otras webs. Antes de publicarla, se le pide a la IA que lo revise. También busca claves, que son como contraseñas para usar un servicio y no deben publicarse:

{{prompt:revisar-privacidad}}

::: plegado Para saber más: qué sabe cada sitio de quien entra {#que-sabe}
- **Enlace del chatbot o de la web donde se ha creado.** Es donde menos control se tiene: la empresa decide cuánto tiempo funciona y qué personas pueden abrirlo. Si pide una cuenta, sabe además quién entra. Si la aplicación utiliza IA, también recibe lo que se escribe en ella.
- **Aula virtual.** Es donde más control hay, siempre que la gestione el centro o la administración educativa: los datos se quedan allí y solo entran las personas autorizadas.
- **Classroom y Google Sites.** Los archivos quedan en Google. Conviene usar la cuenta del centro y no pedir datos del alumnado.
- **GitHub Pages, Netlify y Cloudflare Pages.** Son de empresas estadounidenses; GitHub pertenece a Microsoft. El alumnado no tiene que registrarse, pero la empresa recibe la dirección IP de cada visita, y [GitHub la guarda por seguridad](https://docs.github.com/es/pages/getting-started-with-github-pages/what-is-github-pages). Cualquiera puede copiar lo que se publica, y al borrarlo no desaparecen esas copias.
- **Codeberg Pages.** Es de una asociación alemana, que [recorta la dirección IP](https://codeberg.org/codeberg/org/src/branch/main/PrivacyPolicy.md) en sus registros. También es público.
- **Visor Web-ZIP.** El archivo sigue en la nube donde se ha subido, que recibe cada visita. Su dirección puede pasar además por servicios intermedios, así que no debe contener datos personales.
:::

## Antes de dar el enlace

::: plegado Añadir la licencia y el uso de IA
El pie de la aplicación debe decir quién la ha hecho, con qué [licencia](ayuda:licencia) se puede reutilizar y que se ha creado con IA.

{{prompt:licencia}}
:::

::: plegado Darla a conocer a otros docentes {#darla-a-conocer-a-otros-docentes}
La comunidad [Vibe Coding Educativo](https://vibe-coding-educativo.github.io/) reúne aplicaciones de sus miembros en su [repositorio de recursos](https://vibe-coding-educativo.github.io/app_edu/). Hay [dos condiciones](https://vibe-coding-educativo.github.io/app_edu/ayuda.html): que la aplicación sea gratuita, sin versiones de pago, y que su código tenga una [licencia abierta](ayuda:licencia). Por eso, antes de enviarla se [añaden la licencia y el uso de IA](#anadir-la-licencia-y-el-uso-de-ia).

1. Se publica la aplicación y se comprueba que el enlace se abre en una [ventana privada](#probar-el-enlace-antes-de-darlo), sin pedir una cuenta.
2. Se entra en el [grupo de Telegram](https://t.me/vceduca) de la comunidad.
3. Se envía el enlace al [Bot de IA Educativa](https://t.me/IAEducativa_bot), también en Telegram. El bot lee la aplicación y prepara su ficha.
4. Se revisa la ficha y se da el visto bueno. Entonces se publica en el repositorio.

Para cambiarla o quitarla más adelante, se le escribe al bot «/misrecursos».
:::
