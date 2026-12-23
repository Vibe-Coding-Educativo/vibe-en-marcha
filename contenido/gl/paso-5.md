paso: 5
titulo: A IA traballa soa
entrada: Para persoas que xa utilizan un programa do [paso 3](paso-3.html) ou unha consola do [paso 4](paso-4.html). Crear axentes é a técnica máis avanzada do vibe coding e pídeselle á IA do mesmo xeito ca o resto.

{{etapas}}

## Crear o primeiro axente

Ata aquí, a IA fai unha tarefa cando se lle pide. Un [axente](ayuda:agente) ten un traballo: empeza á hora fixada, comproba o que fixo e deixa o resultado. Funciona no propio ordenador, sen servidor nin claves.

{{info:agente}}

::: paso
### Elixir un traballo que se repita

Convén que o primeiro sexa pequeno e doado de comprobar. Non debe utilizar datos do alumnado. En [Ideas de axentes](#ideas) hai máis exemplos.
:::

::: paso
### Abrir un cartafol novo

Créase un cartafol para o axente, por exemplo «o-meu-axente», e cópianse dentro os ficheiros cos que vai traballar. Despois ábrese co programa de escritorio ou coa consola.
:::

::: paso {#pedir}
### Pedir o axente

{{formulario:agente-crear}}

A IA pregunta o que lle falta por saber. Coas respostas escribe as instrucións do axente e fai unha primeira proba.

{{captura:agente-informe.webp|Informe do axente: dúas ligazóns que non funcionan, o material onde aparece cada unha e que facer|Informe real dun axente creado con este prompt en Codex. Atopou as dúas ligazóns rotas que se puxeran para probalo.}}
:::

::: paso
### Comprobar o resultado

Compárase co que se faría á man. Se algo non está ben, explícaselle e pídeselle que o corrixa tamén nas súas instrucións, para que non volva pasar.
:::

::: paso {#programar}
### Poñerlle un horario

Cando o resultado é bo dúas ou tres veces seguidas, pode comezar só.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

O ordenador ten que estar acendido a esa hora. As consolas non sempre permiten programar tarefas. Nese caso, a IA utiliza as do sistema operativo.
:::

## Que facer agora

O axente xa traballa só. O seguinte paso é [darlle memoria](agentes-memoria.html), para que aprenda do que se lle corrixe, e despois [formar un equipo](agentes-equipo.html).

## Ideas de axentes {#ideas}

- **Revisar ligazóns**: abre as dos materiais e avisa das que xa non funcionan.
- **Probar aplicacións publicadas**: utilízaas como o alumnado e describe os fallos.
- **Preparar unha actividade cada semana**: créaa a partir da programación e déixaa lista para revisar.
- **Seguir as novidades dunha materia**: búscaas nas páxinas que se lle indican e resume cada unha coa súa ligazón.
- **Manter unha colección**: ordena os recursos dun cartafol e propón que actualizar.

O axente pode preparar o traballo, pero non debe corrixir nin cualificar o alumnado: habería que darlle os seus datos e é unha decisión da persoa.

::: plegado Que diferenza hai cun chatbot ou cun bot
Un chatbot responde cando se lle escribe. Un bot é un programa que responde noutro sitio, como Telegram, e pode levar IA ou non. Un axente recibe un obxectivo, decide os pasos, utiliza ficheiros e programas e comproba o que fixo. O programa do paso 3 ou 4 xa é un axente de propósito xeral. Aquí asígnaselle un oficio propio.
:::
