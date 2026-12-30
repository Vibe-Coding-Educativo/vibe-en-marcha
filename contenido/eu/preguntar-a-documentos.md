paso: 0
titulo: Dokumentu batzuei galdetzea (RAG)
entrada: Zer den RAG bat, zer behar duen funtzionatzeko eta noiz merezi duen bat sortzea.

## Zer den RAG bat {#rag}

RAG bat dokumentu jakin batzuetan oinarrituta galderei erantzuten dien programa bat da: ikastetxe bateko arauak, apunte batzuk edo talde baten aktak izan daitezke dokumentu horiek. **Lehenik bilatu eta gero erantzuten du**: galderari buruzko zatiak aurkitzen ditu, AA bati pasatzen dizkio, eta AAk haiekin idazten du erantzuna. Ondo eginda badago, gauza bakoitza nondik ateratzen den adierazten du.

Horrela egiten da, AA batek testu kopuru mugatua baino ezin duelako irakurri aldi bakoitzean. Orrialde gutxi batzuk badira, nahikoa da txatean osorik ematea; ehunka dokumenturekin, zer eman aukeratu behar da. Siglek, ingelesez, «berreskuratze bidez areagotutako sorkuntza» esan nahi dute.

{{esquema:rag}}

## Zer behar duen funtzionatzeko {#piezas}

Bost pieza ditu. Lehenengo hirurak lehen galderaren aurretik prestatzen dira; beste biek norbaitek galdetzen duen bakoitzean egiten dute lan.

- **Dokumentuak, irakur daitekeen testuan.** Eskaneatutako PDF bat orrialdearen argazki bat da, eta letrak ezagutu behar dira. Programa batzuek beren kabuz egiten dute; bestela, AAri eska dakioke. Egiaztatzeko, dokumentu horretan dagoen zerbaiti buruz galdetzen da. Dokumentu bat zaharkituta edo gaizki irakurrita badago, erantzuna ere gaizki aterako da.
- **Zatiak.** Dokumentu bakoitza zatitan banatzen da, adibidez paragrafo batzuetakoetan, eta zati bakoitza zein dokumentutatik eta orrialdetatik ateratzen den idazten da. Horrela, gero aipua jar daiteke.
- **Aurkibidea.** Liburu baten aurkibidearen antzekoa da, baina zati bakoitzak esan nahi duenaren arabera antolatuta dago, eta ez hitzen arabera bakarrik. Horregatik, «mugikorrei» buruz galdetzean, «telefonoak» dioen arau bat aurki dezake. Dokumentu bat aldatzen denean, aurkibidea eguneratu egin behar da.
- **Bilatzailea.** Galdera aurkibidearekin alderatzen du, eta antz handiena duten zati gutxi batzuk aukeratzen ditu.
- **Idazten duen AA.** Galdera eta zati horiek jasotzen ditu, jarraibide hauekin: haiekin bakarrik erantzutea, haiek aipatzea eta, erantzuna hor ez badago, ez dakiela esatea.

Idazten duen AAk bilatzaileak pasatu diona bakarrik ikusten du. Horregatik, erantzun bat txarra denean, akatsa lehenagokoa izan daiteke: dokumentua gaizki irakurri zen, zatia behar ez zen lekutik moztu zen edo bilatzaileak beste bat aukeratu zuen.

::: plegado Gehiago jakiteko: nola bilatzen den esanahiaren arabera
Beste AA eredu batek zati bakoitza zenbaki-zerrenda bihurtzen du, eta zerrenda horrek zatiak esan nahi duena adierazten du. Galderarekin gauza bera egiten da, eta zenbaki antzekoenak dituzten zatiak aukeratzen dira. Ingelesez, zerrenda horiei «embeddings» esaten zaie.

Esanahiaren araberako bilaketak datu zehatz bati ihes egiten utz diezaioke, hala nola kode bati edo artikulu baten zenbakiari. Horregatik, betiko hitz-bilaketarekin konbinatu ohi da.

Zatiak nondik mozten diren ere garrantzitsua da. Zati batek «kasu horretan, familiari jakinaraziko zaio» badio eta kasua aurreko zatian bazegoen, ez da ulertzen. Hori saihesteko, zati bakoitzean aurrekoaren amaieraren pixka bat errepika daiteke.
:::

## Nola erabili hobeto {#utilizar}

- **Galdera zehatz batek hobeto funtzionatzen du** orokor batek baino, bilaketak gehiago asmatzen duelako.
- **Ez aurkitzeak ez du frogatzen ez dagoenik.** Beste hitz batzuekin galde daiteke.
- **Zenbatzea edo dena errepasatzea da okerren egiten duena.** «Zenbat aldiz hitz egiten da mugikorrei buruz?» galdetuta, baliteke aurkitu dituen zatiak bakarrik zenbatzea.
- **Oker ere badabil batzuetan.** Erantzun bat ontzat eman aurretik, aipua ireki eta irakurri egiten da.

