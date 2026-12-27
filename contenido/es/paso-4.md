paso: 4
titulo: La IA trabaja en el ordenador
entrada: Para quien prefiere trabajar con la terminal y puede instalar programas en su ordenador. La primera vez es más fácil empezar por el [paso 1](paso-1.html).

## Crear una aplicación desde la consola

La [consola](ayuda:consola) es un programa en el que se le escribe a la IA igual que en un chat. La diferencia es que crea los archivos, prueba la aplicación y corrige sus errores.

Las aplicaciones de escritorio del [paso 3](paso-3.html) también pueden crear, probar, corregir y publicar. Si ya se utiliza una, no hace falta instalar la consola: basta con abrir una carpeta nueva y pegar [el prompt de esta página](#pedir).

La diferencia fundamental entre ambas es la autonomía. Una aplicación de escritorio hay que abrirla y encargarle el trabajo, y sus tareas programadas suelen necesitar que siga abierta. La consola puede ponerla en marcha el propio ordenador a una hora, u otro programa cuando haga falta: recibe el encargo, lo hace y se cierra. Solo hace falta que el ordenador esté encendido y que se le hayan dado antes los permisos. Así trabajan los [agentes](paso-5.html).

{{selectores}}

::: paso
### Abrir la terminal

{{terminal}}

La [terminal](ayuda:terminal) es una ventana en la que se escriben órdenes. Aquí solo hay que pegar dos.
:::

::: paso
### Instalar la consola

Se pega esta orden y se pulsa Intro.

{{instalar}}

{{captura:consola-instalar.webp|Terminal con la orden de instalación de Antigravity ya pegada|La orden de Antigravity pegada en la terminal de Linux, antes de pulsar Intro. Cada consola y cada sistema tienen la suya.}}
:::

::: paso
### Abrirla en una carpeta nueva

Se cierra la terminal, se abre otra y se pega esta orden, que crea la [carpeta del proyecto](ayuda:carpeta) y pone en marcha la consola.

{{arrancar}}

La primera vez se abre el navegador para entrar con la cuenta. Después, la consola pregunta si se confía en la carpeta: como es nueva y está vacía, se acepta.

{{aviso}}

{{captura:consola-condiciones.webp|Pantalla de condiciones de Antigravity con la casilla de uso de datos marcada|Antigravity, la primera vez: la casilla marcada autoriza el uso de los datos.}}

{{captura:consola-confianza.webp|Antigravity pregunta si se confía en la carpeta mi-primera-app|Antigravity pide permiso para trabajar en la carpeta.}}
:::

::: paso {#pedir}
### Pedir la aplicación

Se indican el tema y la edad, se copia el prompt y se pega en la consola. También se le puede contar la idea y hablarla antes de que cree nada.

{{formulario:paso-4-crear}}

La consola puede pedir [permiso](ayuda:permiso) antes de ejecutar algo. Al terminar, abre la aplicación en el navegador.

{{captura:consola-trabajando.webp|Antigravity muestra las cuatro tareas en las que ha dividido el trabajo|Antigravity divide el trabajo en tareas: preparar, crear, probar y corregir.}}

{{captura:consola-resultado.webp|Aplicación de fracciones equivalentes creada desde la consola|Aplicación generada con Antigravity a partir de ese prompt.}}
:::

::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Qué hacer ahora

La aplicación ya está en el ordenador. Ahora se puede [publicar](publicar.html), [cerrar y seguir otro día](#volver) o [crear un agente que trabaje solo](paso-5.html).

::: plegado Volver a abrir el proyecto otro día {#volver}
Se abre la terminal y se pega esta orden. La consola encuentra los archivos donde se dejaron.

{{volver}}
:::

::: plegado Si la instalación da un error
Se copia el mensaje completo de la terminal y se pega en cualquier chatbot, indicando el sistema operativo. Si la terminal no reconoce la orden de la consola, suele bastar con cerrar todas las terminales y abrir una nueva.
:::
