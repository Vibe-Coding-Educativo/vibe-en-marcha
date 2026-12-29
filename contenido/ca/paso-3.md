paso: 3
titulo: L'aplicació, a l'ordinador
entrada: Per tenir les aplicacions a l'ordinador, millorar-les o crear-ne de noves. Cal instal·lar un programa, però no es fa servir el terminal.

## Treballar amb una carpeta

{{selector-escritorio}}

::: paso
### Preparar la carpeta

Es crea una carpeta nova, per exemple «la-meva-aplicacio», i s'hi copia l'aplicació que ja es té: el [fitxer HTML](ayuda:html) creat al xat o el contingut del ZIP descarregat del web. En aquesta [carpeta](ayuda:carpeta) no hi ha d'haver res més.
:::

::: paso
### Instal·lar el programa

Es descarrega de la seva pàgina oficial i s'instal·la com qualsevol altre. La primera vegada demana entrar amb el compte.

{{descargar}}

Hi ha més programes d'aquest tipus; aquests són tres dels més utilitzats.
:::

::: paso
### Obrir la carpeta

{{abrir-carpeta}}

{{captura:escritorio-proyecto.webp|Menú «No Project» d'Antigravity amb l'opció «New Project» assenyalada|A Antigravity, «New Project» és al menú «No Project», a sobre del quadre de text.}}

{{captura:escritorio-carpeta.webp|Finestra «Create Project» d'Antigravity amb el botó «Add Folder» assenyalat|Després, «Add Folder» permet triar la carpeta.}}
:::

::: paso
### Demanar idees abans de canviar res

Aquest prompt fa que la IA llegeixi l'aplicació, l'expliqui i proposi millores. A partir d'aquí es conversa: se'n tria una, es pregunta per què la proposa o se li explica una altra idea.

{{prompt:paso-3-continuar}}

El programa demana [permís](ayuda:permiso) abans d'executar res a l'ordinador; convé llegir què vol fer abans d'acceptar-ho.

{{captura:escritorio-propuestas.webp|Antigravity explica com està organitzada l'aplicació i proposa tres millores: un botó de pista, més equacions i veure les peces que es retiren|Resposta d'Antigravity a aquest prompt amb «La balança de les equacions». Proposa tres millores i espera que se'n triï una.}}

{{captura:escritorio-mejora.webp|L'aplicació de fraccions amb el botó Repasar mis 3 fallos en acabar la ronda|Una de les tres millores que va proposar Claude per a l'aplicació de fraccions: repassar només els exercicis fallats.}}
:::

::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Què fer ara

L'aplicació ja és a l'ordinador. Ara es pot [publicar](publicar.html), [crear-ne una altra de zero](#nueva) o, per deixar més feina en mans de la IA, [veure altres opcions](#siguiente).

::: plegado Crear una altra aplicació de zero {#nueva}
S'obre una carpeta nova i buida, i s'hi enganxa aquest prompt amb el tema i l'edat.

{{formulario:paso-4-crear}}
:::

::: plegado Treballar sense instal·lar el programa {#nube}
Amb un compte personal de Google, també gratuït, [Antigravity funciona al navegador](https://antigravity.google/docs/remote-agents/). La IA treballa en un ordinador de Google i continua encara que s'apagui el propi. S'hi poden pujar fitxers o connectar un repositori de [GitHub](github.html), que és la manera més clara de recuperar els canvis.

És per a majors de 18 anys, i els comptes de feina o de centre poden no tenir-ho. No s'hi han de pujar fitxers amb dades de l'alumnat.
:::

::: plegado Tornar a una versió anterior
Si s'ha demanat a la IA que guardi còpies, només cal dir-li: «torna a la versió anterior a l'últim canvi». Amb [GitHub](github.html), totes les versions queden guardades.
:::

::: plegado Veure el codi
No cal per crear aplicacions. Per veure'l i seguir cada canvi, es pot obrir la mateixa carpeta amb un editor com [Visual Studio Code](https://code.visualstudio.com/).
:::

::: plegado Si cal alguna cosa més {#siguiente}
Per a la majoria de les aplicacions, això és suficient, sense necessitat de passar [al terminal](paso-4.html). El terminal interessa a qui el prefereix, treballa en un servidor o vol que la IA treballi sense ningú al davant: es pot posar en marxa a una hora o des d'un altre programa, fer l'encàrrec i tancar-se. També convé conèixer-lo abans de [crear agents](paso-5.html).
:::
