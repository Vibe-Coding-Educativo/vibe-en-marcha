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

Egunero berrikusten da egunean egon dadin. Norberaren ordenagailuan funtzionatzen du, Claude Code, Codex eta Antigravityrekin. AAk prompt honen bidez instalatzen du:

{{prompt:memoria-expandida}}

Oharrek informazio pertsonala dute: ordenagailuan geratzen dira eta ez dira biltegi publiko batera igo behar. Komeni da tarteka irakurtzea, agenteek oker dauden oharrei ere jarraitzen dietelako.

## Lan egiteko modu bat gordetzea {#oficio}

{{info:oficio}}

Hainbat proiektutan errepikatzen den lan egiteko modu bat [«skill»](ayuda:skill) gisa gorde daiteke. Beste norbaitek egindako bat instalatu aurretik, komeni da [ohar hau](buenas-practicas.html#skills) irakurtzea.

{{prompt:agente-skill}}

## Zer egin orain

Agente bakarrarekin nahikoa ez denean, [talde bat osa daiteke](agentes-equipo.html).
