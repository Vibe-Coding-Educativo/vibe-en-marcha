paso: 5
titulo: Formar un equip
entrada: Diversos agents, cadascun amb el seu ofici, resolen millor una feina llarga que un de sol. Convé tenir abans [un agent que funcioni](paso-5.html).

{{etapas}}

## Començar per dos: un fa la feina i l'altre la revisa {#dos}

Qui ha fet una feina tendeix a donar-la per bona, i a la IA li passa el mateix. Un segon agent, que no sap com s'ha fet, pot detectar errors que al primer li passen per alt.

{{prompt:agente-equipo}}

L'error introduït expressament és important: si l'agent revisor no troba mai res, pot ser que no estigui revisant la feina.

## Com es reparteix la feina {#reparto}

- **Un ofici per agent.** Si calen dues frases per explicar què fa, probablement calen dos agents.
- **Es passen fitxers.** Cadascun deixa el resultat a la carpeta i el següent el llegeix. No cal compartir les converses.
- **Cadascú revisa la feina d'un altre.** Qui revisa torna a les fonts i assenyala els errors; qui ha fet la feina els corregeix.
- **Un màxim de rondes.** Sense aquest límit, poden passar hores discutint un detall.
- **Un model adequat a cada tasca.** Els ràpids serveixen per ordenar i classificar; els més capaços, per escriure i revisar.
- **La IA, només quan cal.** Comptar, copiar o comprovar una data ho fa millor un programa, que la mateixa IA pot escriure.
- **La persona decideix** què es publica i quins canvis es fan a les normes.

## Un equip complet: la redacció d'un diari {#diario}

Cada nit, una redacció de 18 agents escriu el [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html). Cadascun té el seu ofici i cap no revisa la seva pròpia feina. Aquest és el recorregut d'un article:

{{info:equipo}}

Tres decisions d'aquest equip poden servir a qualsevol altre:

- **Si alguna cosa no supera la revisió, queda fora** i la resta es publica igualment.
- **Hi ha feina feta per endavant** per al dia que tot falli.
- **Una persona supervisa el que es publica i se'n fa responsable.**

## Dissenyar un equip propi {#propio}

Aquest prompt demana el pla abans de crear res. Se sol començar amb dos o tres agents i afegir-ne un altre només quan es veu què falta.

{{formulario:agente-plan}}

## Què fer ara

Un equip que treballa sol necessita una mica d'atenció. Aquí s'explica [com mantenir-lo en marxa](agentes-cuidados.html).
