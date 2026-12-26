paso: 5
titulo: Formar un equip
entrada: Quan amb un sol agent no n'hi ha prou, es reparteix la feina entre diversos agents. L'equip creix de mica en mica, a mesura que es veu què falta.

{{etapas}}

## Cada problema indica què cal afegir {#crecer}

Cada nit, una redacció d'agents escriu el [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html). Va començar amb set agents i, set setmanes després, en té 18. Aquests són alguns dels problemes que la van fer créixer:

- **Un dibuix va sortir amb taques negres i ningú no se l'havia mirat.** Es va afegir [un agent que revisa els dibuixos](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0005-revision-de-dibujos.md), a més d'un programa que comprova els colors i els rètols.
- **Ningú no vetllava pel compliment de les normes d'estil**, perquè qui revisava les dades ja tenia prou feina. Es va afegir [un corrector](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0083-revision-de-estilo-cada-noche-con-programa-y-con-corrector.md).
- **Una fallada podia deixar un dia sense diari.** Es van preparar [articles de reserva](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0021-ningun-dia-sin-numero.md).
- **Les incidències de matinada quedaven pendents fins que algú les resolia.** Es va afegir [un agent que les resol](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0087-un-agente-reparador-para-cualquier-fallo.md).

La regla serveix per a qualsevol feina: primer es detecta el problema i després es decideix si el pot resoldre un altre agent, un programa sense IA o un canvi en les instruccions.

Aquest és el recorregut que segueix avui un article:

{{info:equipo}}

Un altre exemple és [l'equip que manté al dia aquesta guia](creditos.html#mantenimiento).

## Començar per qui revisa {#dos}

La revisió la fa un altre agent, que torna a les fonts en comptes de refiar-se del que s'ha escrit.

{{formulario:agente-equipo}}

A la prova, la IA va marcar com a trencat un enllaç que funcionava. L'agent que revisava, sense saber-ho, va obrir la pàgina original i va trobar l'error.

## Què convé acordar amb la IA {#reparto}

- **Què es fa amb el que no supera la revisió.** Al diari, si una dada no es pot confirmar, es treu, i si un dibuix no s'entén, es retorna.
- **Quantes vegades es pot retornar una feina**, per evitar que entri en un bucle.
- **Quina part pot fer un programa sense IA.** Per comptar, prendre mesures, comprovar enllaços i publicar no cal cap agent.
- **Quin model fa servir cadascú.** Per mantenir aquesta guia al dia, un model lleuger filtra els canvis, un altre els corregeix i el més capaç els comprova.
- **Quant es pot gastar.** Cada agent que s'afegeix fa augmentar el consum: convé [mesurar-lo](agentes-cuidados.html#credito).
- **Què decideix sempre la persona**: què es publica i quins canvis es fan a les normes.

## Què fer ara

Un equip que treballa sol necessita una mica d'atenció. Aquí s'explica [com mantenir-lo en marxa](agentes-cuidados.html).
