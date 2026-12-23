# 2. Los datos que caducan se guardan aparte de los textos

Fecha: 2026-12-23 · Estado: aceptado

## Contexto

Las herramientas, sus precios y sus instrucciones de instalación cambian cada pocos meses. La guía se actualizará con regularidad y tendrá cinco idiomas.

## Decisión

Las consolas, su coste y sus órdenes están en `datos/consolas.json`, con la fecha de comprobación. Cada prompt tiene su archivo. `construir.py` los inserta en los textos y genera HTML estático, sin dependencias en el navegador.

## Alternativas descartadas

- Escribir las órdenes en cada página: habría que corregirlas en cinco idiomas.
- Un gestor de contenidos o un generador externo: añade mantenimiento sin aportar nada necesario.

## Consecuencias

Un cambio de instalación se corrige una vez. Los rótulos de la interfaz y los avisos del archivo de datos están ahora en castellano: habrá que separarlos por idioma antes de traducir.
