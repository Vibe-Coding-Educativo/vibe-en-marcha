paso: 5
titulo: La IA treballa sola
entrada: Per a persones que ja treballen amb el [terminal](paso-4.html). Crear agents és la tècnica més avançada del vibe coding i es fa parlant amb la IA, com tota la resta.

Un agent senzill també es pot crear amb el [programa de l'ordinador](paso-3.html), però en general només treballa mentre l'aplicació és oberta. Per a un equip que funcioni sempre sol és més adequat el terminal: es posa en marxa quan toca, fa la feina i es tanca.

## Encomanar una feina que es faci sola

No cal saber com es munta un [agent](ayuda:agente), ni tan sols demanar-lo amb aquest nom. S'explica què es vol aconseguir i la IA proposa com fer-ho i ho prepara.

{{info:conversacion}}

Els prompts d'aquesta pàgina són exemples del que es pot dir, no fórmules. S'han provat l'un darrere l'altre, en una mateixa conversa amb Codex, amb dos materials que contenien dos enllaços trencats posats expressament.

::: paso {#pedir}
### Explicar què es vol aconseguir

S'escriu en una conversa nova. Si el programa demana una carpeta, es tria la que conté els materials.

{{formulario:agente-crear}}

A la prova, la IA va respondre amb una proposta breu, tres preguntes i l'avís que l'ordinador havia d'estar encès. És el moment de plantejar els dubtes i de canviar el que no convenci.
:::

::: paso
### Demanar una prova

Quan la proposta convenç, la IA fa la feina una vegada.

{{prompt:agente-prueba}}

A la prova va crear pel seu compte una carpeta amb un programa, les instruccions i un informe, i va trobar els dos enllaços trencats.
:::

::: paso {#corregir}
### Dir què no va bé i per què

{{formulario:agente-corregir}}

La IA va posar els enllaços trencats al principi, va resumir la resta en una línia i va anotar aquest criteri per als informes següents. Es repeteix fins que el resultat es pugui fer servir.

{{captura:agente-informe.webp|Informe breu: primer hi ha els dos enllaços trencats, amb el material on es troba cadascun, i al final hi ha el recompte|L'informe de la prova, un cop corregit.}}
:::

::: paso {#programar}
### Deixar que funcioni sol

L'horari es posa al final, quan la feina ja surt bé.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

L'ordinador ha d'estar encès a aquella hora. Les consoles no sempre permeten programar tasques; en aquest cas, la IA pot fer servir el sistema de programació de tasques del sistema operatiu.
:::

## Què ha creat la IA {#dentro}

Segons la feina, la IA prepara totes aquestes peces o només algunes. No cal tocar-les, però convé saber que hi són.

{{info:agente}}

Sempre se li pot preguntar:

{{prompt:agente-quien}}

## Regles per a qualsevol feina {#reglas}

- **Explicar quin resultat es vol obtenir** i deixar que la IA proposi com aconseguir-lo.
- **Parlar abans de fer res.** Una proposta es pot canviar amb un missatge.
- **Veure una prova abans de donar-hi el vistiplau.**
- **Explicar el motiu de cada correcció** perquè serveixi també la pròxima vegada.
- **Automatitzar només el que ja surt bé.**
- **Partir del que ja s'ha fet.** [Les feines anteriors són el model](agentes-memoria.html#modelo) de les noves.
- **Afegir agents quan alguna cosa falla**, no abans. [Cada problema indica què falta](agentes-equipo.html#crecer).
- **Controlar el crèdit.** Un agent pot [gastar el que necessiten els altres](agentes-cuidados.html#credito).
- **Decidir sempre** què es publica, què s'esborra i quines dades es fan servir.

## Feines que ja es fan així {#ideas}

Totes es fan avui al [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html) o en aquesta guia, amb agents o amb programes que ha escrit la IA:

- **Revisar els enllaços** del que s'ha publicat i avisar dels que ja no funcionen.
- **Comprovar que les dades continuen sent certes** consultant la pàgina oficial de cadascuna.
- **Llegir cada document nou** d'una biblioteca i explicar en un article què conté.
- **Traduir** a altres llengües el que es publica.
- **Provar els prompts** d'aquesta guia un cop al mes i comprovar que les aplicacions que en surten funcionen.

Corregir o qualificar l'alumnat en queda fora: caldria donar-ne les dades a l'agent i la decisió correspon a la persona.

## Què fer ara

La feina ja es fa sola. El pas següent és [fer que l'agent aprengui del que ja ha fet](agentes-memoria.html).

::: plegado Quina diferència hi ha entre un xatbot, un bot i un agent
Un xatbot respon quan se li escriu. Un bot és un programa que respon en un altre servei, com Telegram, i pot incorporar IA o no. Un agent rep un objectiu, decideix els passos, fa servir fitxers i programes i comprova què ha fet. El programa de l'ordinador o la consola ja són un agent d'ús general; aquí se li encomana una feina concreta.
:::