Programa interneteko zerbitzu bat bada, dokumentuak hura eskaintzen duen enpresari bidaltzen zaizkio: ez dute ikasleen daturik izan behar, eta erabiltzeko eskubidea eduki behar da.

## Noiz behar den propio bat {#propio}

Badira pieza horiek guztiak muntatuta dituzten programak: dokumentuak igo eta galdetu egiten da. Bi adibide:

- **[Gemini Notebook](https://notebook.google.com/)**, lehen NotebookLM izena zuena. Koadernoa [esteka batekin parteka daiteke](https://support.google.com/gemininotebook/answer/16322204?hl=es), eta esteka hori aplikazioan edo webgunean jartzen da. Irekitzen duenak Googleko kontu bat behar du; ikastetxekoa bada, [kontua administratzen duenak programa aktibatuta eduki behar du](https://support.google.com/gemininotebook/answer/16164461?hl=es).
- **Clauderen proiektuak.** Material gutxi dagoenean, AAk osorik irakurtzen du, baita doako kontuetan ere. Asko dagoenean, zatiak bilatzen ditu, baina [ordainpeko planetan bakarrik](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Propio batek hiru kasutan du zentzua: dokumentuak ordenagailutik atera ezin badira, erantzunak aplikazioaren barruan agertu behar badu edo agente batek lanean ari dela kontsultatu behar baditu. Hasi aurretik, komeni da AArekin hitz egitea, adibidez honela:

«Ikastetxeko arauak eta dokumentuak PDFn ditut, eta haiei galderak egin ahal izatea nahi dut. Haiek diotenarekin bakarrik erantzun behar du, dokumentua eta orrialdea adierazi, eta ez badago, ez dakiela esan. Ez egin ezer oraindik: esan balio didan hori egiten duen programa batek, zer irabaziko nukeen propio batekin, doan egin daitekeen eta nora joango liratekeen dokumentuak».

Gero sortzen bada, hiru gauza zaindu behar dira:

- **Erantzuna AA batek idazten du.** Ordenagailuan instalatutako bat izan daiteke: ez du ezer kostatzen eta ez ditu dokumentuak inora bidaltzen, baina ordenagailu indartsua behar du eta okerrago erantzun ohi du. Interneteko zerbitzu bat bada, doako zati bat izan dezake; hortik aurrera erabileraren arabera ordaintzen da, eta komeni da muga bat jartzea.
- **Interneteko zerbitzu bat erabiltzen bada, haren gakoa ezin da orrian joan**, edonork kopiatu ahal izango lukeelako. Gakoa gordeko duen zerbitzari bat behar da.
- **Erantzuna ezaguna duten galderekin probatu behar da**, eta dokumentuetan ez dagoen batekin ere bai, hori onartzen duen edo asmatu egiten duen ikusteko.

Nahikoa bada zatia aurkitzea, idatzitako erantzunik gabe, aski da [bilatzaile bat](buscador.html): errazagoa da, ez du ezer kostatzen eta ez du erantzunik asmatzen.

## Agenteek kontsulta dezaten {#agentes}

Ordenagailuan lan egiten duen [agente](paso-5.html) batek karpeta bateko fitxategiak ireki eta haietan hitzak bila ditzake. Gutxi badira, ez da beste ezer behar. Ehunka dokumenturekin denbora gehiago behar du, eta beste hitz batzuekin esandakoak ihes egiten dio.

Konponbidea esanahiaren arabera bilatzen duen eta agenteak erabil dezakeen bilatzaile bat da. Horrela, jarduera bat prestatzean, lehenik gordetako gidetan, arauetan eta materialetan bilatzen du, eta gauza bakoitza zein dokumentutatik eta orrialdetatik ateratzen den esaten du. Zuzenean galdetzeko ere balio du.

Honela eska dakioke:

«Dokumentu asko ditut karpeta honetan, eta nirekin lan egiten duzunean kontsultatzea nahi dut. Prestatu bilatzaile bat, beste hitz batzuekin esandakoa ere aurkituko duena, nire ordenagailuan eta kosturik gabe funtzionatuko duena, eta dokumentuak gehitzen ditudanean eguneratuko dena. Idatzi zure jarraibideetan interneten bilatu aurretik erabiltzeko eta dokumentua eta orrialdea aipatzeko. Egin aurretik, azaldu zer instalatuko duzun».

Bilatzaileak osorik ordenagailuan funtziona dezake, baina **aurkitzen dituen zatiak agenteak irakurtzen ditu**, eta horrek ia beti esan nahi du agentea eskaintzen duen enpresari bidaltzea. Karpeta horretan ez da ikasleen daturik egon behar.
