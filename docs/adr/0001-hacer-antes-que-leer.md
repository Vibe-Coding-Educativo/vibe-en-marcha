# 1. Cada paso empieza creando una aplicación

Fecha: 2026-12-23 · Estado: aceptado

## Contexto

La guía se dirige a docentes con experiencia muy distinta. Quien llega nuevo tiene que conseguir su aplicación en pocos minutos, sin leer antes una introducción, y lo mismo vale para quien quiere empezar por la consola.

## Decisión

La portada lleva a cuatro pasos independientes, los de la infografía «¿En qué paso estás?». Cada tarjeta empieza por la situación de la persona, en primera persona, y no por la herramienta; la portada dice que la primera vez se empieza por el paso 1, y cada paso indica para quién es y qué hacer al acabar. Cada uno empieza por las acciones necesarias para tener una aplicación, con un prompt que se completa con el tema y la edad. Las ampliaciones van plegadas y las definiciones, en una Ayuda que se abre sin salir de la página. Las tareas técnicas se resuelven con un prompt para la IA.

Los pasos 1 a 4 acaban con «Seguir hablando hasta que quede bien» ([ADR 8](0008-el-dialogo-antes-que-los-prompts.md)), a la vista y sin plegar: la primera versión casi nunca es la buena, y una persona nueva puede creer que ha fallado ella. «Dónde publicar» y «Buenas prácticas» son páginas aparte, porque sirven para los cuatro pasos.

## Alternativas descartadas

- Una guía lineal, con los conceptos al principio: retrasa el primer resultado.
- Explicar Git y GitHub con sus órdenes: la IA de la consola puede ejecutarlas.

## Consecuencias

Cada paso repite lo imprescindible para no depender de los demás. Los prompts pasan a ser la pieza que más hay que probar.

## Evidencia

El 23-12-2026, el prompt del paso 4 produjo una aplicación en Codex (99 s), en Claude Code (152 s) y en Antigravity (entre seis y siete minutos, con pruebas en el navegador y cuatro fallos corregidos), en Linux y con el programa ya instalado. El del paso 1 obtuvo respuesta en ChatGPT en alrededor de un minuto; su archivo no se descargó ni se probó. El del paso 2 tardó 4 min 45 s en Google AI Studio, y un cambio posterior, 2 min 43 s; se comprobaron el ejercicio de elegir fracción, la pista del primer fallo y la explicación del segundo, no los diez ejercicios. El del paso 3 se probó con Claude Sonnet en la consola, no en las aplicaciones de escritorio: propuso tres mejoras en 16 s y aplicó una en 60 s, que se comprobó después en el navegador. Los doce prompts de «Ideas para empezar» se probaron el mismo día: once con Claude Sonnet y la caja de ritmos con Codex (GPT-6.2 Sol). Todos dieron una aplicación sin errores al abrirla en Chromium, en Firefox y a 317 px de ancho; se utilizó una parte de cada una, no todos sus casos. Antes de ofrecerlas para usar, otra IA leyó el código entero de cada una (Gemini Neon, ocho; GPT-6.2 Sol, cuatro): se corrigieron errores menores en siete, y su pie lo dice. Los agentes tenían cargadas las instrucciones personales del autor, que piden cuidar la accesibilidad y el diseño, así que el resultado en un chat corriente puede ser más sencillo. Son tiempos de la IA, no de una persona que empieza.

## Riesgos y limitaciones

No se han probado las aplicaciones de escritorio del paso 3 (sus instrucciones salen de la documentación oficial), la instalación en Windows y Mac, el recorrido con personas nuevas ni el prompt que publica en GitHub.
