paso: 0
titulo: Avaluar i declarar
entrada: Dues comprovacions abans de compartir una aplicació: si és adequada per a l'aula i quant hi ha intervingut la IA.

## Avaluar l'aplicació amb la VCER {#vcer}

L'avaluació VCER (vibe coding educatiu responsable) revisa deu aspectes: contingut, dades personals, funcionament, dependències, accessibilitat, material aliè, registre de decisions, declaració de l'ús d'IA, llicència i reutilització. La fa una IA i triga uns minuts.

::: paso
### Obrir una conversa nova

És preferible utilitzar una IA diferent de la que va crear l'aplicació, o almenys una conversa nova. Així no dona per bo el seu propi treball.
:::

::: paso
### Adjuntar l'aplicació i les instruccions

S'adjunten el [fitxer HTML](ayuda:html) de l'aplicació i el [fitxer d'avaluació]({{vcer-md}}). A l'aplicació d'escriptori o a la consola només cal obrir la carpeta del projecte.

{{prompt:evaluar}}

{{captura:vcer-adjuntar.webp|Quadre de ChatGPT amb els dos fitxers adjunts i el prompt d'avaluació|Els dos fitxers i el prompt a ChatGPT, abans d'enviar-lo.}}
:::

::: paso
### Llegir el resultat

| Resultat | Què vol dir |
|---|---|
| **Recomanable** | Compleix l'essencial i es pot utilitzar o publicar |
| **Millorable** | Té errors que convé corregir abans |
| **No recomanable** | Hi ha errors evidents en el contingut o envia dades de l'alumnat fora del centre |

L'informe acaba amb les tres millores que farien pujar més la puntuació. Convé comentar-les amb la IA que va crear l'aplicació, decidir quines interessen, aplicar-les d'una en una i tornar a avaluar.

{{captura:vcer-informe.webp|Informe amb el resultat Recomendable, 15 punts de 20 i la puntuació de cada aspecte|Començament de l'informe de ChatGPT sobre «La balanza de las ecuaciones».}}
:::

::: plegado Un exemple real {#ejemplo}
{{incluir:comun-vcer}}
:::

::: plegado Fins on arriba l'avaluació
La IA pot passar per alt errors o assenyalar-ne alguns que no ho són. El contingut l'ha de revisar una persona que conegui la matèria. La rúbrica completa i la seva explicació són a la [pàgina de l'avaluació VCER]({{vcer}}).
:::

## Declarar l'ús d'IA amb el MIAE {#miae}

El MIAE (Marc per a la integració de la IA generativa en les tasques educatives) distingeix sis nivells, segons el que aporta la IA i el paper de la persona. Serveix per explicar amb claredat com s'ha fet l'aplicació.

{{niveles}}

En vibe coding, el codi el sol escriure la IA. Per això convé mirar el procés complet:

- **Nivell 5**: s'ha donat un prompt, s'ha revisat el resultat i s'ha utilitzat gairebé tal qual.
- **Nivell 4**: l'aplicació s'ha construït en un diàleg, amb decisions, proves i canvis en els dos sentits.

Si les parts s'han fet de manera diferent, es declara cadascuna: per exemple, «preguntes sense IA, nivell 0; codi, nivell 5».

{{declaracion}}

El text s'afegeix al peu de l'aplicació o al lloc on es comparteix. La descripció completa, amb exemples, és a la [web del MIAE]({{miae}}).

## Què fer ara

Amb l'aplicació avaluada i l'ús d'IA declarat, ja es pot [publicar](publicar.html).
