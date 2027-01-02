paso: 0
titulo: Adaptar una aplicación
entrada: Muchas veces es más rápido partir de una aplicación hecha que empezar de cero.

## Pedir un cambio {#adaptar}

Sirven las de [Ideas para empezar](ideas.html) y cualquier otra cuya licencia lo permita. Se abre, se guarda con Ctrl + S (Cmd + S en Mac), se adjunta el archivo en el chatbot y se le cuenta, con palabras propias, **un solo cambio**. Estos prompts son ejemplos:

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

## La aplicación está en GitHub {#de-github}

Un [repositorio](ayuda:repositorio) es la carpeta de un proyecto: por eso se ven archivos. No hace falta abrirlos ni entenderlos. Si se parte de una aplicación con la dirección «nombre.github.io/aplicacion», su repositorio suele estar en «github.com/nombre/aplicacion».

### Saber primero qué es {#saber-que-es}

1. **Bajar por la página.** Debajo de la lista de archivos suele haber un texto de presentación, llamado «README», que cuenta qué es. Si trae un enlace para probar la aplicación, se prueba.
2. **Preguntar a la IA.** Se copia la dirección de la barra del navegador y se pega en un [chatbot](paso-1.html) que pueda abrir páginas web, con la búsqueda web activada si tiene ese botón. Por ejemplo: «Mira este repositorio: [la dirección copiada]. Explícame sin tecnicismos para qué sirve, si puedo usarlo sin instalar nada y qué permite su licencia. Si no puedes abrirlo, dímelo».
3. **Si no puede abrirlo**, se copia el texto de presentación y se pega en la conversación.
4. **Decidir.** Si sirve tal como está, se usa. Si hay que cambiar algo, se [descarga para cambiarla](#cambiarla). Antes de instalar algo que no se sabe qué hace, se le pregunta a la IA.

{{captura:github-presentacion.webp|Página de un repositorio de GitHub: arriba, la lista de archivos; debajo, el texto de presentación, con su título señalado|GitHub: el texto de presentación empieza debajo de la lista de archivos. Es un repositorio de ejemplo, en inglés.}}

### Cambiarla {#cambiarla}

Con Ctrl + S pueden quedarse fuera algunos archivos. Es mejor descargar el proyecto entero.

1. **Mirar la [licencia](ayuda:licencia)**, que GitHub suele mostrar en la parte de arriba de esa página. Dice qué se puede hacer y con qué condiciones, como citar a quien la creó. Si no aparece, puede estar indicada en la propia aplicación o en el texto de esa página. Si no la tiene, no se puede publicar una versión propia sin pedir permiso.
2. **Descargarla.** Se pulsa el botón verde «Code», encima de la lista de archivos (no la pestaña «Code» de arriba), y después «Download ZIP». Se descarga un archivo ZIP, que se descomprime en una carpeta nueva.
3. **Abrir esa carpeta** con un [programa del ordenador](paso-3.html) y contar el cambio. Por ejemplo: «Lee esta aplicación y dime qué permite su licencia. Después añade el gallego sin quitar los idiomas que tiene, también en los botones, los mensajes y los ejercicios. Pruébala y dime qué has cambiado». Si es un solo archivo HTML, también se puede adjuntar en un chatbot.
4. **[Publicar la versión propia](publicar.html)**, diciendo en ella de qué aplicación parte, quién la hizo y con qué licencia.

{{captura:github-zip.webp|Repositorio de GitHub con el menú del botón verde «Code» abierto; están señalados ese botón y «Download ZIP»|GitHub: primero se pulsa el botón verde «Code» y después «Download ZIP».}}

## Para practicar: un cambio, de principio a fin {#practicar}

Sirve para ensayar la conversación con una aplicación que ya funciona, sin tener antes una idea propia.

1. **Buscar qué se puede mejorar.** Se abre [«Ordenar inventos en el tiempo»](https://vibe-coding-educativo.github.io/vibe-en-marcha/aplicaciones/es/cronologia.html), se colocan las seis tarjetas, dos de ellas mal a propósito, y se pulsa «Comprobar». Enseguida salen el orden correcto y las fechas, sin otro intento para corregirlo.
2. **Contarlo y pedir opinión.** Se guarda la aplicación, se adjunta en un chatbot y se le dice con palabras corrientes. Por ejemplo: «Cuando fallan, ven la solución enseguida y no vuelven a pensar. ¿Qué harías tú? No cambies nada todavía».
3. **Decidir.** Se elige una de sus propuestas o se le lleva la contraria con un motivo, como «Si señalas las que están mal, no tienen que pensar cuáles son. Di solo cuántas hay». Después se pide solo ese cambio.
4. **Comprobar.** Se [descarga la versión nueva](paso-1.html#descarga), se abre y se prueban tres casos: todo bien a la primera, un fallo seguido de un acierto y dos fallos seguidos.

Al primer fallo se tiene que saber que algo está mal, pero sin ver el orden correcto, y tiene que haber otro intento. La explicación con las fechas llega al final. Si no sale así, se le dice a la IA qué se ha visto y qué se esperaba.

Con una aplicación propia se hace lo mismo.
