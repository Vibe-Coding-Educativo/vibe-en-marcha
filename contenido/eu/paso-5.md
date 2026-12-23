paso: 5
titulo: AAk bere kabuz lan egiten du
entrada: Dagoeneko [3. urratseko](paso-3.html) programaren bat edo [4. urratseko](paso-4.html) kontsolaren bat erabiltzen dutenentzat. Agenteak sortzea da vibe codingeko teknikarik aurreratuena, eta AAri eskatzen zaio, gainerako guztia bezala.

{{etapas}}

## Lehen agentea sortzea

Orain arte, AAk eskatzen zaionean egiten du zeregin bat. [Agente](ayuda:agente) batek lan bat du esleituta: dagokion orduan hasten da, egindakoa egiaztatzen du eta emaitza karpetan uzten du. Norberaren ordenagailuan funtzionatzen du, zerbitzaririk eta gakorik gabe.

{{info:agente}}

::: paso
### Errepikatzen den lan bat aukeratzea

Lehen lanak txikia eta egiaztatzeko erraza izan behar du. Ez du ikasleen daturik erabili behar. Adibide gehiago daude [Agenteentzako ideiak](#ideas) atalean.
:::

::: paso
### Karpeta berri bat irekitzea

Agentearentzako karpeta bat sortzen da, adibidez «nire-agentea», eta barruan kopiatzen dira lanean erabiliko dituen fitxategiak. Ondoren, mahaigaineko programarekin edo kontsolarekin irekitzen da karpeta.
:::

::: paso {#pedir}
### Agentea sortzeko eskatzea

{{formulario:agente-crear}}

AAk falta zaion informazioa eskatzen du. Erantzunak jasotakoan, agentearen argibideak idatzi eta lehen proba egiten du.

{{captura:agente-informe.webp|Agentearen txostena: huts egiten duten bi estekak, bakoitza zein materialetan dagoen eta zer egin|Codexen prompt honekin sortutako agente baten benetako txostena. Proba egiteko jarritako bi esteka hautsiak aurkitu zituen.}}
:::

::: paso
### Emaitza egiaztatzea

Eskuz egindako lanak zer emaitza emango lukeen aztertzen da, eta agentearen emaitzarekin alderatzen da. Zerbait gaizki badago, agenteari azaldu eta bere argibideetan ere zuzentzeko eskatzen zaio, berriro gerta ez dadin.
:::

::: paso {#programar}
### Ordutegia ezartzea

Bizpahiru aldiz jarraian emaitza ona eman duenean, bere kabuz has daiteke.

{{prompt:agente-programar}}

{{selector-escritorio}}

{{programar}}

Ordenagailuak piztuta egon behar du ordu horretan. Kontsolek ez dute beti zereginak programatzeko aukerarik; halakoetan, AAk sistema eragilearena erabiltzen du.
:::

## Zer egin orain

Agenteak bere kabuz lan egiten du jada. Orain [memoria ematea](agentes-memoria.html) komeni da, zuzenketetatik ikas dezan, eta ondoren [talde bat osatzea](agentes-equipo.html).

## Agenteentzako ideiak {#ideas}

- **Estekak berrikustea**: materialetako estekak ireki eta funtzionatzeari utzi diotenen berri ematen du.
- **Argitaratutako aplikazioak probatzea**: ikasleek bezala erabiltzen ditu eta akatsak deskribatzen ditu.
- **Astero jarduera bat prestatzea**: programazioa oinarri hartuta sortzen du, eta berrikusteko prest uzten du.
- **Ikasgai bateko berrikuntzen berri izatea**: adierazitako orrietan bilatzen du eta aurkitutakoa laburbiltzen du, estekak erantsita.
- **Bilduma bat zaintzea**: karpeta bateko baliabideak antolatu eta zer eguneratu proposatzen du.

Agenteak lana presta dezake, baina ez ditu ikasleen lanak zuzendu edo kalifikatu behar: ikasleen datuak eman beharko litzaizkioke, eta pertsonari dagokion erabakia da.

::: plegado Zertan bereizten dira agentea, txatbota eta bota?
Txatbotak idazten zaionean erantzuten du. Bota beste plataforma batean, Telegramen adibidez, erantzuten duen programa bat da, eta AA izan dezake edo ez. Agenteak helburu bat jasotzen du, eman beharreko urratsak erabakitzen ditu, fitxategiak eta programak erabiltzen ditu eta egindakoa egiaztatzen du. 3. edo 4. urratseko programa erabilera orokorreko agentea da jada; hemen berariazko zeregin bat esleitzen zaio.
:::
