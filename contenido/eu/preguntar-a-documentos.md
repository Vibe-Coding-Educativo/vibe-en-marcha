paso: 0
titulo: Dokumentu batzuei galdetzea (RAG)
entrada: Bilatzaile propio bat, agenteek erantzun aurretik dokumentuak kontsulta ditzaten.

## Zer den RAG bat {#rag}

RAG batek dokumentu batzuetan bilatzen du, eta aurkitzen duenarekin erantzuten du. Dokumentuak ikastetxe bateko arauak, apunte batzuk edo talde baten aktak izan daitezke. **Lehenik bilatu eta gero erantzuten du**: galderari buruzko zatiak aurkitzen ditu, beste hitz batzuekin esanda badaude ere, eta AA batek erantzuna idazten du eta nondik ateratzen den adierazten du. Siglek, ingelesez, «berreskuratze bidez areagotutako sorkuntza» esan nahi dute.

{{esquema:rag}}

Orrialde gutxi batzuk badira, ez da RAGik behar: nahikoa da txatean eranstea eta galdetzea.

## Agenteentzako bilatzaile propio bat {#agentes}

Ordenagailuan lan egiten duen [agente](paso-5.html) batek fitxategiak ireki eta haietan hitzak bila ditzake. Ehunka dokumenturekin denbora gehiago behar du, eta ez du aurkitzen beste modu batera esanda dagoena. RAG batekin bere bilatzailea du: jarduera bat prestatzean, lehenik gordetako gidak, arauak eta materialak kontsultatzen ditu, eta gauza bakoitza nondik ateratzen den esaten du.

Zuzenean galdetzeko ere balio du. Agenteari «Zer diote arauek txangoetako mugikorrei buruz?» galdetzen zaio, eta hark bilatu eta erantzun egiten du.

## Nola eskatu AAri {#pedir}

[Ordenagailuan](paso-3.html) lan egiten duen programa batean eskatzen da: adibidez, Antigravity, ChatGPT (**Codex** atalean) edo Claude (**Code** fitxan, ordainpeko harpidetzarekin). Hau idazten da: **«RAG bat muntatu nahi dut nire dokumentuekin»**, eta non dauden esaten da. Ez da beharrezkoa lekuz aldatzea edo biltzea: karpeta batean edo batzuetan egon daitezke. AAk behar duena galdetzen du, RAGa prestatzen du eta nola erabiltzen den azaltzen du.

Eginda dagoenean, hau esan dakioke: «Kontsultatu nirekin lan egiten duzun guztietan». Eta dokumentuak gehitzen badira: «Eguneratu RAGa».

Probatzeko, erantzuna ezaguna duen zerbait eta dokumentuetan ez dagoen zerbait galdetzen dira. Huts egiten badu, kontatu egiten zaio: «Txangoei buruz galdetu diot eta jantokiko arauarekin erantzun du».

**Karpetek ez dute ikasleen daturik izan behar.** RAGa ordenagailuan egon arren, AAk aurkitzen dituen zatiak irakurtzen ditu, eta horrek ia beti esan nahi du AA eskaintzen duen enpresari bidaltzea.

::: plegado Beste pertsona batzuek webgune batetik erabiliko badute
Hasieratik esaten da: «Irakasleek web-orri batetik erabiliko dute». Bi gauza aldatzen dira:

