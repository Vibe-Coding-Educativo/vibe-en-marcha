paso: 5
titulo: Martxan mantentzea
entrada: Agenteek inor aurrean izan gabe lan egiten dutenean zer zaindu behar den: segurtasuna, hutsegiteak eta kontsumitzen duten kreditua.

## Bere kabuz lanean utzi aurretik {#antes}

**Agente bati fitxategiak erabiltzen uzteak arriskua dakar pribatutasunerako.** Agenteak irakurtzen duena AA eskaintzen duen enpresari bidaltzen zaio ia beti. Gainera, karpeta bat aukeratzeak ez du agentea haren barruan ixten: programaren eta eman zaizkion [baimenen](ayuda:permiso) arabera, ordenagailuko beste fitxategi batzuk irakur ditzake galdetu gabe. Arriskua murrizteko:

- Agentearentzat bakarrik den karpeta bat sortzen da, behar dituen fitxategien kopiekin, eta karpeta hori aukeratzen da elkarrizketa hastean.
- Ez zaio ikasleen daturik ematen, ez karpeta horretan, ez argibideetan, ez oharretan.
- Ordenagailuan ikasleen datuak dituzten dokumentuak badaude, komeni da agentea halako daturik ez duen beste ordenagailu batean erabiltzea, edo aurretik ikastetxean galdetzea.

Ondoren, agentea sortu den elkarrizketan, gainerakoa berrikusteko eskatzen zaio AAri:

{{prompt:agente-seguridad}}

Prompta probatzean, AAk erraz oharkabean gera daitekeen zerbaitez ohartarazi zuen: programak posta elektronikorako edo hodeirako sarbidea badu, agenteak ere badu. Behar ez dituen zerbitzuak deskonektatu edo erabiltzea debekatzen zaio.

Egunkarian eta gida honetan, agenteek edonork idatzitako testuak irakurtzen dituzte, eta testu horiek agindu ezkutuak izan ditzakete. Horregatik, [beren karpetan bakarrik idazten dute eta ezin dute argitaratu](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0002-agentes-sin-terminal.md): programa batek argitaratzen du, emaitza egiaztatu ondoren.

