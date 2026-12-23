paso: 5
titulo: AAk bere kabuz lan egiten du
entrada: Dagoeneko [terminalarekin](paso-4.html) lan egiten dutenentzat. Agenteak sortzea da vibe codingeko teknikarik aurreratuena, eta AArekin hitz eginez egiten da, gainerako guztia bezala.

Agente soil bat [ordenagailuko programarekin](paso-3.html) ere sor daiteke, baina, oro har, aplikazioa irekita dagoen bitartean bakarrik egiten du lan. Beti bere kabuz arituko den talde baterako, egokiagoa da terminala: dagokionean abiarazten da, lana egiten du eta itxi egiten da.

{{etapas}}

## Lan bat bere kabuz egiteko eskatzea

Ez da jakin behar [agente](ayuda:agente) bat nola sortzen den, eta ez da izen hori erabili beharrik ere. Zer lortu nahi den azaltzen da, eta AAk nola egin proposatu eta prestatu egiten du.

{{info:conversacion}}

Orri honetako promptak esan daitekeenaren adibideak dira, ez formulak. Bata bestearen atzetik probatu dira Codexekin, elkarrizketa berean, nahita hautsitako bi esteka zituzten bi material erabiliz.

::: paso {#pedir}
### Zer lortu nahi den azaltzea

Elkarrizketa berri batean idazten da. Programak karpeta bat aukeratzeko eskatzen badu, materialak dauden karpeta aukeratzen da.

{{formulario:agente-crear}}

Proban, AAk proposamen labur bat eta hiru galdera egin zituen, eta ordenagailuak piztuta egon behar zuela ohartarazi zuen. Orduan argi daitezke zalantzak eta egoki iruditzen ez dena aldatu.
:::

::: paso
### Proba bat eskatzea

Proposamena egokia iruditzen denean, AAk behin egiten du lana.

{{prompt:agente-prueba}}

Proban, bere kabuz sortu zuen karpeta bat, programa, haren argibideak eta txostena gordetzeko, eta hautsitako bi estekak aurkitu zituen.
:::

::: paso {#corregir}
### Zer ez den baliagarria eta zergatik esatea

{{formulario:agente-corregir}}

AAk hautsitako estekak hasieran jarri zituen, gainerakoak lerro batean laburbildu zituen eta irizpide hori hurrengo txostenetarako jaso zuen. Emaitza erabiltzeko modukoa izan arte errepikatzen da.

{{captura:agente-informe.webp|Txosten laburra: hasieran hautsitako bi estekak eta bakoitza zein materialetan dagoen, eta amaieran esteka kopurua|Probako txostena, zuzenketaren ondoren.}}
:::

::: paso {#programar}
### Bere kabuz lanean uztea

Ordutegia amaieran ezartzen da, lana ondo ateratzen denean.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

Ordenagailuak piztuta egon behar du ordu horretan. Kontsolek ez dute beti zereginak programatzeko aukerarik; halakoetan, AAk sistema eragilearena erabil dezake.
:::

## Zer sortu du AAk? {#dentro}

Lanaren arabera, AAk osagai hauek guztiak edo batzuk prestatzen ditu. Ez da zertan horietan ezer aldatu, baina komeni da hor daudela jakitea.

{{info:agente}}

Beti egin dakioke galdera hau:

{{prompt:agente-quien}}

## Edozein lanetarako arauak {#reglas}

- **Zer emaitza nahi den azaldu**, eta utzi AAri hura lortzeko modua proposatzen.
- **Egin aurretik hitz egin.** Mezu batekin alda daiteke proposamena.
- **Onartu aurretik proba bat ikusi.**
- **Zuzenketaren arrazoia azaldu**, hurrengoan ere balio dezan.
- **Ondo ateratzen dena bakarrik automatizatu.**
- **Lehendik egindakoa abiapuntu hartu.** [Aurreko lanak dira](agentes-memoria.html#modelo) lan berrien eredua.
- **Agenteak zerbaitek huts egiten duenean gehitu.** [Arazo bakoitzak erakusten du zer falta den](agentes-equipo.html#crecer).
- **Kreditua kontrolatu.** Agente batek [besteek behar duten kreditua agor dezake](agentes-cuidados.html#credito).
- **Beti erabaki** zer argitaratu, zer ezabatu eta zer datu erabili.

## Dagoeneko horrela egiten diren lanak {#ideas}

Lan horiek guztiak gaur egun egiten dira [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html) egunkarian edo gida honetan, agenteen edo AAk idatzitako programen bidez:

- **Argitaratutakoaren estekak berrikustea** eta jada ez daudenen berri ematea.
- **Datuek zuzenak izaten jarraitzen dutela egiaztatzea**, bakoitzaren orri ofiziala irekiz.
- **Liburutegi bateko dokumentu berri bakoitza irakurtzea** eta artikulu batean zer jasotzen duen azaltzea.
- **Argitaratutakoa beste hizkuntza batzuetara itzultzea.**
- **Gida honetako promptak hilean behin probatzea** eta sortzen diren aplikazioek funtzionatzen dutela egiaztatzea.

Ikasleen lanak zuzentzea edo ikasleak kalifikatzea kanpo geratzen da: ikasleen datuak eman beharko litzaizkioke agenteari, eta erabakia pertsonari dagokio.

## Zer egin orain

Lana bere kabuz egiten da jada. Hurrengo urratsa [lehendik egindakotik ikastea](agentes-memoria.html) da.

::: plegado Zertan bereizten dira agentea, txatbota eta bota?
Txatbotak idazten zaionean erantzuten du. Bota beste plataforma batean, Telegramen adibidez, erantzuten duen programa bat da, eta AA izan dezake edo ez. Agenteak helburu bat jasotzen du, eman beharreko urratsak erabakitzen ditu, fitxategiak eta programak erabiltzen ditu eta egindakoa egiaztatzen du. 3. edo 4. urratseko programa erabilera orokorreko agentea da jada; hemen berariazko zeregin bat esleitzen zaio.
:::
