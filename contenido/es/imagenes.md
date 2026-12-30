paso: 0
titulo: Añadir imágenes
entrada: Fotos, dibujos y mapas que se puedan utilizar, que sean correctos y que se sigan viendo al compartir el recurso.

## Elegir de dónde sale la imagen {#elegir}

El ejemplo es una propuesta de Ciencias para alumnado de 11 años: señalar las partes de una flor sobre una foto real. La imagen puede salir de tres sitios:

- **Una foto propia.** Es lo más sencillo, si no se ven personas ni datos que identifiquen a nadie.
- **Una foto o un dibujo de otra persona, con una [licencia](ayuda:licencia) que permita reutilizarlo.** Conviene para ver algo real.
- **Un dibujo hecho por la IA.** Sirve para esquemas sencillos y decoración. Para aprender un detalle, como en anatomía, mapas o aparatos, es mejor una foto o un dibujo fiable.

Encontrar una imagen en un buscador no da permiso para utilizarla.

## Buscarla y apuntar de quién es {#licencia}

Las fotos de otras personas se pueden buscar en [Wikimedia Commons](https://commons.wikimedia.org/), sin crear una cuenta. La web puede salir en inglés: entre paréntesis va cada nombre en ese idioma.

::: paso
### Buscar la imagen

Se escribe en el buscador, por ejemplo, «flor estambres» o, en inglés, «flower stamens». Conviene una foto en la que se vean bien las partes que se van a señalar y no haya personas reconocibles. Para seguir el ejemplo, sirve [la foto de las capturas](https://commons.wikimedia.org/wiki/File:RanunculusRepens-FoxRoost-Newfoundland.jpg).

Se pulsa la foto y, en el recuadro con sus datos, «Más detalles» («More Details»). Se abre la página del archivo.

{{captura:commons-buscar.webp|Buscador de Wikimedia Commons con una foto elegida y el botón «Más detalles» señalado|Wikimedia Commons: el botón «Más detalles». Foto de Jefficus, de dominio público.}}
:::

::: paso
### Mirar la licencia

Está más abajo, en «Licencia» («Licensing»). Lo más fácil es elegir una foto de dominio público, CC0 o CC BY. Con las dos primeras no hay condiciones; con CC BY hay que poner la cita y decir si se ha cambiado la imagen. CC BY-SA se explica [más abajo](#que-pide).

{{captura:commons-licencia.webp|Página de la foto, con el título «Licencia» señalado y, debajo, el aviso de dominio público|Wikimedia Commons: esta foto, de Jefficus, es de dominio público.}}
:::

::: paso
### Copiar la autoría y descargar la imagen

Se vuelve arriba y se pulsa «Descargar el archivo» («Download»). En la ventana que se abre, «Atribución» («Attribution») trae la cita preparada. Hay dos botones «Copy». Se pulsa el de abajo, junto a una línea con signos como «\<a href=…»: parece rara, pero lleva los enlaces y la IA la entiende. Se pega en un documento.

Debajo se elige el tamaño. Suele bastar el más cercano a 1000 píxeles de ancho.

{{captura:commons-archivo.webp|Página de la foto, con el botón «Descargar el archivo» señalado|Wikimedia Commons: el botón para descargar.}}

{{captura:commons-tamanos.webp|Ventana de descarga, con el segundo botón «Copy» y la lista de tamaños señalados|Wikimedia Commons: arriba se copia la cita y debajo se elige el tamaño.}}
:::

::: plegado Si la imagen se abre en vez de descargarse {#no-descarga}
Se pulsa sobre ella con el botón derecho y se elige guardarla.
:::

::: plegado Para saber más: un ejemplo de pie y qué pide cada licencia {#que-pide}
Con datos inventados, el pie puede quedar así: «Ana Ejemplo, CC BY 4.0, via Wikimedia Commons. Tamaño reducido». El nombre enlaza con la página del archivo, y la licencia, con su texto. Si falta alguno de los dos enlaces, se copia su dirección: la primera es la de la página del archivo, y la otra está en «Licencia».

Se cita a quien hizo la imagen, que puede no ser quien la subió. Si la cita no trae el nombre, está en esa página, en «Autor».

- **Dominio público o CC0**: se puede utilizar sin condiciones. Citar no suele ser obligatorio, pero conviene.
- **CC BY**: hay que citar la autoría, enlazar la licencia y decir si se ha cambiado la imagen. Las versiones anteriores a la 4.0 piden también el título, si lo tiene.
- **CC BY-SA**: lo mismo y, si se transforma la imagen o se crea algo a partir de ella, compartir el resultado con esa licencia.
:::

## Dársela a la IA {#pedir}

1. **Adjuntar la foto** en un chatbot, como [los de «En el chat»](paso-1.html#pegarlo-en-un-chatbot). El botón suele ser un «+» o un clip, junto al cuadro de texto.
2. **Contar la idea** con palabras corrientes y pegar debajo la cita copiada. Por ejemplo: «Te adjunto la foto de una flor. Quiero que alumnado de 11 años señale en ella los pétalos, los estambres y el centro verdoso, donde están los pistilos. Utiliza esta foto, no dibujes otra. Redúcela y métela dentro del archivo HTML, para que se vea aunque lo mueva de carpeta. Pon debajo la autoría que te pego, con sus enlaces, y añade que se ha reducido el tamaño. Pon también una descripción para quien no pueda verla. Antes de empezar, dime qué partes distingues en la foto». Los sépalos no se piden porque en la foto del ejemplo quedan detrás de los pétalos. Con otra flor, se nombran las partes que se vean en ella.
3. **Comparar lo que diga con la foto.** Si se equivoca en una parte, se le corrige o se busca otra foto.
4. **Pedirle que la haga**, si no la ha hecho ya: «Las partes están bien. Haz la actividad y dame el archivo HTML». Se recibe una página, en un [archivo HTML](ayuda:html), con esa foto y su autoría.

En diciembre de 2026, este ejemplo ha funcionado en ChatGPT y en Claude, con cuentas de pago. Con otro chatbot, una cuenta gratuita o un chat de incógnito, la IA puede responder que no consigue meter la foto.

::: plegado Si hay varias fotos o el chat no consigue meterlas {#varias}
Es más cómodo [un programa del ordenador](paso-3.html): las fotos se copian en la misma carpeta que la aplicación y se le pide lo mismo.

Con muchas fotos, un solo archivo puede pesar demasiado. Entonces se le pide que las deje aparte y se publica la carpeta entera, por ejemplo con [Netlify Drop](publicar.html#netlify). En ese caso, para la prueba del apartado siguiente se mueve toda la carpeta.
:::

## Comprobar que no desaparece {#comprobar}

Si la foto no está dentro del archivo, al compartirlo queda un hueco. Para saberlo:

1. Se descarga el archivo con el botón del chat ([si no aparece, hay ayuda](paso-1.html#descarga)) y se mueve, él solo, de «Descargas» a una carpeta vacía.
2. Se desconecta internet y se abre con doble clic. Tienen que verse todas las imágenes.
3. Se hace la actividad, también con la ventana estrecha, como en un móvil: cada zona tiene que seguir en su sitio.
4. Se conecta internet, se [sube al aula virtual o a otro sitio](publicar.html#enlace) y se abre donde lo vaya a ver el alumnado.

::: plegado Si falta una imagen {#falta}
Se le dice a la IA: «Al mover el archivo a otra carpeta, la foto no se ve. Métela dentro del HTML». Después se repite la prueba.
:::

::: plegado Si el dibujo lo hace la IA {#dibujo-ia}
Un dibujo puede parecer correcto y tener errores. Se compara con un libro o con otra fuente fiable, y se mira:

- **El número de partes**: que no falte ni sobre ninguna.
- **Los rótulos y las flechas**: que cada nombre señale lo que dice.
- **Las proporciones** y, en los mapas, **las fronteras**.
- **Los textos dentro de la imagen**: pueden tener letras cambiadas o palabras que no existen.

Conviene pedir que los rótulos sean texto de la página y no parte del dibujo: así se corrigen y se traducen sin repetirlo.

Los fallos se cuentan de uno en uno, por ejemplo: «La flecha del pistilo señala un estambre. Corrige solo eso».
:::