::: plegado Gehiago jakiteko: noraino irakur dezakeen agente batek {#leer}
Adibidez, «Auto» moduan, urrats bakoitzean baimenik eskatu gabe lan egiten duenean, Claude Codek [galdetu gabe irakur ditzake aukeratutako karpetatik kanpo dauden ordenagailuko fitxategiak](https://code.claude.com/docs/en/permission-modes), konfigurazioa aldatzen ez bada.

Hori blokeatzeko, agentearen karpeta irekita dagoela, hau esaten zaio: «Aldatu zure konfigurazioa, karpeta honetatik kanpoko fitxategiak irakurri ezin ditzazun». Egiaztatzeko, elkarrizketa berri batean, beste karpeta bateko garrantzirik gabeko dokumentu bat irakurtzeko eskatzen zaio. Irakurtzen badu, ez dago blokeatuta.

[Blokeo horrek ez du dena estaltzen](https://code.claude.com/docs/en/permissions): terminaleko aginduak eta konektatutako zerbitzuak bereiz doaz. Argibideetan karpetatik ez irteteko eskatzeak laguntzen du, baina ez dio irakurtzea eragozten. Seguruena fitxategi horiek ordenagailuan ez edukitzea da.
:::

## Zerbaitek huts egiten duenean {#avisos}

Agenteak huts egin eta abisatzen ez badu, lanean ari dela eman dezake. Horregatik, komeni da beti emaitza bat uztea, berririk ez badago ere: egunen batean emaitzarik ez badago, zerbait gertatu da.

{{prompt:agente-fallo}}

Proba egiteko, programa nahita hondatu eta txostena ezabatu zen. AAk akatsa aurkitu eta konpondu zuen, egin gabe zegoen berrikuspena egin zuen, eta berriro gerta ez zedin zer egin jaso zuen ohar batean.

Beste batzuetan, arrazoia kanpokoa da: ordenagailua itzalita dago, aplikazioa itxita, saioa iraungita edo kreditua agortuta.

## Eskura dagoen kreditua kontrolatzea {#credito}

**Agenteak ez dira bereiz ordaintzen.** [Clauden](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan), ChatGPTn (Codex) eta Antigravityn, harpidetzaren mugatik gastatzen dute, baita bere kabuz lan egiten dutenean ere. Ez da APIrik behar (aplikazioak programatzeko interfazea): programentzako konexio bat da, gako batekin funtzionatzen du eta erabileraren arabera kobratzen da. Ziurtatzeko, hau esan dakioke AAri: «Egiaztatu agenteak nire harpidetzarekin funtzionatzen duela, eta ez API gako batekin. Hala ez bada, esan nola aldatu».

Muga bera da AArekin egiten den lan guztirako. Agente batek agortzen badu, besteak gelditu egiten dira, eta eskuz ere ezin da lanean jarraitu muga berritu arte. Bi muga egon ohi dira aldi berean: ordu batzuetakoa eta astekoa.

{{prompt:agente-credito}}

Esteken berrikuspenarekin probatzean, AAk ezin izan zuen saldoa ikusi, eta non begiratu azaldu zuen. Lan horrek krediturik gastatzen ez duela ere egiaztatu zuen: berak idatzitako programak egiten du, eta zalantzazko zerbait agertzen denean bakarrik behar da AA.

Egunkariko eta gida honetako agenteekin arau hauek betetzen dira:

- **Lehenik, egunero bere kabuz egiten den lanerako kreditua gordetzen da.** Gero dator ohiko erabilera, eta gastu handiko lanak soberan dagoenarekin egiten dira.
- **Asteko muga egunetan banatzen da**: zazpiren bat egun bakoitzerako. Egun horretarako aurreikusitakoa baino gehiago gastatu bada, lan luzeak itxaron egiten du.
- **Lan luzeei muga jartzen zaie** hasi aurretik. Mugara iristean, AAk non gelditu den jasotzen du, eta beste egun batean jarraitzen du.
- **Gastua neurtzen da**: kreditua lana egin aurretik eta ondoren begiratzen da, zenbat kontsumitu den jakiteko.
- **Lan errazak eredu arin batek egiten ditu**, eta arau finkoei jarraitzen dietenak, AArik gabeko programa batek.
- **Agenteak egitekorik dagoenean bakarrik lan egiten du.** Gida honetan, programa batek egunero egiaztatzen ditu datuak, eta AAk daturen bat aldatu denean bakarrik zuzentzen ditu.

Elkarrizketak ere badu eragina: oso luzea denean, erantzun bakoitza emateko aurreko guztia berriz irakurtzen da, eta gehiago kontsumitzen da.

Geratzen den kreditua honela begiratzen da:

- **Claude**: kontsolan <b>/usage</b> agindua erabiliz ([laguntza ofiziala](https://code.claude.com/docs/en/costs)).
- **ChatGPT (Codex)**: kontsolan <b>/status</b> erabiliz edo erabilera-panelean ([laguntza ofiziala](https://learn.chatgpt.com/docs/pricing)).
- **Antigravity**: <b>Settings > Usage</b> atalean edo kontsolan <b>/usage</b> erabiliz ([laguntza ofiziala](https://antigravity.google/docs/plans)).

Plan batzuek aukera ematen dute mugara iritsitakoan ordainpean jarraitzeko. Agente bat bere kabuz lanean utzi aurretik, komeni da aukera aktibatuta dagoen begiratzea.

::: plegado Gehiago jakiteko: nola ez ordaindu APIa nahi gabe {#api}
Ordenagailuan API gako bat konfiguratuta badago, kontsolak erabil dezake, eta bereiz kobratu.

Claude Coden, <b>/status</b> aginduak zerekin sartu den erakusten du, baina ez da nahikoa harpidetza agertzea. Agenteak bere kabuz lan egiten duenean, [beti erabiltzen du gakoa, aurkitzen badu](https://code.claude.com/docs/en/authentication), nahiz eta lehenago erabili nahi ez zela erantzun. <b>/status</b> aginduak gako bat ere erakusten badu, kendu egin behar da, erabiltzen ez dela esan arren.

Hau eska dakioke AAri: «Egiaztatu API gakorik konfiguratuta dagoen ordenagailu honetan edo agentearen zereginean. Ez erakutsi niri. Baldin badago, esan nola kendu, agenteak nire harpidetzarekin funtziona dezan».

Codexen ere, [gako batekin erabileraren arabera ordaintzen da](https://learn.chatgpt.com/docs/pricing), ChatGPTren mugatik gastatu beharrean.
:::

## Nola ari diren berrikustea {#revision}

{{prompt:agente-revisar}}

Egunkarian antzeko berrikuspena egiten da astero.
