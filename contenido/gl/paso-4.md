paso: 4
titulo: A IA traballa no ordenador
entrada: Para quen prefire traballar co terminal e pode instalar programas no seu ordenador. A primeira vez é máis doado comezar polo [paso 1](paso-1.html).

## Crear unha aplicación desde a consola

A [consola](ayuda:consola) é un programa no que se lle escribe á IA igual ca nun chat. A diferenza é que crea os ficheiros, proba a aplicación e corrixe os seus erros.

As aplicacións de escritorio do [paso 3](paso-3.html) tamén poden crear, probar, corrixir e publicar. Se xa se utiliza unha, non fai falta instalar a consola: abonda con abrir un cartafol novo e pegar [o prompt desta páxina](#pedir).

A diferenza fundamental entre ambas é a autonomía. Unha aplicación de escritorio hai que abrila e encargarlle o traballo, e as súas tarefas programadas adoitan necesitar que siga aberta. A consola pode poñela en marcha o propio ordenador a unha hora, ou outro programa cando faga falta: recibe o encargo, faino e péchase. Só fai falta que o ordenador estea aceso e que se lle desen antes os permisos. Así traballan os [axentes](paso-5.html).

{{selectores}}

::: paso
### Abrir a terminal

{{terminal}}

A [terminal](ayuda:terminal) é unha xanela na que se escriben ordes. Aquí só hai que pegar dúas.
:::

::: paso
### Instalar a consola

Pégase esta orde e prémese Intro.

{{instalar}}

{{captura:consola-instalar.webp|Terminal coa orde de instalación de Antigravity xa pegada|A orde de Antigravity pegada na terminal de Linux, antes de premer Intro. Cada consola e cada sistema teñen a súa.}}
:::

::: paso
### Abrila nun cartafol novo

Péchase a terminal, ábrese outra e pégase esta orde, que crea o [cartafol do proxecto](ayuda:carpeta) e pon en marcha a consola.

{{arrancar}}

A primeira vez ábrese o navegador para entrar coa conta. Despois, a consola pregunta se se confía no cartafol: como é novo e está baleiro, acéptase.

{{aviso}}

{{captura:consola-condiciones.webp|Pantalla de condicións de Antigravity coa caixa de uso de datos marcada|Antigravity, a primeira vez: a caixa marcada autoriza o uso dos datos.}}

{{captura:consola-confianza.webp|Antigravity pregunta se se confía no cartafol mi-primera-app|Antigravity pide permiso para traballar no cartafol.}}
:::

::: paso {#pedir}
### Pedir a aplicación

Indícanse o tema e a idade, cópiase o prompt e pégase na consola. Tamén se lle pode contar a idea e falala antes de que cree nada.

{{formulario:paso-4-crear}}

A consola pode pedir [permiso](ayuda:permiso) antes de executar algo. Ao rematar, abre a aplicación no navegador.

{{captura:consola-trabajando.webp|Antigravity mostra as catro tarefas nas que dividiu o traballo|Antigravity divide o traballo en tarefas: preparar, crear, probar e corrixir.}}

{{captura:consola-resultado.webp|Aplicación de fraccións equivalentes creada desde a consola|Aplicación xerada con Antigravity a partir dese prompt.}}
:::

::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Que facer agora

A aplicación xa está no ordenador. Agora pódese [publicar](publicar.html), [pechar e seguir outro día](#volver) ou [crear un axente que traballe só](paso-5.html).

::: plegado Volver abrir o proxecto outro día {#volver}
Ábrese a terminal e pégase esta orde. A consola atopa os ficheiros onde se deixaron.

{{volver}}
:::

::: plegado Se a instalación dá un erro
Cópiase a mensaxe completa da terminal e pégase en calquera chatbot, indicando o sistema operativo. Se a terminal non recoñece a orde da consola, adoita abondar con pechar todas as terminais e abrir unha nova.
:::
