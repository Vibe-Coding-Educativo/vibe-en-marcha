paso: 4
titulo: AI works on the computer
entrada: For anyone who prefers working with the terminal and can install programs on their computer. For a first attempt, it is easier to start at [step 1](paso-1.html).

## Create an app from the console

The [console](ayuda:consola) is a program for sending prompts to the AI just as in a chat. The difference is that the AI creates the files, tests the app and fixes its own bugs.

The desktop apps in [step 3](paso-3.html) can also create, test, fix and publish. If one is already in use, there is no need to install the console: just open a new folder and paste [the prompt on this page](#pedir).

The key difference between the two is autonomy. A desktop app has to be opened and given the job, and its scheduled tasks usually need it to stay open. The console can be started by the computer itself at a set time, or by another program when needed: it receives the job, does it and closes. The computer just has to be on, and the permissions granted beforehand. This is how [agents](paso-5.html) work.

{{selectores}}

::: paso
### Open the terminal

{{terminal}}

The [terminal](ayuda:terminal) is a window where commands are typed. Only two need to be pasted here.
:::

::: paso
### Install the console

The command is pasted into the terminal and run by pressing Enter.

{{instalar}}

{{captura:consola-instalar.webp|Terminal with the Antigravity installation command already pasted|The Antigravity command pasted into the Linux terminal, before pressing Enter. Each console and each system has its own.}}
:::

::: paso
### Open it in a new folder

This command is pasted into a new terminal window after closing the previous one. It creates the [project folder](ayuda:carpeta) and launches the console.

{{arrancar}}

The first time it runs, the browser opens for sign-in. Next, the console asks whether to trust the folder. As the folder is new and empty, permission can be granted.

{{aviso}}

{{captura:consola-condiciones.webp|Antigravity terms screen with the data-use box ticked|Antigravity, the first time: the ticked box authorises data use.}}

{{captura:consola-confianza.webp|Antigravity asks whether to trust the folder mi-primera-app|Antigravity asks for permission to work in the folder.}}
:::

::: paso {#pedir}
### Ask for the app

Once the topic and age have been entered, the prompt is copied and pasted into the console. The idea can also be explained and discussed before anything is created.

{{formulario:paso-4-crear}}

The console may ask for [permission](ayuda:permiso) before running a command. When finished, it opens the app in the browser.

{{captura:consola-trabajando.webp|Antigravity shows the four tasks it has split the work into|Antigravity breaks the work into tasks: prepare, create, test and fix.}}

{{captura:consola-resultado.webp|Equivalent fractions app created from the console|App generated with Antigravity from that prompt.}}
:::

::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## What to do next

The app is now on the computer. It can be [published](publicar.html) or [closed and resumed another day](#volver). Another option is to [create an agent that works on its own](paso-5.html).

::: plegado Reopen the project another day {#volver}
This command is pasted into the terminal. The console finds the files where they were left.

{{volver}}
:::

::: plegado If installation fails
The entire terminal message can be copied into any chatbot, along with the name of the operating system. If the terminal does not recognise the console command, closing all terminal windows and opening a new one is usually enough.
:::
