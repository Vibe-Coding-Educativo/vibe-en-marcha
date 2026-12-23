paso: 5
titulo: A IA traballa soa
entrada: Para persoas que xa traballan co [terminal](paso-4.html). Crear axentes é a técnica máis avanzada do vibe coding e faise falando coa IA, coma todo o demais.

Un axente sinxelo tamén se pode crear co [programa do ordenador](paso-3.html), pero en xeral só traballa mentres a aplicación está aberta. Para un equipo que funcione sempre só é máis axeitado o terminal: ponse en marcha cando toca, fai o traballo e péchase.

{{etapas}}

## Pedir que un traballo se faga só

Non cómpre saber como se monta un [axente](ayuda:agente), nin sequera pedilo con ese nome. Cóntase que se quere conseguir e a IA propón como facelo e prepárao.

{{info:conversacion}}

Os prompts desta páxina son exemplos do que se pode dicir, non fórmulas. Probáronse un tras outro, nunha mesma conversa con Codex, con dous materiais nos que se puxeran á mantenta dúas ligazóns rotas.

::: paso {#pedir}
### Contar que se quere conseguir

Escríbese nunha conversa nova. Se o programa pide un cartafol, escóllese o que contén os materiais.

{{formulario:agente-crear}}

Na proba, a IA respondeu cunha proposta breve, tres preguntas e un aviso: o ordenador tiña que estar acendido. É o momento de aclarar as dúbidas e cambiar o que non convenza.
:::

::: paso
### Pedir unha proba

Cando a proposta convence, a IA fai o traballo unha vez.

{{prompt:agente-prueba}}

Na proba, creou pola súa conta un cartafol cun programa, as súas instrucións e un informe, e atopou as dúas ligazóns rotas.
:::

::: paso {#corregir}
### Dicir que non serve e por que

{{formulario:agente-corregir}}

A IA puxo as ligazóns rotas ao principio, resumiu as demais nunha liña e anotou ese criterio para os informes seguintes. Repítese ata que o resultado se poida utilizar.

{{captura:agente-informe.webp|Informe breve: primeiro as dúas ligazóns rotas, co material no que aparece cada unha, e ao final o reconto|O informe da proba, despois da corrección.}}
:::

::: paso {#programar}
### Deixalo a funcionar só

O horario fíxase ao final, cando o traballo xa sae ben.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

O ordenador ten que estar acendido a esa hora. As consolas non sempre permiten programar tarefas. Nese caso, a IA pode utilizar as do sistema operativo.
:::

## Que creou a IA {#dentro}

Segundo o traballo, a IA prepara todas ou algunhas destas pezas. Non cómpre tocalas, pero convén saber que existen.

{{info:agente}}

Sempre se lle pode preguntar:

{{prompt:agente-quien}}

## Regras para calquera traballo {#reglas}

- **Contar que resultado se quere** e deixar que a IA propoña como conseguilo.
- **Falar antes de facer.** Unha proposta pódese cambiar cunha mensaxe.
- **Ver unha proba antes de dar o visto e prace.**
- **Corrixir explicando o motivo**, para que sirva tamén a próxima vez.
- **Automatizar só o que xa sae ben.**
- **Partir do que xa se fixo.** [Os traballos anteriores serven de modelo](agentes-memoria.html#modelo) para os novos.
- **Engadir axentes cando algo falla**, non antes. [Cada problema indica que falta](agentes-equipo.html#crecer).
- **Controlar o crédito.** Un axente pode [gastar o que precisan os demais](agentes-cuidados.html#credito).
- **Decidir sempre** que se publica, que se borra e que datos se utilizan.

## Traballos que xa se fan así {#ideas}

Todos se fan hoxe no [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html) ou nesta guía, con axentes ou con programas que escribiu a IA:

- **Revisar as ligazóns** do que se publicou e avisar das que deixaron de existir.
- **Comprobar que os datos seguen a ser certos**, abrindo a páxina oficial de cada un.
- **Ler cada documento novo** dunha biblioteca e explicar nun artigo o que contén.
- **Traducir** a outras linguas o que se publica.
- **Probar os prompts** desta guía unha vez ao mes e comprobar que as aplicacións que saen deles funcionan.

Corrixir ou cualificar o alumnado queda fóra: habería que darlle á IA os seus datos e a decisión correspóndelle á persoa.

## Que facer agora

O traballo xa se fai só. O seguinte paso é [que o axente aprenda do que xa se fixo](agentes-memoria.html).

::: plegado Que diferenza hai cun chatbot ou cun bot
Un chatbot responde cando se lle escribe. Un bot é un programa que responde noutro sitio, como Telegram, e pode levar IA ou non. Un axente recibe un obxectivo, decide os pasos, utiliza ficheiros e programas e comproba o que fixo. O programa do paso 3 ou 4 xa é un axente de propósito xeral. Aquí encárgaselle un traballo propio.
:::
