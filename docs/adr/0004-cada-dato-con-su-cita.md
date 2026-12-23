# 4. Cada dato de una herramienta, con su cita literal

Fecha: 2026-12-23 · Estado: aceptado

## Contexto

La página de sistemas da límites gratuitos, edades, formas de sacar los archivos y uso de los datos de catorce herramientas. Cambian a menudo y la guía tiene que mantenerse sola.

## Decisión

`datos/sistemas.json` guarda, junto a cada dato, su página oficial y una cita literal corta. Las citas no se muestran: sirven para comprobar cada día que siguen ahí. Un dato sin cita no se publica. Las órdenes de instalación se prueban además cada semana en ordenadores limpios (`.github/workflows/instalacion.yml`).

## Consecuencias

La prueba de instalación encontró el primer día que Claude Code no quedaba disponible en Windows al abrir otra ventana, aunque su instalador terminaba bien: la orden de la guía añade ahora la ruta que faltaba.

El recuento de los sistemas más nombrados sale de las conversaciones del grupo de octubre de 2025 a septiembre de 2026, contando a todas las personas. La página da el orden, no las cifras, y avisa de que indica de qué se habla, no cuál es mejor.
