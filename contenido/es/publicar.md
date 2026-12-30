paso: 0
titulo: Dónde publicar
entrada: Para compartir una aplicación ya probada. El sitio depende de quién tiene que verla y de cuánto tiempo debe durar.

## Conseguir un enlace para el alumnado {#enlace}

::: paso
### Subir la aplicación

- **Si el centro tiene aula virtual**, lo más sencillo es subir allí el archivo, en [Moodle](#moodle) o en [Classroom](#classroom). No hace falta otra cuenta y solo entran las personas autorizadas.
- **Si no la tiene**, [Netlify Drop](#netlify) da un enlace al arrastrar la carpeta. Cualquiera que lo tenga puede abrirla.
- **Si se ha creado en Google AI Studio** con una cuenta personal, [se puede publicar desde allí](#ai-studio), sin descargarla.
- **Para una prueba rápida**, sirve [el enlace del chatbot](paso-1.html#compartir), si lo ofrece. Puede pedir una cuenta.
:::

::: paso
### Probar el enlace antes de darlo

Se abre en una ventana privada del navegador y en un móvil. Tiene que aparecer la actividad y funcionar, sin mostrar la conversación con la IA ni datos personales. Si pide iniciar sesión, el alumnado también tendrá que hacerlo.
:::

## Elegir otro sitio

| Qué se necesita | Dónde | Ventaja | Límite |
|---|---|---|---|
| **Probarla hoy con un grupo** | El enlace para compartir del chatbot o de la web donde se ha creado | Es inmediato | Depende de esa plataforma: puede no ofrecerlo o pedir una cuenta para abrirla |
| **Que la use el alumnado del centro** | El aula virtual, como Moodle o Classroom | Queda junto al resto de la asignatura | Solo la ven las personas con acceso al aula |
| **Una web pública y duradera** | [GitHub Pages](github.html) | Es gratis, y guarda todas las versiones | Con la cuenta gratuita, los archivos son públicos |
| **Una web pública sin utilizar GitHub** | [Netlify Drop](https://app.netlify.com/drop) | Se arrastra la carpeta y se obtiene un enlace | Hay que entrar con una cuenta: sin ella, la página pide una contraseña y dura una hora |
| **Compartir un archivo ZIP o de eXeLearning** | [Visor Web-ZIP](https://visor-webzip.github.io/) | Se abre con un enlace, sin tener una web | El archivo debe estar en un sitio público, como una nube |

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
3. Se copia el enlace y se abre en una ventana privada. Si no se ve, el proyecto está como privado y hay que hacerlo público en Netlify.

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

Después se abre el enlace de siempre en una ventana privada y se comprueba que aparece el cambio. En un aula virtual habrá que iniciar sesión. Si sale la versión anterior, [puede tardar unos minutos](si-algo-falla.html#los-cambios-no-aparecen-en-la-web).
:::

## Privacidad y control {#privacidad}

Una aplicación publicada queda en manos de la empresa o la institución que gestiona el sitio. **Si no envía datos personales, el riesgo es pequeño. Si envía nombres, respuestas o notas a un servidor, tiene que ser uno autorizado por el centro**, nunca una web cualquiera. Para ver el trabajo de la clase, [hay una forma más sencilla](#recoger).

**Para no depender de ningún sitio, conviene guardar siempre una copia de los archivos en el ordenador.** Si la empresa cambia las condiciones o cierra, la aplicación se puede llevar a otro lugar.

La propia aplicación también puede enviar datos sin que se note, por ejemplo al cargar tipos de letra, vídeos o contadores de otras webs. Antes de publicarla, se le pide a la IA que lo revise:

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

::: plegado Recoger el trabajo del alumnado {#recoger}
No hace falta una base de datos. Al terminar, la aplicación muestra un resumen, y cada persona lo entrega en el aula virtual, donde ya se sabe quién es.

1. Se le pide a la IA, por ejemplo: «Al terminar, muestra un resumen con las respuestas y los intentos, y un botón para guardarlo en PDF o imprimirlo. No pidas el nombre ni envíes nada a internet».
2. Se prueba en los dispositivos que se van a utilizar. Si el botón no funciona en alguno, sirve una captura de pantalla del resumen.
3. En Moodle o en Classroom se crea una tarea que permita entregar archivos, y cada persona adjunta allí el suyo.

En una práctica de fracciones, por ejemplo, el resumen puede enseñar qué ejercicios han necesitado una segunda oportunidad, y con eso se decide qué repasar. Es información para el docente, no una nota puesta por la aplicación.

**Si de verdad hace falta reunir las respuestas en una base de datos**, tiene que estar en un servicio autorizado por el centro, y se consulta antes de crearla.
:::

::: plegado Añadir la licencia y el uso de IA
El pie de la aplicación debe decir quién la ha hecho, con qué [licencia](ayuda:licencia) se puede reutilizar y que se ha creado con IA.

{{prompt:licencia}}
:::

::: plegado Darla a conocer a otros docentes {#darla-a-conocer-a-otros-docentes}
La comunidad [Vibe Coding Educativo](https://vibe-coding-educativo.github.io/) reúne aplicaciones de sus miembros en su [repositorio de recursos](https://vibe-coding-educativo.github.io/app_edu/). Hay [dos condiciones](https://vibe-coding-educativo.github.io/app_edu/ayuda.html): que la aplicación sea gratuita, sin versiones de pago, y que su código tenga una [licencia abierta](ayuda:licencia). Por eso, antes de enviarla se [añaden la licencia y el uso de IA](#anadir-la-licencia-y-el-uso-de-ia).

1. Se publica la aplicación y se comprueba que el enlace se abre en una ventana privada, sin pedir una cuenta.
2. Se entra en el [grupo de Telegram](https://t.me/vceduca) de la comunidad.
3. Se envía el enlace al [Bot de IA Educativa](https://t.me/IAEducativa_bot), también en Telegram. El bot lee la aplicación y prepara su ficha.
4. Se revisa la ficha y se da el visto bueno. Entonces se publica en el repositorio.

Para cambiarla o quitarla más adelante, se le escribe al bot «/misrecursos».
:::
