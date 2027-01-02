paso: 0
titulo: Aplikazio bat egokitzea
entrada: Askotan azkarragoa da egindako aplikazio batetik abiatzea hutsetik hastea baino.

## Aldaketa bat eskatzea {#adaptar}

[Hasteko ideiak](ideas.html) orrikoek balio dute, bai eta lizentziak horretarako aukera ematen duen beste edozeinek ere. Ireki, Ktrl + S sakatuta gorde (Cmd + S Mac batean), fitxategia txatbotean erantsi eta **aldaketa bakar bat** kontatzen zaio, norberaren hitzekin. Prompt hauek adibideak dira:

::: plegado Adina aldatzea
{{prompt:adaptar-edad}}
:::

::: plegado Arrastoak gehitzea
{{prompt:adaptar-pistas}}
:::

::: plegado Zailtasuna mailakatzea
{{prompt:adaptar-dificultad}}
:::

::: plegado Beste ariketa batzuk jartzea
{{prompt:adaptar-ejercicios}}
:::

::: plegado Hizkuntza aldatzea
{{prompt:adaptar-idioma}}

**Hizkuntza hori menderatzen ez bada**, komeni da itzulpena berrikustea aplikazioa argitaratu aurretik: AAk huts egin dezake, oso seguru mintzatu arren.

