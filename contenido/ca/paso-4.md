paso: 4
titulo: La IA treballa a l'ordinador
entrada: Per a qui prefereix treballar amb el terminal i pot instal·lar programes al seu ordinador. La primera vegada és més fàcil començar pel [pas 1](paso-1.html).

## Crear una aplicació des de la consola

La [consola](ayuda:consola) és un programa on s'escriu a la IA igual que en un xat. La diferència és que crea els fitxers, prova l'aplicació i corregeix els seus errors.

Les aplicacions d'escriptori del [pas 3](paso-3.html) també poden crear, provar, corregir i publicar. Si ja se n'utilitza una, no cal instal·lar la consola: n'hi ha prou d'obrir una carpeta nova i enganxar [el prompt d'aquesta pàgina](#pedir).

La diferència fonamental entre totes dues és l'autonomia. Una aplicació d'escriptori s'ha d'obrir i se li ha d'encarregar la feina, i les seves tasques programades solen necessitar que continuï oberta. La consola la pot posar en marxa el mateix ordinador a una hora, o un altre programa quan calgui: rep l'encàrrec, el fa i es tanca. Només cal que l'ordinador estigui encès i que se li hagin donat abans els permisos. Així treballen els [agents](paso-5.html).

{{selectores}}

::: paso
### Obrir el terminal

{{terminal}}

El [terminal](ayuda:terminal) és una finestra on s'escriuen ordres. Aquí només cal enganxar-ne dues.
:::

::: paso
### Instal·lar la consola

S'enganxa aquesta ordre i es prem Intro.

{{instalar}}

{{captura:consola-instalar.webp|Terminal amb l'ordre d'instal·lació d'Antigravity ja enganxada|L'ordre d'Antigravity enganxada al terminal de Linux, abans de prémer Retorn. Cada consola i cada sistema tenen la seva.}}
:::

::: paso
### Obrir-la en una carpeta nova

Es tanca el terminal, se n'obre un altre i s'enganxa aquesta ordre, que crea la [carpeta del projecte](ayuda:carpeta) i posa en marxa la consola.

{{arrancar}}

La primera vegada s'obre el navegador per entrar amb el compte. Després, la consola pregunta si es confia en la carpeta: com que és nova i està buida, s'accepta.

{{aviso}}

{{captura:consola-condiciones.webp|Pantalla de condicions d'Antigravity amb la casella d'ús de dades marcada|Antigravity, la primera vegada: la casella marcada autoritza l'ús de les dades.}}

{{captura:consola-confianza.webp|Antigravity pregunta si es confia en la carpeta mi-primera-app|Antigravity demana permís per treballar a la carpeta.}}
:::

::: paso {#pedir}
### Demanar l'aplicació

S'indiquen el tema i l'edat, es copia el prompt i s'enganxa a la consola. També se li pot explicar la idea i parlar-ne abans que creï res.

{{formulario:paso-4-crear}}

La consola pot demanar [permís](ayuda:permiso) abans d'executar alguna acció. En acabar, obre l'aplicació al navegador.

{{captura:consola-trabajando.webp|Antigravity mostra les quatre tasques en què ha dividit la feina|Antigravity divideix la feina en tasques: preparar, crear, provar i corregir.}}

{{captura:consola-resultado.webp|Aplicació de fraccions equivalents creada des de la consola|Aplicació generada amb Antigravity a partir d'aquest prompt.}}
:::

::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Què fer ara

L'aplicació ja és a l'ordinador. Ara es pot [publicar](publicar.html), [tancar i seguir un altre dia](#volver) o [crear un agent que treballi sol](paso-5.html).

::: plegado Tornar a obrir el projecte un altre dia {#volver}
S'obre el terminal i s'enganxa aquesta ordre. La consola troba els fitxers allà on es van deixar.

{{volver}}
:::

::: plegado Si la instal·lació dona un error
Es copia el missatge complet del terminal i s'enganxa en qualsevol xatbot, indicant el sistema operatiu. Si el terminal no reconeix l'ordre de la consola, normalment n'hi ha prou de tancar tots els terminals i obrir-ne un de nou.
:::
