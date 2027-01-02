paso: 5
titulo: Mantelos en marcha
entrada: Que hai que vixiar cando os axentes traballan sen ninguén diante: a seguridade, os fallos e o crédito que gastan.

## Antes de deixalos sós {#antes}

**Deixar que un axente use os ficheiros ten un risco para a privacidade.** O que le envíase case sempre á empresa que ofrece a IA. Ademais, elixir un cartafol non o encerra nel: segundo o programa e os [permisos](ayuda:permiso) que se lle desen, pode ler outros ficheiros do ordenador sen preguntar. Para reducir o risco:

- Créase un cartafol só para o axente, con copias do que precisa, e elíxese ese ao comezar a conversa.
- Non se lle dan datos do alumnado, nin nese cartafol nin nas instrucións nin nas notas.
- Se no ordenador hai documentos con eses datos, convén usar o axente noutro que non os teña, ou consultalo antes co centro.

Despois, na conversa onde se creou o axente, pídeselle á IA que revise o demais:

{{prompt:agente-seguridad}}

Ao probar este prompt, a IA avisou de algo que é doado pasar por alto: se o programa ten acceso ao correo ou á nube, o axente tamén o ten. O que non precise, desconéctase ou prohíbeselle usalo.

No diario e nesta guía, os axentes len textos que pode escribir calquera e que poderían agochar ordes. Por iso [só escriben no seu cartafol e non poden publicar](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0002-agentes-sin-terminal.md): diso encárgase un programa, despois de comprobar o resultado.

::: plegado Para saber máis: ata onde pode ler un axente {#leer}
Por exemplo, no modo «Auto», no que traballa sen pedir permiso a cada paso, Claude Code [pode ler sen preguntar ficheiros do ordenador que están fóra do cartafol elixido](https://code.claude.com/docs/en/permission-modes), se non se cambia a súa configuración.

Para bloquealo, co cartafol do axente aberto, díselle: «Configúrate para non poder ler ficheiros de fóra deste cartafol». Para comprobalo, nunha conversa nova pídeselle que lea un documento sen importancia doutro cartafol. Se o le, non está bloqueado.

[Ese bloqueo non o cobre todo](https://code.claude.com/docs/en/permissions): as ordes da terminal e os servizos conectados van á parte. Pedirlle só nas instrucións que non saia do cartafol axuda, pero non llo impide. O máis seguro é que eses ficheiros non estean no ordenador.
:::

## Cando algo falla {#avisos}

Un axente que falla sen avisar parece que funciona. Por iso convén que deixe sempre un resultado, aínda que non haxa novidades: se algún día falta, algo pasou.

{{prompt:agente-fallo}}

Para probalo, estragouse o programa á mantenta e borrouse o informe. A IA atopou o fallo, arranxouno, fixo a revisión que faltaba e anotou como evitar que se repetise.

Outras veces a causa é externa: o ordenador apagado, a aplicación pechada, a sesión caducada ou o crédito esgotado.

## Controlar o crédito dispoñible {#credito}

**Os axentes non se pagan á parte.** En [Claude](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan), ChatGPT (Codex) e Antigravity gastan do límite da subscrición, tamén cando traballan sós. Non fai falta a API (interface de programación de aplicacións), unha conexión para programas que funciona cunha clave e se cobra segundo o uso. Para asegurarse, pódeselle dicir á IA: «Comproba que o axente funciona coa miña subscrición e non cunha clave de API. Se non é así, dime como cambialo».

O límite é o mesmo para todo o traballo coa IA. Se un axente o esgota, os demais paran e tampouco se pode seguir á man ata que se renove. Adoita haber dous límites á vez: un dunhas horas e outro semanal.

{{prompt:agente-credito}}

Ao probalo coa revisión de ligazóns, a IA non puido ver o saldo e explicou onde miralo. Tamén comprobou que ese traballo non gasta crédito: faino o programa que ela mesma escribira, e só cómpre a IA se aparece algo dubidoso.

Estas son as regras que se seguen cos axentes do diario e desta guía:

- **Primeiro resérvase crédito para o traballo que se fai só cada día.** Despois vai o uso habitual, e o que gasta moito faise co que sobra.
- **O límite semanal repártese entre os días**: unha sétima parte para cada un. Se se gasta antes do previsto, o traballo longo queda para máis adiante.
- **Un traballo longo ten un límite**, fixado antes de comezar. Ao chegar a el, a IA anota en que punto quedou e continúa outro día.
- **Mídese o consumo**: mírase o crédito antes e despois dunha execución para saber canto custa.
- **Do traballo sinxelo encárgase un modelo lixeiro**, e do que segue regras fixas encárgase un programa sen IA.
- **O axente só traballa se hai algo que facer.** Nesta guía, un programa vixía os datos cada día e a IA só os corrixe se algún cambiou.

A conversa tamén inflúe: cando é moi longa, para responder vólvese ler todo o anterior e gástase máis.

Pódese consultar o crédito que queda:

- **Claude**: coa orde <b>/usage</b> na consola ([axuda oficial](https://code.claude.com/docs/en/costs)).
- **ChatGPT (Codex)**: con <b>/status</b> na consola ou no seu panel de uso ([axuda oficial](https://learn.chatgpt.com/docs/pricing)).
- **Antigravity**: en <b>Settings > Usage</b>, ou con <b>/usage</b> na consola ([axuda oficial](https://antigravity.google/docs/plans)).

Algúns plans permiten seguir pagando á parte cando se esgota o límite. Convén comprobar se esa opción está activada antes de deixar un axente só.

::: plegado Para saber máis: como non pagar a API sen querer {#api}
Se no ordenador hai configurada unha clave de API, a consola pode utilizala e cobrar á parte.

En Claude Code, a orde <b>/status</b> mostra con que se entrou, pero non abonda con que apareza a subscrición. Cando o axente traballa só, [usa sempre a clave se a atopa](https://code.claude.com/docs/en/authentication), aínda que antes se contestase que non se quería usar. Se <b>/status</b> mostra tamén unha clave, aínda que diga que non se utiliza, hai que quitala.

Pódeselle pedir á IA: «Comproba se hai algunha clave de API configurada neste ordenador ou na tarefa do axente. Non ma mostres. Se a hai, dime como quitala para que o axente funcione coa miña subscrición».

En Codex, [cunha clave tamén se paga segundo o uso](https://learn.chatgpt.com/docs/pricing), en lugar de gastar do límite de ChatGPT.
:::

## Revisar como van {#revision}

{{prompt:agente-revisar}}

No diario faise unha revisión semellante cada semana.
