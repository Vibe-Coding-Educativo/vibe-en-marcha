paso: 5
titulo: Lehendik egindakotik ikastea
entrada: Aldi bakoitzean hutsetik hasi behar ez izateko. Agenteak gogoan ditu egindako zuzenketak, eta lan berri bakoitzak aurrekoak hartzen ditu eredutzat.

{{etapas}}

## Behin zuzentzea, astero zuzendu beharrean

Normalean, saio bakoitza aurrekoa gogoratu gabe hasten da. Diario de IA Educativa egunkarian neurtu zuten: hogei gauetan [234 zuzenketa egin zizkioten idazten duen agenteari](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0119-la-experiencia-de-los-agentes.md), ia beti gauza berberak zuzentzeko. Ordutik, agenteek zuzenketak jasotzen dituzte oharretan, eta hasi aurretik irakurtzen dituzte.

{{prompt:agente-memoria}}

Esperientzia hartatik hiru arau atera dira:

- **Ohar zehatzak aholkuak baino eraginkorragoak dira.** Lana entregatu aurretik zer bilatu behar zen esateak akatsak gutxitu zituen; «azaldu hitz teknikoak» esateak, berriz, ez.
- **Ohar kopurua mugatu behar da.** Errepikatutakoak bateratu egiten dira, eta balio ez dutenak kendu.
- **Oharrek balio duten egiaztatu behar da.** Akatsak bere horretan jarraitzen badu, oharra aldatu egiten da.

## Lan bat hurrengoaren eredu {#modelo}

Gida hau eguneratzen duten agenteak egunkarikoak abiapuntu hartuta sortu ziren. Lan-banaketa bera baliatu zen: batek zuzendu, besteak hutsetik egiaztatu, eta bietako inork ezin du bere kabuz argitaratu. Maiztasuna aldatu zen: egunkaria gauero argitaratzen da; gidan, berriz, programa batek egunero zaintzen ditu datuak, eta agenteek [astean behin](creditos.html#mantenimiento) lan egiten dute.

Gauza bera egiteko, lan berria zertan datzan azaltzen da, eta hau eransten zaio:

{{formulario:agente-modelo}}

Proban, irudiak berrikusteko eskatu zen, esteken berrikuspena eredutzat hartuta. AAk lan hartako oharrak aurkitu zituen, hasieran akatsak biltzen zituen txosten laburrari eta bigarren egiaztapenari eutsi zien, eta irudiekin aritzean zer aldatu behar zen azaldu zuen.

## Memoria hedatua {#expandida}

Lan bat eredutzat hartzeko, AAk aurkitu egin behar du, eta jakin zergatik egin zen horrela. [Memoria hedatua](https://jjdeharo.github.io/memoria-expandida/eu/) hori ahalbidetzen duen sistema libre bat da. Ordenagailuko agente guztiek partekatzen dute: bati egindako zuzenketak gainerakoentzat ere balio du, eta proiektu batean konpondutakoa hurrengoan balia daiteke. Lau geruza ditu:

{{info:memoria}}

Egunero berrikusten da egunean egon dadin. Memoria hori izateko, nahikoa da ordenagailuan instalatutako agente bat, mahaigainekoa edo kontsolakoa (Claude Code, Codex edo Antigravity), zerbitzaririk gabe. Web bertsioetan ez dabil, bertsio horiek ezin dituztelako ordenagailuko fitxategiak irakurri eta idatzi. **Ordenagailu bakoitzean behin** instalatzen da, ez proiektu bakoitzaren barruan.

Oharrek informazio pertsonala dute: ordenagailuan geratzen dira eta ez dira biltegi publiko batera igo behar.

::: paso {#instalar-memoria}
### Elkarrizketa berri bat irekitzea

[Ordenagailuko programa](paso-3.html) edo [kontsola](paso-4.html) irekitzen da, eta elkarrizketa berri bat hasten da. Claude-ren programan **Code** fitxa erabiltzen da, **Local** aukeratuta, eta ChatGPT-renean, **Codex** atala: txat arruntak ez du balio. Ez dago proiektu baten karpeta erabili beharrik: nahikoa da karpeta berri eta huts bat.
:::

::: paso
### Prompta itsatsi eta bidaltzea

{{prompt:memoria-expandida}}

Programak [baimena](ayuda:permiso) eska dezake deskargatzeko, exekutatzeko edo Python instalatzeko; memoriak Python behar du (3.9 bertsioa edo berriagoa). Komeni da zer egin nahi duen irakurtzea onartu baino lehen.
:::

::: paso
### Erantzutea eta egiaztatzea

AAk, banan-banan, bere kabuz jakin ezin duena bakarrik galdetzen du. Memoria «memoria-expandida» karpetan sortzen du, karpeta pertsonalaren barruan (ordenagailuko erabiltzailearena); beste leku bat nahiago bada, esan egiten zaio. Amaitzean, zer muntatu duen, non dagoen eta nola kentzen den azaltzen du. Egiaztatzeko, beste elkarrizketa bat irekitzen da eta galdetzen da: «Zer dakizu nitaz?».
:::

Hortik aurrera, beti bezala egiten da lan, proiektu bakoitza bere karpetan: bakoitzak bere oharrak gordetzen ditu, eta guztientzat balio duena memoria komunera doa. Agente bat baino gehiago badago, ez da instalazioa errepikatu behar: instalazioak agente bakoitzari argibideak gehitzen dizkio. Komeni da oharrak tarteka irakurtzea, agenteek oker dauden oharrei ere jarraitzen dietelako.

## Lan egiteko modu bat gordetzea {#oficio}

{{info:oficio}}

Hainbat proiektutan errepikatzen den lan egiteko modu bat [«skill»](ayuda:skill) gisa gorde daiteke. Beste norbaitek egindako bat instalatu aurretik, komeni da [ohar hau](buenas-practicas.html#skills) irakurtzea.

{{prompt:agente-skill}}

## Zer egin orain

Agente bakarrarekin nahikoa ez denean, [talde bat osa daiteke](agentes-equipo.html).
