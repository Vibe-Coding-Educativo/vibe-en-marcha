paso: 5
titulo: Formar un equipo
entrada: Cuando un agente se queda corto, el trabajo se reparte entre varios. El equipo crece poco a poco, a medida que se ve qué falta.

{{etapas}}

## Cada problema indica qué añadir {#crecer}

El [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html) lo escribe cada noche una redacción de agentes. Empezó con siete y, siete semanas después, tiene 18. Estos son algunos de los problemas que la hicieron crecer:

- **Un dibujo salió con manchas negras y nadie lo había mirado.** Se añadió [un agente que revisa los dibujos](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0005-revision-de-dibujos.md), además de un programa que comprueba los colores y los rótulos.
- **Nadie vigilaba las normas de estilo**, porque quien revisaba los datos ya tenía bastante. Se añadió [un corrector](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0083-revision-de-estilo-cada-noche-con-programa-y-con-corrector.md).
- **Un fallo podía dejar un día sin diario.** Se prepararon [artículos de reserva](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0021-ningun-dia-sin-numero.md).
- **Los fallos de madrugada esperaban a que alguien los arreglara.** Se añadió [un agente que los repara](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0087-un-agente-reparador-para-cualquier-fallo.md).

La regla vale para cualquier trabajo: primero se ve el problema y después se decide si lo resuelve otro agente, un programa sin IA o un cambio en las instrucciones.

Este es hoy el recorrido de un artículo:

{{info:equipo}}

Otro ejemplo es [el equipo que mantiene al día esta guía](creditos.html#mantenimiento).

## Empezar por quien revisa {#dos}

El agente que revisa no es el que ha hecho el trabajo, y vuelve a las fuentes en lugar de fiarse de lo escrito.

{{formulario:agente-equipo}}

Al probarlo, la IA puso como roto un enlace que funcionaba. El agente que revisaba, sin saberlo, abrió la página original y encontró el error.

## Qué conviene acordar con la IA {#reparto}

- **Qué ocurre con lo que no supera la revisión.** En el diario, un dato que no se puede confirmar se quita, y un dibujo que no se entiende se devuelve.
- **Cuántas veces puede volver atrás** un trabajo, para que no se quede dando vueltas.
- **Qué parte puede hacer un programa sin IA.** Contar, medir, comprobar enlaces y publicar no necesitan un agente.
- **Qué modelo utiliza cada uno.** En el mantenimiento de esta guía, uno ligero filtra los cambios, otro los corrige y el más capaz comprueba.
- **Cuánto puede gastar.** Cada agente que se añade gasta más: conviene [medirlo](agentes-cuidados.html#credito).
- **Qué decide siempre la persona**: lo que se publica y lo que cambia las normas.

## Qué hacer ahora

Un equipo que trabaja solo necesita algo de atención: [cómo mantenerlo en marcha](agentes-cuidados.html).
