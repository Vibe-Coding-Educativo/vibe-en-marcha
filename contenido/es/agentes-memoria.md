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

Un repaso diario la mantiene al día. Para tenerla basta un agente instalado en el ordenador, de escritorio o de consola (Claude Code, Codex o Antigravity), sin servidor. En las versiones web no funciona, porque no pueden leer ni escribir los archivos del ordenador. Se instala **una vez en cada ordenador**, no dentro de cada proyecto.

Las notas contienen información personal: se quedan en el ordenador y no se deben subir a un repositorio público.

::: paso {#instalar-memoria}
### Abrir una conversación nueva

Se abre el [programa del ordenador](paso-3.html) o la [consola](paso-4.html) y se empieza una conversación nueva. En el programa de Claude se usa la pestaña **Code**, con **Local**, y en el de ChatGPT, la parte de **Codex**: el chat normal no sirve. No hace falta usar la carpeta de ningún proyecto: vale una nueva y vacía.
:::

::: paso
### Pegar el prompt y enviarlo

{{prompt:memoria-expandida}}

El programa puede pedir [permiso](ayuda:permiso) para descargar, ejecutar o instalar Python, que la memoria necesita (versión 3.9 o posterior). Conviene leer qué quiere hacer antes de aceptar.
:::

::: paso
### Contestar y comprobar

Pregunta, de una en una, solo lo que no puede averiguar. Crea la memoria en la carpeta «memoria-expandida», dentro de la carpeta personal (la del usuario del ordenador); si se prefiere otro sitio, se le dice. Al terminar cuenta qué ha montado, dónde está y cómo se quita. Para comprobarlo, se abre otra conversación y se pregunta: «¿Qué sabes de mí?».
:::

Desde entonces se trabaja como siempre, cada proyecto en su carpeta: cada uno guarda sus notas y lo que sirve para todos va a la memoria común. Si hay varios agentes, no hay que repetir la instalación, que ya añade las instrucciones a cada uno. Conviene leer las notas de vez en cuando, porque los agentes siguen también las que están mal.

## Guardar una forma de trabajar {#oficio}

{{info:oficio}}

Una forma de trabajar que se repite en varios proyectos se puede guardar como una [«skill»](ayuda:skill). Antes de instalar una ajena, conviene leer [este aviso](buenas-practicas.html#skills).

{{prompt:agente-skill}}

## Qué hacer ahora

Cuando un agente se queda corto, se puede [formar un equipo](agentes-equipo.html).