- **Gakoa.** Erantzuna interneteko zerbitzu batek idazten badu, zerbitzu horrek gako bat ematen du, pasahitz baten antzekoa. Ezin da orrian joan, [edonork kopiatu ahal izango lukeelako](https://aistudio.google.com/docs/api-key): zerbitzari bat behar da, hau da, gakoa gordeko duen eta internetera konektatuta dagoen ordenagailu bat. AAri galde dakioke: «Non gordetzen da gakoa, eta nork ikus lezake?».
- **Gastua.** Doako zati bat egon daiteke; hortik aurrera erabileraren arabera ordaintzen da, eta komeni da muga bat jartzea.

Zerbitzuaren baldintzak ere irakurri behar dira: zerbitzu batzuek doan bidaltzen zaiena beren produktuak hobetzeko erabiltzen dute. Adibidez, [Geminik norberaren aplikazioetarako duen zerbitzuaren baldintzek](https://aistudio.google.com/docs/terms) ez dituzte onartzen 18 urtetik beherakoei zuzendutako aplikazioak, eta ordainpeko modalitatea eskatzen dute Europako Esparru Ekonomikoko, Suitzako edo Erresuma Batuko pertsonek erabiliko badituzte.
:::

::: plegado Dokumentuak ordenagailutik atera ezin badira {#sin-salir}
AAri inolako dokumenturik eman aurretik esaten zaio: «Dokumentuak ezin dira nire ordenagailutik atera». Dena asmatutako dokumentuekin prestatzen da. Erantzuna ordenagailuan instalatutako AA batek idatz dezake: ez du erabileragatik kobratzen eta ez ditu dokumentuak bidaltzen, baina ordenagailu indartsua behar du eta okerrago erantzun ohi du. Benetako dokumentuak amaieran gehitzen dira, karpeta hori RAGa sortu duen programarekin ireki gabe.
:::

## Jada egiten duten programak {#propio}

Badira barruan RAG bat duten programak: dokumentuak igo eta galdetu egiten da. Dokumentuak programa eskaintzen duen enpresari bidaltzen zaizkio; beraz, horiek ere ez dute ikasleen daturik izan behar. Bi adibide:

- **[Gemini Notebook](https://notebook.google.com/)**, lehen NotebookLM izena zuena. Koadernoa [esteka batekin parteka daiteke](https://support.google.com/gemininotebook/answer/16322204?hl=es), eta esteka hori aplikazioan edo webgunean jartzen da. Irekitzen duenak Googleko kontu bat behar du; ikastetxekoa bada, [kontua administratzen duenak programa aktibatuta eduki behar du](https://support.google.com/gemininotebook/answer/16164461?hl=es).
- **Clauderen proiektuak.** Material gutxi dagoenean, AAk osorik irakurtzen du, baita doako kontuetan ere. Asko dagoenean, zatiak bilatzen ditu, baina [ordainpeko planetan bakarrik](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Propio batek zentzua du agenteek kontsultatu behar badute, dokumentuak ordenagailutik atera ezin badira edo erantzunak aplikazio baten barruan agertu behar badu.

## Nola erabili hobeto {#utilizar}

- **Galdera zehatz batek hobeto funtzionatzen du** orokor batek baino, bilaketak gehiago asmatzen duelako.
- **Ez aurkitzeak ez du frogatzen ez dagoenik.** Beste hitz batzuekin galde daiteke.
- **Zenbatzea edo dena errepasatzea da okerren egiten duena.** «Zenbat aldiz hitz egiten da mugikorrei buruz?» galdetuta, baliteke aurkitu dituen zatiak bakarrik zenbatzea.
- **Oker ere badabil batzuetan.** Erantzun bat ontzat eman aurretik, aipua ireki eta irakurri egiten da.

## Zer behar duen funtzionatzeko {#piezas}

AAk bost pieza hauek prestatzen ditu. Ezagutzeak haren proposamena ulertzen eta akats bat aurkitzen laguntzen du.

- **Dokumentuak**, irakur daitekeen testuan. Eskaneatutako PDF bat argazki bat da, eta aurretik letrak ezagutu behar dira; AAri eska dakioke.
- **Zatiak**: dokumentu bakoitza zatitan banatzen da, eta zati bakoitza zein orrialdetatik ateratzen den idazten da.
- **Aurkibidea**, zatiak esan nahi dutenaren arabera antolatzen dituena. Horrela, «mugikorrei» buruz galdetzean, «telefonoak» dioen arau bat aurki dezake. Dokumentu bat aldatzen denean, aurkibidea eguneratu egin behar da.
- **Bilatzailea**, galderaren antz handiena duten zatiak aukeratzen dituena.
- **Idazten duen AA**, zati horiekin bakarrik erantzuten duena.

Erantzun bat txarra bada, akatsa idatzi aurrekoa izan daiteke: dokumentua gaizki irakurri zen, zatia behar ez zen lekutik moztu zen edo bilatzaileak beste bat aukeratu zuen.

::: plegado Gehiago jakiteko: nola bilatzen den esanahiaren arabera
Beste AA eredu batek zati bakoitza zenbaki-zerrenda bihurtzen du, eta zerrenda horrek zatiak esan nahi duena adierazten du. Galderarekin gauza bera egiten da, eta zenbaki antzekoenak dituzten zatiak aukeratzen dira. Ingelesez, zerrenda horiei «embeddings» esaten zaie.

Esanahiaren araberako bilaketak datu zehatz bati ihes egiten utz diezaioke, hala nola kode bati edo artikulu baten zenbakiari. Horregatik, betiko hitz-bilaketarekin konbinatu ohi da.

Zatiak nondik mozten diren ere garrantzitsua da. Zati batek «kasu horretan, familiari jakinaraziko zaio» badio eta kasua aurreko zatian bazegoen, ez da ulertzen. Hori saihesteko, zati bakoitzean aurrekoaren amaieraren pixka bat errepika daiteke.
:::
