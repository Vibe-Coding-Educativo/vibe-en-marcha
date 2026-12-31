# 5. Un camino con color y ejemplos a la vista

Fecha: 2026-12-23 · Estado: aceptado; la muestra de la portada y el orden de los pasos cambian en el [ADR 9](0009-los-pasos-se-eligen.md)

## Contexto

La primera versión era casi toda texto sobre fondo claro. Juanjo la vio «muy seria y algo sobria», pidió que fuera más atractiva, con el grupo de Telegram presente e infografías donde ayuden, y propuso algo parecido a la Escuela Bilateria, «no igual».

## Decisión

- **La portada enseña lo que se consigue**: el principio de un prompt y la aplicación que salió de él, con cinco ejemplos.
- **Los cuatro pasos son un camino de montaña** con una parada por paso y alguien trabajando en ella. De la Escuela se toma la idea de un lugar con gente al que se entra; el camino sale del nombre de la guía. Lo dibuja `herramientas/camino.py`: el suelo de cada parada empieza donde acaba el de la anterior.
- **Los cuatro pasos se ven sin desplazarse** en una pantalla de portátil: la presentación y la muestra ocupan poco alto, la cuesta es suave y la frase de cada paso es un bocadillo encima de su dibujo. La primera versión ocupaba toda la pantalla y tapaba lo importante.
- **Un color y un dibujo por página.** Los de los pasos son los de siempre, más vivos. El tema claro es claro entero; el oscuro tiene luna y estrellas.
- **Las ideas son una galería** con la imagen de cada aplicación.
- **Las infografías se hacen con HTML**, no con imágenes: se traducen con el resto, se leen en el móvil y con lector de pantalla. Son el recorrido de la primera aplicación, el ciclo de mejora, GitHub y el reparto de tareas entre la IA y la persona.
- **El grupo de Telegram** está en la cabecera, en una franja al final de cada página y en el pie.

## Alternativas descartadas

- Un edificio con salas, como la Escuela: repetiría su idea y no diría nada del recorrido.
- Infografías como imagen: habría que rehacer cinco por cada cambio de texto.

## Consecuencias

Un cambio de tareas entre pasos se hace en `REPARTO` (`construir.py`), y un rótulo nuevo, en los cinco idiomas.

## Ancho del texto (31-12-2026)

El texto ya no lleva un ancho máximo propio y acaba en el mismo margen que las tarjetas y los esquemas: el límite anterior dejaba un hueco a la derecha en el ordenador. A cambio, las líneas son más largas, y para compensarlo la letra crece un poco con la ventana. En el móvil no cambia nada.
