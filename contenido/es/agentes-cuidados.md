paso: 5
titulo: Mantenerlos en marcha
entrada: Qué hay que vigilar cuando los agentes trabajan sin nadie delante: la seguridad, los fallos y el crédito que gastan.

## Antes de dejarlos solos {#antes}

**Dejar que un agente use los archivos tiene un riesgo para la privacidad.** Lo que lee se envía casi siempre a la empresa que ofrece la IA. Además, elegir una carpeta no lo encierra en ella: según el programa y los [permisos](ayuda:permiso) que se le hayan dado, puede leer otros archivos del ordenador sin preguntar. Para reducir el riesgo:

- Se crea una carpeta solo para el agente, con copias de lo que necesita, y se elige esa al empezar la conversación.
- No se le dan datos del alumnado, ni en esa carpeta ni en las instrucciones ni en las notas.
- Si en el ordenador hay documentos con esos datos, conviene usar el agente en otro que no los tenga, o consultarlo antes con el centro.

Después, en la conversación donde se ha creado el agente, se le pide a la IA que revise lo demás:

{{prompt:agente-seguridad}}

Al probar este prompt, la IA avisó de algo fácil de pasar por alto: si el programa está conectado al correo o a la nube, el agente también. Lo que no necesite, se desconecta o se le prohíbe.

En el diario y en esta guía, los agentes leen textos que ha escrito cualquiera, y podrían esconder órdenes. Por eso [escriben solo en su carpeta y no pueden publicar](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0002-agentes-sin-terminal.md): de eso se encarga un programa, después de comprobar el resultado.

::: plegado Para saber más: hasta dónde puede leer un agente {#leer}
Por ejemplo, en el modo «Auto», en el que trabaja sin pedir permiso a cada paso, Claude Code [puede leer sin preguntar archivos del ordenador que están fuera de la carpeta elegida](https://code.claude.com/docs/en/permission-modes), si no se cambia su configuración.

Para bloquearlo, con la carpeta del agente abierta, se le dice: «Configúrate para no poder leer archivos de fuera de esta carpeta». Para comprobarlo, en una conversación nueva se le pide que lea un documento sin importancia de otra carpeta. Si lo lee, no está bloqueado.

[Ese bloqueo no lo cubre todo](https://code.claude.com/docs/en/permissions): las órdenes de la terminal y los servicios conectados van aparte. Pedirle solo en las instrucciones que no salga de la carpeta ayuda, pero no se lo impide. Lo más seguro es que esos archivos no estén en el ordenador.
:::

## Cuando algo falla {#avisos}

Un agente que falla sin decir nada parece que funciona. Por eso conviene que deje siempre un resultado, aunque no haya novedades: si un día no está, algo ha pasado.

{{prompt:agente-fallo}}

Para probarlo se estropeó el programa a propósito y se borró el informe. La IA encontró el fallo, lo arregló, hizo la revisión que faltaba y apuntó cómo evitar que se repitiera.

Otras veces la causa está fuera: el ordenador apagado, la aplicación cerrada, la sesión caducada o el crédito agotado.

## Controlar el crédito disponible {#credito}

**Los agentes no se pagan aparte.** En [Claude](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan), ChatGPT (Codex) y Antigravity gastan del límite de la suscripción, también cuando trabajan solos. No hace falta la API (interfaz de programación de aplicaciones), una conexión para programas que funciona con una clave y se cobra según el uso. Para asegurarse, se le puede decir a la IA: «Comprueba que el agente funciona con mi suscripción y no con una clave de API. Si no es así, dime cómo cambiarlo».

El límite es el mismo para todo el trabajo con la IA. Si un agente lo agota, se paran los demás y tampoco se puede seguir a mano hasta que se renueva. Suele haber dos límites a la vez: uno de unas horas y otro semanal.

{{prompt:agente-credito}}

Al probarlo con la revisión de enlaces, la IA no pudo ver el saldo y explicó dónde mirarlo. También comprobó que ese trabajo no gasta crédito: lo hace el programa que ella misma había escrito, y solo hace falta la IA si aparece algo dudoso.

Estas son las reglas que se siguen con los agentes del diario y de esta guía:

- **Primero se reserva lo que trabaja solo cada día.** Después va el uso normal, y lo que gasta mucho se hace con lo que sobra.
- **El límite semanal se reparte entre los días**: una séptima parte para cada uno. Si se va por delante, el trabajo largo espera.
- **Un trabajo largo tiene un tope**, decidido antes de empezar. Al llegar a él, la IA apunta por dónde va y sigue otro día.
- **Se mide**: se mira el crédito antes y después de una ejecución, y así se sabe cuánto cuesta.
- **Lo sencillo lo hace un modelo ligero**, y lo que sigue reglas fijas, un programa sin IA.
- **El agente solo trabaja si hay algo que hacer.** En esta guía, un programa vigila los datos cada día y la IA solo los corrige si alguno ha cambiado.

También influye la conversación: cuando es muy larga, cada respuesta vuelve a leer todo lo anterior y gasta más.

El crédito que queda se consulta así:

- **Claude**: con la orden <b>/usage</b> en la consola ([ayuda oficial](https://code.claude.com/docs/en/costs)).
- **ChatGPT (Codex)**: con <b>/status</b> en la consola o en su panel de uso ([ayuda oficial](https://learn.chatgpt.com/docs/pricing)).
- **Antigravity**: en <b>Settings > Usage</b>, o con <b>/usage</b> en la consola ([ayuda oficial](https://antigravity.google/docs/plans)).

Algunos planes permiten seguir pagando aparte cuando se agota el límite. Conviene comprobar si esa opción está activada antes de dejar un agente solo.

::: plegado Para saber más: cómo no pagar la API sin querer {#api}
Si en el ordenador hay configurada una clave de API, la consola puede utilizarla y cobrar aparte.

En Claude Code, la orden <b>/status</b> muestra con qué se ha entrado, pero no basta con que aparezca la suscripción. Cuando el agente trabaja solo, [usa siempre la clave si la encuentra](https://code.claude.com/docs/en/authentication), aunque antes se haya contestado que no se quería usar. Si <b>/status</b> muestra también una clave, aunque diga que no se utiliza, hay que quitarla.

Se le puede pedir a la IA: «Comprueba si hay alguna clave de API configurada en este ordenador o en la tarea del agente. No me la enseñes. Si la hay, dime cómo quitarla para que el agente funcione con mi suscripción».

En Codex, [con una clave también se paga según el uso](https://learn.chatgpt.com/docs/pricing), en lugar de gastar del límite de ChatGPT.
:::

## Revisar cómo van {#revision}

{{prompt:agente-revisar}}

Al diario se le hace una revisión parecida cada semana.
