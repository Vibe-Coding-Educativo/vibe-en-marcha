paso: 0
titulo: Dokumentu batzuei galdetzea (RAG)
entrada: Zer den RAG bat, Gemini Notebook adibidetzat hartuta, eta noiz merezi duen bat sortzea.

## Zer den RAG bat {#rag}

Adibiderik ezagunena **[Gemini Notebook](https://notebook.google.com/)** da, lehen NotebookLM izena zuena. Dokumentu batzuk ematen zaizkio, galdera bat egiten zaio eta haietan oinarrituta erantzuten du, jatorrizko zatira eramaten duten aipuekin.

Dokumentu asko daudenean, [galdera horretarako garrantzitsuena ateratzen du, eta horrekin prestatzen du erantzuna](https://support.google.com/gemininotebook/answer/16164461?hl=es). Hori da RAG bat: **lehenik bilatu eta gero erantzun**. Siglek, ingelesez, «berreskuratze bidez areagotutako sorkuntza» esan nahi dute.

{{esquema:rag}}

## Nola erabili hobeto {#utilizar}

- **Galdera zehatz batek hobeto funtzionatzen du** orokor batek baino, bilaketak gehiago asmatzen duelako.
- **Ez aurkitzeak ez du frogatzen ez dagoenik.** Beste hitz batzuekin galde daiteke.
- **Zenbatzea edo dena errepasatzea da okerren egiten duena.** «Zenbat aldiz hitz egiten da mugikorrei buruz?» galdetuta, baliteke aurkitu dituen zatiak bakarrik zenbatzea.
- **Oker ere badabil batzuetan.** Erantzun bat ontzat eman aurretik, aipua ireki eta irakurri egiten da.

Dokumentuak Googleren zerbitzarietara igotzen dira: ez dute ikasleen daturik izan behar, eta erabiltzeko eskubidea eduki behar da.

## Noiz behar den propio bat {#propio}

Ia beti nahikoa da Gemini Notebook. Koadernoa [esteka batekin parteka daiteke](https://support.google.com/gemininotebook/answer/16322204?hl=es), eta esteka hori aplikazioan edo webgunean jartzen da. Irekitzen duenak Googleko kontu bat behar du.

RAG propio batek hiru kasutan du zentzua: dokumentuak ordenagailutik atera ezin badira, erantzunak aplikazioaren barruan agertu behar badu edo agente batek lanean ari dela kontsultatu behar baditu. Hasi aurretik, komeni da AArekin hitz egitea:

«Ikastetxeko arauak eta dokumentuak PDFn ditut, eta haiei galderak egin ahal izatea nahi dut. Haiek diotenarekin bakarrik erantzun behar du, dokumentua eta orrialdea adierazi, eta ez badago, ez dakiela esan. Ez egin ezer oraindik: esan nahikoa dudan Gemini Notebookekin, zer irabaziko nukeen propio batekin, doan egin daitekeen eta nora joango liratekeen dokumentuak».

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