1. **Beste berrikuspen bat eskatzea.** Itzulitako bertsioa [deskargatu](paso-1.html#descarga) eta beste AA batean eransten da, edo, gutxienez, elkarrizketa berri batean. Esaterako, hau esaten zaio: «Berrikusi aplikazio honen frantsesa, baita botoiak, arrastoak eta errore-mezuak ere. Egin gaizki dagoenaren edo arraro geratzen denaren zerrenda, eta esan euskaraz esaldi bakoitzak zer esan nahi duen eta nola aldatuko zenukeen. Ez aldatu ezer oraindik». Zerrenda ikusita, zer aldatu erabakitzen da, aldaketak eskatzen dira eta bertsio berria deskargatzen da.
2. **Hizkuntza horretan osorik probatzea.** Ireki eta asmatzeekin eta hutsegiteekin erabiltzen da. Itzulitako testu batek jatorrizkoak baino leku gehiago har dezake: egiaztatzen da bat ere ez dela moztuta geratzen, leihoa estututa ere, mugikorrean bezala. Erantzunak idatzi behar badira, egiaztatzen da aplikazioak zuzenak ontzat ematen dituela, azentu eta zeinu guztiekin.
3. **Hizkuntza hori hitz egiten duen norbaiti aplikazioa erabil dezan eskatzea**, adibidez beste irakasle bati edo familia bati, eta gaizki ikusten duena AAri kontatzea. Horixe da egiaztapenik baliotsuena: beste AA baten berrikuspenak ez du ordezten.

Hizkuntza dakien inork berrikusi ez badu, AAri eskatzen zaio aplikazioan bertan adieraz dezala, adibidez honela: «AAk egindako itzulpena, hiztun batek berrikusi gabea».
:::

::: plegado Irakurketa erraztea
{{prompt:adaptar-lectura}}
:::

Aldaketa bakoitzaren ondoren, komeni da hau probatzea: asmatze bat, hutsegite bat eta gero asmatze bat, eta bi hutsegite jarraian. Horrela ikusten da aldaketak funtzionatzen duen eta gainerakoak bere horretan jarraitzen duen.

## Aplikazioa GitHuben dago {#de-github}

[Biltegia](ayuda:repositorio) proiektu baten karpeta da: horregatik ikusten dira fitxategiak. Ez dago haiek ireki edo ulertu beharrik. Abiapuntua «izena.github.io/aplikazioa» helbidea duen aplikazio bat bada, haren biltegia «github.com/izena/aplikazioa» helbidean egon ohi da.

### Lehenik, zer den jakitea {#saber-que-es}

1. **Orrian behera egitea.** Fitxategien zerrendaren azpian aurkezpen-testu bat egon ohi da, «README» izenekoa, proiektua zer den kontatzen duena. Aplikazioa probatzeko esteka bat badu, probatu egiten da.
2. **AAri galdetzea.** Nabigatzailearen barrako helbidea kopiatu eta web-orriak ireki ditzakeen [txatbot](paso-1.html) batean itsasten da, web-bilaketa aktibatuta, botoi hori badu. Adibidez: «Begiratu biltegi hau: [kopiatutako helbidea]. Azaldu teknizismorik gabe zertarako balio duen, ezer instalatu gabe erabil dezakedan eta zer baimentzen duen haren lizentziak. Ezin baduzu ireki, esan».
3. **AAk ezin badu ireki**, aurkezpen-testua kopiatu eta elkarrizketan itsasten da.
4. **Erabakitzea.** Dagoen bezala balio badu, erabili egiten da. Zerbait aldatu behar bada, [deskargatu egiten da, aldatzeko](#cambiarla). Programa bat zer egiten duen jakin gabe instalatu aurretik, AAri galdetzen zaio.

{{captura:github-presentacion.webp|GitHubeko biltegi baten orria: goian, fitxategien zerrenda; azpian, aurkezpen-testua, izenburua nabarmenduta|GitHub: aurkezpen-testua fitxategien zerrendaren azpian hasten da. Adibideko biltegi bat da, ingelesez.}}

### Aplikazioa aldatzea {#cambiarla}

Ktrl + S sakatuta, fitxategi batzuk kanpoan gera daitezke. Hobe da proiektu osoa deskargatzea.

1. **Begiratu [lizentzia](ayuda:licencia)**, GitHubek orri horren goialdean erakutsi ohi duena. Zer egin daitekeen eta zer baldintzarekin esaten du, hala nola egilea aipatzea. Han agertzen ez bada, baliteke aplikazioan bertan edo orri horretako testuan adierazita egotea. Lizentziarik ez badu, ezin da bertsio propiorik argitaratu baimena eskatu gabe.
2. **Deskargatu aplikazioa.** Sakatu «Code» botoi berdea, fitxategien zerrendaren gainean dagoena (ez goiko «Code» fitxa), eta gero «Download ZIP». ZIP fitxategi bat deskargatzen da; deskonprimitu karpeta berri batean.
3. **Ireki karpeta hori** [ordenagailuko programa](paso-3.html) batekin eta kontatu aldaketa. Adibidez: «Irakurri aplikazio hau eta esan zer baimentzen duen bere lizentziak. Ondoren, gehitu euskara, dituen hizkuntzak kendu gabe, baita botoietan, mezuetan eta ariketetan ere. Probatu eta esan zer aldatu duzun». HTML fitxategi bakarra bada, txatbot batean ere erants daiteke.
4. **[Argitaratu bertsio propioa](publicar.html)**, bertan adieraziz zein aplikaziotatik abiatzen den, nork egin zuen eta zer lizentziarekin.

{{captura:github-zip.webp|GitHubeko biltegi bat, «Code» botoi berdearen menua irekita; botoi hori eta «Download ZIP» nabarmenduta daude|GitHub: lehenik «Code» botoi berdea sakatzen da, eta gero «Download ZIP».}}

## Trebatzeko: aldaketa bat, hasieratik amaierara {#practicar}

Elkarrizketa entseatzeko balio du, badabilen aplikazio batekin eta aurretik norberaren ideiarik izan gabe.

1. **Zer hobetu daitekeen bilatzea.** [«Asmakizunak ordena kronologikoan jartzea»](https://vibe-coding-educativo.github.io/vibe-en-marcha/aplicaciones/es/cronologia.html) ireki, sei txartelak kokatu, horietako bi nahita gaizki, eta «Comprobar» (egiaztatu) sakatzen da. Berehala agertzen dira ordena zuzena eta datak, zuzentzeko beste saiakerarik gabe.
2. **Kontatzea eta iritzia eskatzea.** Aplikazioa gorde, txatbot batean erantsi eta hitz arruntekin kontatzen zaio. Adibidez: «Huts egiten dutenean, berehala ikusten dute erantzuna, eta ez dute berriro pentsatzen. Zuk zer egingo zenuke? Ez aldatu ezer oraindik».
3. **Erabakitzea.** Haren proposamenetako bat aukeratzen da, edo kontra egiten zaio arrazoi batekin; esaterako, «Gaizki daudenak markatzen badituzu, ez dute pentsatu behar zein diren. Esan bakarrik zenbat dauden». Gero, aldaketa hori bakarrik eskatzen da.
4. **Egiaztatzea.** [Bertsio berria deskargatu](paso-1.html#descarga), ireki eta hiru kasu probatzen dira: dena ondo lehenengoan, hutsegite bat eta gero asmatze bat, eta bi hutsegite jarraian.

Lehen hutsegitean jakin behar da zerbait gaizki dagoela, baina ordena zuzena ikusi gabe, eta beste saiakera bat egon behar du. Daten azalpena amaieran dator. Horrela ateratzen ez bada, AAri esaten zaio zer ikusi den eta zer espero zen.

Norberaren aplikazio batekin gauza bera egiten da.
