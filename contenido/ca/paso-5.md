paso: 5
titulo: La IA treballa sola
entrada: Per a persones que ja utilitzen un programa del [pas 3](paso-3.html) o una consola del [pas 4](paso-4.html). Crear agents és la tècnica més avançada del vibe coding i es demana a la IA igual que la resta.

{{etapas}}

## Crear el primer agent

Fins aquí, la IA fa una tasca quan se li demana. Un [agent](ayuda:agente) té una feina encomanada: la comença a l'hora prevista, comprova què ha fet i en deixa el resultat. Funciona al mateix ordinador, sense servidor ni claus.

{{info:agente}}

::: paso
### Triar una feina que es repeteixi

La primera ha de ser petita i fàcil de comprovar. No ha de fer servir dades de l'alumnat. A [Idees d'agents](#ideas) n'hi ha més.
:::

::: paso
### Obrir una carpeta nova

Es crea una carpeta per a l'agent, per exemple «el-meu-agent», i s'hi copien els fitxers amb què treballarà. Després s'obre amb el programa d'escriptori o amb la consola.
:::

::: paso {#pedir}
### Demanar l'agent

{{formulario:agente-crear}}

La IA pregunta què li falta saber. Amb les respostes, escriu les instruccions de l'agent i fa una primera prova.

{{captura:agente-informe.webp|Informe de l'agent que indica dos enllaços que no funcionen, en quin material es troba cadascun i què cal fer|Informe real d'un agent creat amb aquest prompt a Codex. Va trobar els dos enllaços trencats que s'hi havien posat per provar-lo.}}
:::

::: paso
### Comprovar el resultat

Es compara amb el que s'hauria fet a mà. Si hi ha res que no va bé, se li explica i se li demana que ho corregeixi també a les seves instruccions perquè no torni a passar.
:::

::: paso {#programar}
### Posar-li un horari

Quan el resultat és bo dues o tres vegades seguides, ja pot començar sol.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

L'ordinador ha d'estar encès a aquella hora. Les consoles no sempre permeten programar tasques; en aquest cas, la IA fa servir el sistema de programació de tasques del sistema operatiu.
:::

## Què fer ara

L'agent ja treballa sol. El pas següent és [donar-li memòria](agentes-memoria.html) perquè aprengui de les correccions i, després, [formar un equip](agentes-equipo.html).

## Idees d'agents {#ideas}

- **Revisar enllaços**: obre els enllaços dels materials i avisa de quins ja no funcionen.
- **Provar aplicacions publicades**: les fa servir com ho faria l'alumnat i descriu els errors.
- **Preparar una activitat cada setmana**: la crea a partir de la programació i la deixa a punt per revisar.
- **Seguir les novetats d'una matèria**: les busca a les pàgines que se li indiquen i en fa un resum amb l'enllaç corresponent.
- **Mantenir una col·lecció**: ordena els recursos d'una carpeta i proposa què cal actualitzar.

L'agent pot preparar la feina, però no ha de corregir ni qualificar l'alumnat: caldria donar-li'n les dades i és una decisió de la persona.

::: plegado Quina diferència hi ha entre un xatbot, un bot i un agent
Un xatbot respon quan se li escriu. Un bot és un programa que respon en un altre servei, com Telegram, i pot incorporar IA o no. Un agent rep un objectiu, decideix els passos, fa servir fitxers i programes i comprova què ha fet. El programa del pas 3 o 4 ja és un agent d'ús general; aquí se li assigna un ofici concret.
:::
