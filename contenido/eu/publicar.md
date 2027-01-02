paso: 0
titulo: Non argitaratu
entrada: Jada probatutako aplikazio bat partekatzeko. Tokia hura nork ikusi behar duen eta zenbat denbora iraun behar duen kontuan hartuta aukeratzen da.

## Ikasleentzako esteka bat lortzea {#enlace}

::: paso
### Aplikazioa igotzea

**Igo aurretik**, aplikazioa sortu zen elkarrizketan, AAri eskatzen zaio berrikusteko aplikazioak zer datu eskatzen dituen eta nora bidaltzen dituen. [Adibideko prompt hau](#privacidad) kopia daiteke: zerrenda bat eskatzen du, ezer aldatu gabe. Zerbait zuzendu behar bada, han bertan eskatzen zaio, eta zuzendutako bertsioa igotzen da.

- **Ikastetxeak ikasgela birtuala badu**, errazena fitxategia hara igotzea, [Moodlera](#moodle) edo [Classroomera](#classroom), da. Ez da beste konturik behar, eta baimendutako pertsonak bakarrik sartzen dira.
- **Ez badu**, [Netlify Drop](#netlify) zerbitzuak esteka bat ematen du karpeta arrastatzean. Esteka duen edonork ireki dezake.
- **Google AI Studion sortu bada** kontu pertsonal batekin, [handik bertatik argitara daiteke](#ai-studio), deskargatu gabe.
- **Proba azkar baterako**, [txatbotaren estekak](paso-1.html#compartir) balio du, eskaintzen badu. Kontu bat eska dezake.
:::

::: paso
### Esteka probatzea eman aurretik

**Leiho pribatu** batean probatzen da, hau da, konturik irekita ez duen nabigatzailearen leiho batean: horrela, beste pertsona batek ikusiko duen gauza bera ikusten da. Chromen, ordenagailuan, Ctrl + Maius + N sakatuta irekitzen da (Macen, Komando + Maius + N), eta «ezkutuko leihoa» deitzen zaio. Beste nabigatzaileetan, menuan bilatzen da.

Esteka han itsatsi eta Sartu tekla sakatzen da. Ondoren, mugikor batean ere irekitzen da. Jarduerak agertu eta funtzionatu egin behar du, AArekiko elkarrizketa edo datu pertsonalak erakutsi gabe. Saioa hasteko eskatzen badu, ikasleek ere egin beharko dute.
:::

## Beste toki bat aukeratzea

| Zer behar den | Non | Abantaila | Muga |
|---|---|---|---|
| **Gaur talde batekin probatzea** | Aplikazioa sortzeko erabili den txatbotak edo webguneak emandako esteka | Berehalakoa da | Plataforma horren mende dago: baliteke estekarik ez eskaintzea edo irekitzeko kontu bat eskatzea |
| **Ikastetxeko ikasleek erabiltzea** | Ikasgela birtuala, Moodle edo Classroom adibidez | Ikasgaiko gainerako materialarekin batera geratzen da | Ikasgelarako sarbidea duten pertsonek bakarrik ikusten dute |
| **Webgune publiko eta iraunkor bat** | [GitHub Pages](github.html) | Doakoa da, eta aurreko bertsioak gordetzen ditu, haietako batera itzuli behar izanez gero | Doako kontuarekin, fitxategiak publikoak dira |
| **Webgune publiko bat GitHub erabili gabe** | [Netlify Drop](https://app.netlify.com/drop) | Karpeta arrastatzen da eta esteka bat lortzen da | Kontu batekin sartu behar da: konturik gabe, orriak pasahitza eskatzen du eta ordubete irauten du |
| **Lehendik dagoen ZIP fitxategi bat (hainbat fitxategi bakar batean bilduta) edo eXeLearning fitxategi bat partekatzea** | [Visor Web-ZIP](https://visor-webzip.github.io/) | Barruan dagoena esteka batekin erakusten du, webgunerik eduki gabe | Fitxategiak toki publiko batean egon behar du, hodei batean adibidez |

Beste asko daude, hala nola [Codeberg Pages](https://codeberg.page), irabazi-asmorik gabeko elkarte batena, edo [Cloudflare Pages](https://pages.cloudflare.com). Zalantzarik izanez gero, **urteetan erabiliko den zerbaitetarako, GitHub Pages komeni da**: bertan daude argitaratuta [Vibe Coding Educativoren baliabideen biltegiko](https://vibe-coding-educativo.github.io/app_edu/) aplikazioen erdia baino gehiago.

{{boton:GitHubekin argitaratu, AAren laguntzarekin|github.html}}

## Nola egiten den

::: plegado Moodle duen ikasgela birtual batera igotzea {#moodle}
1. Ikasgaian, edizio modua aktibatzen da.
2. Aukeratutako gaian, «Fitxategia» motako baliabide bat gehitzen da.
3. Izena idazten da eta [HTML fitxategia](ayuda:html) fitxategien laukira arrastatzen da.
4. Itxuraren aukeretan, «Ireki» hautatzen da, leiho osoa bete dezan.
5. Gorde eta ikasle-rolarekin probatzen da.

{{captura:moodle-recurso.webp|Moodleren leihoa, jarduera edo baliabide bat gehitzeko, «Archivo» nabarmenduta|Moodle: edizio modua aktibatuta, gaiaren «+» botoiak leiho hau irekitzen du. «Fitxategia» hautatzen da (irudian, «Archivo»).}}

{{captura:moodle-apariencia.webp|Baliabidearen ezarpenak Moodlen: fitxategia igota eta, itxuran, «Abrir» aukera nabarmenduta|Moodle: fitxategia laukian dago eta, itxuraren atalean, «Ireki» hautatu da (irudian, «Abrir»).}}

Aplikazioak hainbat fitxategi baditu, ZIPa igotzen da, bertan deskonprimitzen da eta «index.html» fitxategi nagusi gisa markatzen da.
:::

::: plegado Google Classroomen jartzea {#classroom}
1. Zeregin edo material bat sortzen da, eta eranskinen atalean fitxategia igotzeko aukera hautatzen da.
2. [HTML fitxategia](ayuda:html) gehitzen da, eta ikasleek ikusi bakarrik egin dezaketela uzten da.
3. Argitaratu, ireki eta jarduera agertzen dela egiaztatzen da.

{{captura:classroom-adjuntar.webp|Classroomeko material bat, HTML fitxategia erantsita eta «Subir» eta «Publicar» botoiak nabarmenduta|Classroom: igotzeko botoiarekin («Subir») fitxategia eransten da, eta deskribapenaren azpian geratzen da. Gero, argitaratzeko botoia («Publicar») sakatzen da.}}

2026ko abendutik, [Drivek aplikazioa martxan erakusten du](https://workspaceupdates.googleblog.com/2026/12/preview-html-files-natively-in-google-drive.html), kodea erakutsi beharrean. Dena [fitxategi bakar batean](imagenes.html#comprobar) egon behar da, eta hori AAri eska dakioke. Googlek nabigatzailerako iragarri du; beraz, mugikorrean aurrez probatu behar da. Ondo ikusten ez bada, esteka bat eransten da, adibidez [Google Sitesekoa](#sites).
:::

::: plegado Google Sitesen jartzea {#sites}
1. HTML fitxategia Google Drivera igo eta irekitzen da.
2. «Ireki honekin» menuan, «Google Sites» hautatzen da. Aplikazioa barruan duen gune bat sortzen da.
3. Argitaratzeko botoia sakatzen da, eta edonork ala pertsona batzuek bakarrik ikus dezaketen erabakitzen da.
4. Esteka kopiatzen da; Classroomerako ere balio du.

{{captura:drive-sites.webp|Aplikazio bat Google Driven irekita, «Abrir con» menua zabalik eta «Google Sites» nabarmenduta|Google Drive: aplikazioa badabil fitxategia irekitzean, eta «Ireki honekin» menutik Google Sitesera pasatzen da.}}

{{captura:sites-publicar.webp|Google Sitesen argitaratzeko leihoa, gunea nork ikus dezakeen eta «Publicar» nabarmenduta|Google Sites: goian helbidearen amaiera idazten da. «Gestionar» aukeran, gunea nork ikus dezakeen erabakitzen da.}}

Gunea lehendik badago, [haren orri batean txertatzen da](https://support.google.com/sites/answer/90569?hl=es): txertatzeko fitxan, kodea txertatzeko aukera hautatu eta kode osoa itsasten da.

Berriro sartzean, baliteke aplikazioak gordetakoa ahaztu izana. Gorde behar bada, AAri deskargatzeko botoi bat eskatzen zaio.
:::

::: plegado Netlify Droprekin argitaratzea {#netlify}
1. [Netlify Drop](https://app.netlify.com/drop) orrian kontu batekin sartzen da. Konturik gabe, orriak pasahitza eskatzen du eta ordubete igarotakoan ezabatzen da.
2. Aplikazioaren karpeta arrastatzen da. Fitxategi nagusiak «index.html» izena izan behar du.
3. Esteka kopiatu eta [leiho pribatu](#probar-el-enlace-antes-de-darlo) batean irekitzen da. Ikusten ez bada, proiektua pribatu gisa dago eta Netlifyn publiko egin behar da.

{{captura:netlify-drop.webp|Netlify Drop orria, proiektua arrastatzeko laukiarekin|Netlify Drop: karpeta, ZIPa edo HTML fitxategia laukira arrastatzen da.}}

{{captura:netlify-enlace.webp|Netlifyk argitaratutako orriaren helbidea erakusten du, kopiatzeko eta irekitzeko botoiekin|Netlify, konturik gabe: eskuinean esteka dago, eta ezkerrean, pasahitza eta geratzen den denbora. «Claim this site» sakatuta, kontu batean gordetzen da.}}
:::

::: plegado Google AI Studiotik argitaratzea {#ai-studio}
Doakoa da eta ez du txartelik eskatzen; gehienez 10 aplikazio eduki daitezke argitaratuta. Googleren kontu pertsonal bat behar da: ikastetxeko edo laneko kontuekin (Google Workspace) ezin da doan argitaratu, eta [kontu pertsonal guztiekin ere ez](https://aistudio.google.com/docs/aistudio-deploying).

1. Aplikazioa irekita dagoela, «Publish» edo «Publicar» sakatzen da, goian eskuinean.
2. «Get started» agertzen bada, sakatu eta «Continue» botoiarekin berresten da. «Continue with free URL» agertzen bada, aukera hori hautatzen da.
3. «Publish your app» sakatzen da, eta esteka agertu arte itxaroten da. Esteka duen edonork ireki dezake aplikazioa.

{{captura:web-publicar.webp|Google AI Studioren goiko barra, «Publicar» botoia nabarmenduta|Google AI Studio: botoia goian eskuinean dago.}}

{{captura:web-publicar-empezar.webp|Google AI Studioren panela, «Get started» botoia nabarmenduta|Argitaratzeko lehen urratsa. Elkarrizketak eta kodeak pribatu izaten jarraitzen dute.}}

{{captura:web-publicar-sin-plan.webp|«You are not eligible for the Starter Tier» oharra eta Google Cloud proiektu bat hautatzeko menua|«You are not eligible for the Starter Tier» agertzen bada, kontu horrek ezin du doan argitaratu: jarraitzeko, Googlek ordainpeko proiektu bat eskatzen du.}}

Kontuak ez badu horretarako aukerarik ematen, [aplikazioa beste toki baterako presta daiteke](si-algo-falla.html#estatica).

**Aplikazioak AA barruan badu**, adibidez galderak asmatzeko, ez da komeni horrela argitaratzea. [Googleren baldintzek](https://aistudio.google.com/docs/terms) ez dute onartzen, litekeena bada 18 urtetik beherakoek erabiltzea. Gainera, Europako Esparru Ekonomikoan, Suitzan eta Erresuma Batuan ordainpeko zerbitzua eskatzen dute beste pertsona batzuei eskaintzeko, baita helduei ere. Errazena [edukiak aplikazioan bertan txertatzea](si-algo-falla.html#sin-ia) da.
:::

::: plegado Geroago aldatzea, beste esteka bat eman gabe {#cambiar}
Aplikazioa lehendik dagoen tokian bertan aldatzen da. Hasieratik berriro argitaratuz gero, beste esteka bat sortzen da eta bi bertsio geratzen dira.

- **Moodle.** Baliabide bera editatzen da: fitxategi zaharra ezabatu, berria arrastatu eta gorde egiten da. Hainbat fitxategi badira, «index.html» berriro markatzen da nagusi gisa.
- **Classroom.** Zeregina edo materiala editatzen da: fitxategi zaharra kendu, berria gehitu eta gorde egiten da. Hainbat klasetan argitaratu bazen, bakoitzean errepikatzen da.
- **Google Sites.** Lehendik sortutako gunea irekitzen da, «Ireki honekin» menua erabili gabe, horrek beste bat sortzen baitu. Aplikazio zaharra kendu, [kode berria txertatu](#sites) eta argitaratzeko botoia sakatzen da. Bi bertsioak alderatzeko agertzen badira, argitaratzeko botoia berriro sakatzen da.
- **Netlify.** Lehendik dagoen proiektuan sartu eta karpeta berria «Production deploys» ataleko laukira arrastatzen da.
- **GitHub.** AAri eskatzen zaio, [Orria eguneratzea](github.html#actualizar-la-pagina) ataleko promptarekin.

Ondoren, betiko esteka [leiho pribatu](#probar-el-enlace-antes-de-darlo) batean ireki eta aldaketa agertzen dela egiaztatzen da. Ikasgela birtual batean saioa hasi beharko da. Aurreko bertsioa agertzen bada, [minutu batzuk behar izan ditzake](si-algo-falla.html#los-cambios-no-aparecen-en-la-web).
:::

## Ikasleen datuekin lan egitea {#datos}

Seguruena da aplikazioak daturik ez eskatzea. Datuak behar badira, balio duen lehen aukera hautatzen da:

1. **Daturik gabe.** Aplikazioak laburpen bat erakusten du, eta ikasle bakoitzak [ikasgela birtualean entregatzen du](#recoger); han badakigu nor den nor.
2. **Gailuan bakarrik.** Irakaslearen koaderno edo agenda baterako balio du. Ikastetxeak baimendutako gailu bat erabiltzen da, eta AAri bi botoi eskatzen zaizkio: bata, kopia zifratu bat gordetzeko, pasahitz batekin bakarrik irekitzen dena; bestea, kopia hori berreskuratzeko. Nabigatzaileko datuak ezabatzen badira, kopia hori gabe dena gal daiteke. Aplikazioa benetan erabili aurretik, datu asmatuak dituen kopia bat berreskuratzen probatzen da.
3. **Entrega zifratuak.** [OpenWorksheets](https://openworksheets.github.io/) bezalako programa batekin, fitxa bateko erantzunak fitxategi edo esteka batean iristen dira, eta [irakaslearen pasahitzarekin](#entregas-cifradas) bakarrik ireki daitezke.
4. **Datu-base bat edo kalkulu-orri bat interneten.** Ikastetxearen baimenarekin bakarrik. Kalkulu-orria [ez da inoiz webean argitaratzen](#hoja-datos).

**Ikasleen datuak erabiltzen dituen aplikazio bat aukeratzea ez dagokio irakasleari bakarrik**: [ikastetxeari proposa diezaioke](#proteccion-datos). Kode batek edo zerrendako zenbaki batek ere ez ditu datuak anonimo bihurtzen, norenak diren jakin badaiteke.

Aplikazioa sortzeko eta probatzeko, beti [datu asmatuak](material.html#hoja) erabiltzen dira. Erabili aurretik, AAri [zer datu eskatzen dituen eta nora doazen berrikusteko](#privacidad) eskatzen zaio.

::: plegado Ikasleen lana jasotzea {#recoger}
Ez da datu-baserik behar. Amaitzean, aplikazioak laburpen bat erakusten du, eta ikasle bakoitzak ikasgela birtualean entregatzen du; han badakigu nor den nor.

1. AAri eskatzen zaio, adibidez: «Amaitzean, erakutsi laburpen bat erantzunekin eta saiakerekin, eta jarri botoi bat PDFn gordetzeko edo inprimatzeko. Ez eskatu izenik, eta ez bidali ezer internetera».
2. Erabiliko diren gailuetan probatzen da. Botoiak gailuren batean ez badu funtzionatzen, laburpenaren pantaila-argazki batek balio du.
3. Moodlen edo Classroomen, fitxategiak entregatzeko aukera ematen duen zeregin bat sortzen da, eta ikasle bakoitzak berea eransten du han.

Zatikien ariketa batean, adibidez, laburpenak erakuts dezake zein ariketatan behar izan den bigarren aukera bat, eta horren arabera erabakitzen da zer errepasatu. Irakaslearentzako informazioa da, ez aplikazioak jarritako nota bat.
:::

::: plegado Entrega zifratuak OpenWorksheetsekin jasotzea {#entregas-cifradas}
OpenWorksheets programa librea da, gida honen egile berarena, eta PDF bat edo irudi bat fitxa interaktibo bihurtzen du. Programak ez ditu erantzunak jasotzen: ikasle bakoitzak bereak bidaltzen dizkio irakasleari, hobe ikasgela birtualaren bidez.

1. Fitxa [editorean](https://openworksheets.github.io/editor.html) irekita dagoela, «Fitxategia», «Fitxaren ezarpenak» eta «Pribatutasuna eta segurtasuna» sakatzen dira.
2. «Ikasleen emaitzak dituen entrega-fitxategia zifratu» markatzen da, pasahitz luze bat idazten da «Zifratzeko pasahitza» laukian, eta «Gorde» sakatzen da. Urrats hau gabe, entregak ez dira zifratuta bidaltzen.
3. Pasahitza toki seguru batean apuntatzen da. Galtzen bada, entregak ezin dira berreskuratu.
4. Ondoren, fitxa «Fitxategia» menutik gordetzen da, eta fitxategia Google Drivera igotzen da. Han edonork ireki ahal izango duenez, fitxak ez du izan behar ikasleen izenik, ezta bestelako daturik ere. Driven, esteka duen edonorekin partekatzen da, eta esteka hori kopiatzen da. Editorean, «Partekatu» sakatzen da (goian eskuineko ikono bat), esteka itsasten da, eta «Esteka sortu» sakatzen da. Hortik ateratzen den esteka ematen zaie ikasleei.
5. Jasotako entregak [entregen orrian](https://openworksheets.github.io/entregas.html) irekitzen dira, «Entrega-fitxategiak ireki» botoiarekin eta pasahitzarekin. Puntuazioa eta erantzunak agertzen dira.

{{captura:openworksheets-menu.webp|OpenWorksheetsen editorea, «Archivo» menua irekita eta «Ajustes de la ficha» nabarmenduta|OpenWorksheets: ezarpenak «Fitxategia» menuan daude (irudian, «Archivo»).}}

{{captura:openworksheets-cifrar.webp|Fitxaren ezarpenak OpenWorksheetsen, «Privacidad y seguridad» atalean, entregak zifratzeko laukitxoa eta pasahitza nabarmenduta|OpenWorksheets: laukitxoa markatzean, pasahitza idazteko tokia agertzen da.}}

{{captura:openworksheets-compartir.webp|OpenWorksheetsen «Compartir con el alumnado» panela, «URL pública de la ficha» laukia eta «Generar enlace» botoia nabarmenduta|OpenWorksheets: «Partekatu» ikonoak («Compartir») panel hau irekitzen du. Google Driveko esteka itsatsi eta ikasleentzakoa sortzen da.}}

{{captura:openworksheets-entregas.webp|OpenWorksheetsen entregen orria, «Abrir archivos de entrega (.owsub)» botoia nabarmenduta|OpenWorksheets: botoi honekin irekitzen dira ikasleek bidalitako fitxategiak.}}

Zifratzeak eragozten du beste batzuek erantzunak irakurtzea, baina ez du frogatzen nork idatzi dituen: ezagutza teknikoak dituen pertsona batek entrega faltsu bat presta lezake.
:::

::: plegado Kalkulu-orri bat erabiltzen bada {#hoja-datos}
Googleren kalkulu-orrietan, webean argitaratzeko aukerak ([«Publicar en la Web»](https://support.google.com/docs/answer/183965?hl=es), gaztelaniaz) orria edonoren bistan utz dezake. Ez da ikasleen datuekin erabiltzen, inongo formatutan, ezta CSVn ere; CSVa taulako datu guztiak dituen fitxategi bat da.

[Apps Script](https://developers.google.com/apps-script/guides/web) Googlek bere dokumentuak programatzeko duen sistema da. Harekin, kalkulu-orriak pribatua izaten jarrai dezake: programak jabearen baimenarekin irekitzen du. Horregatik, AAri galdetzen zaio nork irakur ditzakeen datuak aplikazioaren bidez, nork idatz dezakeen eta norbaitek datu faltsuak bidal ditzakeen. Datu asmatuekin probatzen da.
:::

::: plegado Gehiago jakiteko: zer dioen datuen babesak {#proteccion-datos}
Espainian, Datuak Babesteko Espainiako Agentziak (AEPD) 2026ko azaroan argitaratutako [hezkuntza-esparrurako gidak](https://www.aepd.es/guias/guia-proteccion-datos-ambito-educativo.pdf) dio irakasle batek bere eskumenak gainditzen dituela, ikasgelan plataforma digitalak erabiltzea bere kabuz erabakitzen badu legezko baldintzak bete gabe. Baldintza horiek tratamenduaren arduradunak ezartzen ditu, hau da, datuen erabileraz legearen aurrean erantzuten duenak.

AEPDk azaltzen duenez, izenaren ordez kode bat duten datuak ere [legeak babestuta daude](https://www.aepd.es/prensa-y-comunicacion/blog/anonimizacion-y-seudonimizacion). Beste herrialdeetan, bertako arauak kontsultatu behar dira.
:::

## Pribatutasuna eta kontrola {#privacidad}

Argitaratutako aplikazio bat tokia kudeatzen duen enpresaren edo erakundearen esku geratzen da. **Datu pertsonalik bidaltzen ez badu, arriskua txikia da. Izenak, erantzunak edo notak zerbitzari batera bidaltzen baditu, ikastetxeak baimendutakoa izan behar du**, inoiz ez edozein webgune. Zerbitzaria datuak jasotzen dituen eta internetera konektatuta dagoen ordenagailu bat da. Ikasleen datuak behar badira, komeni da aurretik [zer aukera dauden](#datos) ikustea.

**Inongo tokiren mende ez egoteko, komeni da beti fitxategien kopia bat ordenagailuan gordetzea.** Enpresak baldintzak aldatzen baditu edo ixten badu, aplikazioa beste toki batera eraman daiteke.

Aplikazioak berak ere datuak bidal ditzake oharkabean, adibidez beste webgune batzuetako letra-tipoak, bideoak edo kontagailuak kargatzean. Argitaratu aurretik, AAri berrikusteko eskatzen zaio. AAk gakoak ere bilatzen ditu: zerbitzu bat erabiltzeko pasahitzen antzekoak dira, eta ez dira argitaratu behar.

{{prompt:revisar-privacidad}}

::: plegado Gehiago jakiteko: zer dakien toki bakoitzak sartzen denari buruz {#que-sabe}
- **Aplikazioa sortzeko erabili den txatbotaren edo webgunearen esteka.** Hor da kontrola txikiena: enpresak erabakitzen du zenbat denboran ibiliko den eta nork ireki dezakeen. Kontu bat eskatzen badu, gainera, badaki nor sartzen den. Aplikazioak AA erabiltzen badu, bertan idazten dena ere jasotzen du.
- **Ikasgela birtuala.** Hor da kontrola handiena, ikastetxeak edo hezkuntza-administrazioak kudeatzen badu: datuak bertan geratzen dira eta baimendutako pertsonak bakarrik sartzen dira.
- **Classroom eta Google Sites.** Fitxategiak Googlen geratzen dira. Komeni da ikastetxeko kontua erabiltzea eta ikasleen daturik ez eskatzea.
- **GitHub Pages, Netlify eta Cloudflare Pages.** Estatu Batuetako enpresenak dira; GitHub Microsoftena da. Ikasleek ez dute izena eman behar, baina enpresak bisita bakoitzaren IP helbidea jasotzen du, eta [GitHubek segurtasunagatik gordetzen du](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages). Edonork kopia dezake argitaratzen dena, eta ezabatzean kopia horiek ez dira desagertzen.
- **Codeberg Pages.** Alemaniako elkarte batena da, eta [IP helbidea moztu egiten du](https://codeberg.org/codeberg/org/src/branch/main/PrivacyPolicy.md) bere erregistroetan. Hori ere publikoa da.
- **Visor Web-ZIP.** Fitxategia igo den hodeian geratzen da, eta hodei horrek jasotzen du bisita bakoitza. Gainera, haren helbidea bitarteko zerbitzuetatik igaro daiteke; beraz, ez du datu pertsonalik izan behar.
:::

## Esteka eman aurretik

::: plegado Lizentzia gehitzea eta AAren erabilera aitortzea
Aplikazioaren oinak adierazi behar du nork egin duen, zer [lizentziarekin](ayuda:licencia) berrerabil daitekeen eta AArekin sortu dela.

{{prompt:licencia}}
:::

::: plegado Beste irakasleei ezagutaraztea {#darla-a-conocer-a-otros-docentes}
[Vibe Coding Educativo](https://vibe-coding-educativo.github.io/) komunitateak bere kideen aplikazioak biltzen ditu [baliabideen biltegian](https://vibe-coding-educativo.github.io/app_edu/). [Bi baldintza](https://vibe-coding-educativo.github.io/app_edu/ayuda.html) daude: aplikazioak doakoa izan behar du, ordainpeko bertsiorik gabe, eta haren kodeak [lizentzia irekia](ayuda:licencia) izan behar du. Horregatik, bidali aurretik [lizentzia eta AAren erabilera gehitzen dira](#anadir-la-licencia-y-el-uso-de-ia).

1. Aplikazioa argitaratzen da, eta esteka [leiho pribatu](#probar-el-enlace-antes-de-darlo) batean konturik eskatu gabe irekitzen dela egiaztatzen da.
2. Komunitatearen [Telegram taldean](https://t.me/vceduca) sartzen da.
3. Esteka [Bot de IA Educativa](https://t.me/IAEducativa_bot) izeneko botari bidaltzen zaio, hori ere Telegramen. Botak aplikazioa irakurri eta haren fitxa prestatzen du.
4. Fitxa berrikusi eta oniritzia ematen zaio. Orduan argitaratzen da biltegian.

Geroago aldatzeko edo kentzeko, «/misrecursos» idazten zaio botari.
:::
