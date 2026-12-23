paso: 5
titulo: Martxan mantentzea
entrada: Agenteek inor aurrean izan gabe lan egiten dutenean zer zaindu behar den: segurtasuna, hutsegiteak eta kontsumitzen duten kreditua.

{{etapas}}

## Bere kabuz lanean utzi aurretik {#antes}

{{prompt:agente-seguridad}}

Prompta probatzean, AAk erraz oharkabean gera daitekeen zerbaitez ohartarazi zuen: programak posta elektronikorako edo hodeirako sarbidea badu, agenteak ere badu. Behar ez dituen zerbitzuak deskonektatu edo erabiltzea debekatzen zaio.

Egunkarian eta gida honetan, agenteek edonork idatzitako testuak irakurtzen dituzte, eta testu horiek agindu ezkutuak izan ditzakete. Horregatik, [beren karpetan bakarrik idazten dute eta ezin dute argitaratu](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0002-agentes-sin-terminal.md): programa batek argitaratzen du, emaitza egiaztatu ondoren.

Ez zaio ikasleen daturik eman behar ezein agenteri, ezta argibideetan edo oharretan ere.

## Zerbaitek huts egiten duenean {#avisos}

Agenteak huts egin eta abisatzen ez badu, lanean ari dela eman dezake. Horregatik, komeni da beti emaitza bat uztea, berririk ez badago ere: egunen batean emaitzarik ez badago, zerbait gertatu da.

{{prompt:agente-fallo}}

Proba egiteko, programa nahita hondatu eta txostena ezabatu zen. AAk akatsa aurkitu eta konpondu zuen, egin gabe zegoen berrikuspena egin zuen, eta berriro gerta ez zedin zer egin jaso zuen ohar batean.

Beste batzuetan, arrazoia kanpokoa da: ordenagailua itzalita dago, aplikazioa itxita, saioa iraungita edo kreditua agortuta.

## Eskura dagoen kreditua kontrolatzea {#credito}

Agenteek eta AArekin egiten diren gainerako lanek erabilera-muga bera dute. Agente batek kreditua agortzen badu, besteak gelditu egiten dira, eta eskuz ere ezin da lanean jarraitu kreditua berritu arte. Bi muga egon ohi dira aldi berean: ordu batzuetakoa eta astekoa.

{{prompt:agente-credito}}

Esteken berrikuspenarekin probatzean, AAk ezin izan zuen saldoa ikusi, eta non begiratu azaldu zuen. Lan horrek krediturik gastatzen ez duela ere egiaztatu zuen: berak idatzitako programak egiten du, eta zalantzazko zerbait agertzen denean bakarrik behar da AA.

Egunkariko eta gida honetako agenteekin arau hauek betetzen dira:

- **Lehenik, egunero bere kabuz egiten den lanerako kreditua gordetzen da.** Gero dator ohiko erabilera, eta gastu handiko lanak soberan dagoenarekin egiten dira.
- **Asteko muga egunetan banatzen da**: zazpiren bat egun bakoitzerako. Egun horretarako aurreikusitakoa baino gehiago gastatu bada, lan luzeak itxaron egiten du.
- **Lan luzeei muga jartzen zaie** hasi aurretik. Mugara iristean, AAk non gelditu den jasotzen du, eta beste egun batean jarraitzen du.
- **Gastua neurtzen da**: kreditua lana egin aurretik eta ondoren begiratzen da, zenbat kontsumitu den jakiteko.
- **Lan errazak eredu arin batek egiten ditu**, eta arau finkoei jarraitzen dietenak, AArik gabeko programa batek.
- **Agenteak egitekorik dagoenean bakarrik lan egiten du.** Gida honetan, programa batek egunero egiaztatzen ditu datuak, eta daturen bat aldatu denean deitzen dio AAri.

Elkarrizketak ere badu eragina: oso luzea denean, erantzun bakoitza emateko aurreko guztia berriz irakurtzen da, eta gehiago kontsumitzen da.

Geratzen den kreditua honela begiratzen da:

- **Claude**: kontsolan <b>/usage</b> agindua erabiliz ([laguntza ofiziala](https://code.claude.com/docs/en/costs)).
- **ChatGPT (Codex)**: kontsolan <b>/status</b> erabiliz edo erabilera-panelean ([laguntza ofiziala](https://learn.chatgpt.com/docs/pricing)).
- **Antigravity**: <b>Settings > Usage</b> atalean edo kontsolan <b>/usage</b> erabiliz ([laguntza ofiziala](https://antigravity.google/docs/plans)).

Plan batzuek aukera ematen dute mugara iritsitakoan ordainpean jarraitzeko. Agente bat bere kabuz lanean utzi aurretik, komeni da aukera aktibatuta dagoen begiratzea.

## Nola ari diren berrikustea {#revision}

{{prompt:agente-revisar}}

Egunkarian antzeko berrikuspena egiten da astero.
