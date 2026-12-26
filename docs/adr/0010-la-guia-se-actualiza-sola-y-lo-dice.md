# 10. La guía se actualiza sola y lo dice

Fecha: 2026-12-24 · Estado: aceptado

## Contexto

La portada dice que la guía se actualiza a sí misma, pero solo lo hacían los datos con cita: precios, límites, enlaces e instalación. Lo nuevo, las instrucciones y las capturas dependían de que alguien se diera cuenta. Juan José de Haro decidió que todo fuera automático, con un informe después, y que quedara claro quién escribe.

## Decisión

- **Los agentes publican solos**: cada semana, instrucciones que han cambiado, avisos de seguridad y herramientas que cierran; cada dos semanas, metodología y herramientas nuevas, sin un número fijo. Cada sábado se releen cinco partes: las tres que llevan más tiempo sin leerse y las dos más dudosas; ninguna pasa de siete semanas.
- **Las pistas** salen de los grupos de Telegram, el Diario de IA Educativa e Internet; **las pruebas**, de la fuente original. La metodología necesita dos fuentes independientes o una prueba hecha.
- **Quien examina un cambio no lo ha escrito**, y ante una duda no se publica.
- **Las ideas de fondo no las cambian los agentes**: el diálogo antes que los prompts (ADR 8), los pasos a elección (ADR 9), hacer antes que leer (ADR 1), y que la IA no califica ni recibe datos del alumnado.
- **Las dudas vuelven** (26-12-2026): un dato sin comprobar no se publica y se busca otra vez los sábados siguientes, tres como mucho.
- **Se explica** en una página propia, `como-funciona.html`, enlazada en el pie, en llano, para quien quiera saber cómo funciona. Estuvo unas horas en los créditos, pero mezclaba el funcionamiento con la privacidad (Juanjo, 26-12-2026). Si cambia el recorrido de los agentes, se cambia también allí.
- **Se dice**: el pie de todas las páginas, los créditos y cada versión automática de Novedades indican que escribe y publica la IA. La responsabilidad es de su autor.
- Cada cambio es un commit aparte, para poder deshacerlo.

## Riesgos y limitaciones

- Puede publicarse un error que ninguna persona ha leído. Lo limitan el examen, los topes y el informe.
- Entre un cambio en una herramienta y su corrección pasan días.
- Las capturas de programas que piden una cuenta no se rehacen sin una persona con la sesión abierta.
