# 12. Un índice por secciones, a la vista en todas las páginas

Fecha: 2026-12-29 · Estado: aceptado

## Contexto

El menú era una barra con los cinco pasos y seis botones al mismo nivel. Al añadir una página sobre buscadores y documentos no hubo sitio para ella y quedó al final de «Ideas», donde no se encontraba. Juan José de Haro lo resumió así: «una vez abres algo uno se pierde y no sabe donde está ni la relación que hay entre unas paginas y otras, la jerarquia». Propuso un menú como el de la [guía de IA en educación](https://iaeducacion.github.io/) y aprobó el reparto en secciones.

## Decisión

- **Seis secciones** (`datos/indice.json`): Empezar, Formas de crear, Técnicas, Revisar y publicar, Ayuda y Sobre la guía. Cada página está en una sola.
- **El índice, a la izquierda y siempre a la vista** en el ordenador, con la sección abierta y la página marcada; en pantallas estrechas, plegado encima de la página. Los pasos conservan su número y su color.
- **Cada sección tiene su página**, `seccion-<id>.html`: de qué trata y qué hay en cada una de sus páginas. Pulsar el nombre de la sección solo desplegaba el índice, y Juan José de Haro esperaba encontrar allí la explicación. En el índice, el nombre abre la página y la flecha despliega. No se escribe aparte: reúne las entradas que las páginas ya tienen.
- **Cada página dice dónde está**: la sección, encima del título, y debajo, sus apartados. En pantallas estrechas termina con las demás páginas de su sección.
- **«Técnicas» reúne lo que sirve con cualquier programa.** Conversar con la IA, adaptar una aplicación y partir de un material propio salen de «Buenas prácticas» e «Ideas»; «Buscar y preguntar» se divide en dos. Los textos se mudan, no se reescriben.
- **La portada presenta la guía entera**, como la de IA en educación: a la izquierda, el título, la guía viva y el camino en pequeño, que es un solo enlace; a la derecha, las seis secciones con su dibujo. Cambia en esto los ADR [5](0005-un-camino-con-color-y-ejemplos-a-la-vista.md) y [9](0009-los-pasos-se-eligen.md).
- **El camino completo pasa a «Por dónde empezar»**, la primera página de Empezar, con la tabla «Quién hace cada cosa». Sustituye a «Elegir por la situación», que decía lo mismo.
- **El número de cada forma de crear indica la autonomía de la IA**, cuánto hace por su cuenta, y se dice que no es un orden. Es lo que enseña la tabla.
- **Las secciones no llevan color propio**: el color identifica las cinco formas de crear.
- **Las direcciones ya compartidas siguen valiendo**: `datos/mudados.json` dice a qué página ha ido cada apartado, y el navegador cambia solo de una a otra.
- **La Ayuda pasa a llamarse Glosario**, que es lo que contiene; «Ayuda» es la sección que la reúne con «Si algo falla».
- **Las formas de crear se llaman por su sitio** (en el chat, en una web…), no «paso 1» a «paso 5»: la palabra daba a entender que se siguen uno detrás de otro, lo contrario del ADR 9. Las direcciones (`paso-3.html`) no cambian.

## Alternativas descartadas

- **Añadir un botón más a la barra**: ya ocupaba toda la fila y seguiría sin decir qué relación hay entre las páginas.
- **Menús que se despliegan desde la barra**: esconden la estructura hasta que se pulsa y no enseñan dónde se está.
- **«Niveles» o «complejidad» para las formas de crear**: «nivel» se confunde con los del MIAE y también suena a escalera, y no siempre es más difícil la del número mayor.

## Consecuencias

- El texto dispone de menos ancho en el ordenador: las figuras se adaptan al de la página, no al de la ventana.
- Una página nueva exige decidir su sección, y mudar un apartado, apuntarlo en `datos/mudados.json`.

## Validación

El buscador encuentra una buena respuesta entre las tres primeras en el 98 % de las búsquedas de prueba en castellano y entre el 98 y el 100 % en los demás idiomas. Se han probado doce páginas, repartidas entre los cinco idiomas, en Chromium, Firefox y WebKit, en escritorio, móvil y tableta, y nueve direcciones antiguas en los tres navegadores. No se ha probado con docentes que no conozcan la guía.
