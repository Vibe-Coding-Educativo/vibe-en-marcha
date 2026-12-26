paso: 5
titulo: Que aprendan de lo ya hecho
entrada: Para no empezar de cero cada vez. El agente recuerda lo que se le ha corregido, y cada trabajo nuevo toma como modelo los anteriores.

{{etapas}}

## Corregir una vez, no cada semana

Normalmente, cada sesión empieza sin recordar la anterior. En el Diario de IA Educativa se midió: en veinte noches hubo [234 correcciones al agente que redacta](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0119-la-experiencia-de-los-agentes.md), casi siempre de lo mismo. Desde entonces, los agentes apuntan lo que se les corrige y lo leen antes de empezar.

{{prompt:agente-memoria}}

De esa experiencia salen tres reglas:

- **Las notas concretas funcionan mejor que los consejos.** Decir qué hay que buscar antes de entregar redujo los fallos; «explica las palabras técnicas» no los redujo.
- **Las notas tienen un límite.** Lo repetido se junta y lo que ya no vale se quita.
- **Hay que comprobar si sirven.** Si el fallo sigue, la nota se cambia.

## Un trabajo sirve de modelo para el siguiente {#modelo}

Los agentes que ponen al día esta guía se hicieron a partir de los del diario. Se aprovechó que uno corrige y otro comprueba desde cero, y que ninguno puede publicar por su cuenta. Se cambió el ritmo: el diario sale cada noche, pero en la guía un programa vigila los datos cada día y los agentes trabajan [una vez por semana](creditos.html#mantenimiento).

Para hacer lo mismo, se cuenta el trabajo nuevo y se añade:

{{formulario:agente-modelo}}

En la prueba se pidió revisar las imágenes tomando como modelo la revisión de enlaces. La IA encontró las notas de aquel trabajo, mantuvo el informe breve con los fallos al principio y la segunda comprobación, y explicó qué cambiaba al tratarse de imágenes.

## La memoria expandida {#expandida}

Para tomar un trabajo como modelo, la IA tiene que poder encontrarlo y saber por qué se hizo así. La [memoria expandida](https://jjdeharo.github.io/memoria-expandida/) es un sistema libre que lo hace posible. La comparten todos los agentes del ordenador: lo que se corrige a uno sirve para los demás, y lo que se resolvió en un proyecto se aprovecha en el siguiente. Tiene cuatro capas:

{{info:memoria}}

Un repaso diario la mantiene al día. Funciona en el propio ordenador con Claude Code, Codex y Antigravity. La instala la IA con este prompt:

{{prompt:memoria-expandida}}

Las notas contienen información personal: se quedan en el ordenador y no se deben subir a un repositorio público. Conviene leerlas de vez en cuando, porque los agentes siguen también las que están mal.

## Guardar una forma de trabajar {#oficio}

{{info:oficio}}

Una forma de trabajar que se repite en varios proyectos se puede guardar como una [«skill»](ayuda:skill). Antes de instalar una ajena, conviene leer [este aviso](buenas-practicas.html#skills).

{{prompt:agente-skill}}

## Qué hacer ahora

Cuando un agente se queda corto, se puede [formar un equipo](agentes-equipo.html).
