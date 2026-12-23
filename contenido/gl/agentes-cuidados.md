paso: 5
titulo: Mantelos en marcha
entrada: Que hai que vixiar cando os axentes traballan sen ninguén diante: a seguridade, os fallos e o crédito que gastan.

{{etapas}}

## Antes de deixalos sós {#antes}

{{prompt:agente-seguridad}}

Ao probar este prompt, a IA avisou de algo que é doado pasar por alto: se o programa ten acceso ao correo ou á nube, o axente tamén o ten. O que non precise, desconéctase ou prohíbeselle usalo.

No diario e nesta guía, os axentes len textos que pode escribir calquera e que poderían agochar ordes. Por iso [só escriben no seu cartafol e non poden publicar](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0002-agentes-sin-terminal.md): diso encárgase un programa, despois de comprobar o resultado.

Ningún axente debe recibir datos do alumnado, tampouco nas instrucións nin nas notas.

## Cando algo falla {#avisos}

Un axente que falla sen avisar parece que funciona. Por iso convén que deixe sempre un resultado, aínda que non haxa novidades: se algún día falta, algo pasou.

{{prompt:agente-fallo}}

Para probalo, estragouse o programa á mantenta e borrouse o informe. A IA atopou o fallo, arranxouno, fixo a revisión que faltaba e anotou como evitar que se repetise.

Outras veces a causa é externa: o ordenador apagado, a aplicación pechada, a sesión caducada ou o crédito esgotado.

## Controlar o crédito dispoñible {#credito}

O uso dos axentes conta para o mesmo límite ca o resto do traballo coa IA. Se un o esgota, os demais paran e tampouco se pode seguir á man ata que se renove. Adoita haber dous límites á vez: un dunhas horas e outro semanal.

{{prompt:agente-credito}}

Ao probalo coa revisión de ligazóns, a IA non puido ver o saldo e explicou onde miralo. Tamén comprobou que ese traballo non gasta crédito: faino o programa que ela mesma escribira, e só cómpre a IA se aparece algo dubidoso.

Estas son as regras que se seguen cos axentes do diario e desta guía:

- **Primeiro resérvase crédito para o traballo que se fai só cada día.** Despois vai o uso habitual, e o que gasta moito faise co que sobra.
- **O límite semanal repártese entre os días**: unha sétima parte para cada un. Se se gasta antes do previsto, o traballo longo queda para máis adiante.
- **Un traballo longo ten un límite**, fixado antes de comezar. Ao chegar a el, a IA anota en que punto quedou e continúa outro día.
- **Mídese o consumo**: mírase o crédito antes e despois dunha execución para saber canto custa.
- **Do traballo sinxelo encárgase un modelo lixeiro**, e do que segue regras fixas encárgase un programa sen IA.
- **O axente só traballa se hai algo que facer.** Nesta guía, un programa vixía os datos cada día e chama á IA cando algún cambia.

A conversa tamén inflúe: cando é moi longa, para responder vólvese ler todo o anterior e gástase máis.

Pódese consultar o crédito que queda:

- **Claude**: coa orde <b>/usage</b> na consola ([axuda oficial](https://code.claude.com/docs/en/costs)).
- **ChatGPT (Codex)**: con <b>/status</b> na consola ou no seu panel de uso ([axuda oficial](https://learn.chatgpt.com/docs/pricing)).
- **Antigravity**: en <b>Settings > Usage</b>, ou con <b>/usage</b> na consola ([axuda oficial](https://antigravity.google/docs/plans)).

Algúns plans permiten seguir pagando á parte cando se esgota o límite. Convén comprobar se esa opción está activada antes de deixar un axente só.

## Revisar como van {#revision}

{{prompt:agente-revisar}}

No diario faise unha revisión semellante cada semana.
