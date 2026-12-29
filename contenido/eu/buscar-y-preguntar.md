paso: 0
titulo: Bilatu eta galdetu
entrada: Nola eskatu AAri sinonimoak ulertzen dituen bilatzaile bat eta zer den RAG bat, Gemini Notebook adibidetzat hartuta.

## Zer behar den kasu bakoitzean {#elegir}

- **Webgune bateko fitxa, jarduera edo baliabide askoren artean zerbait aurkitzea**: [sinonimoak ulertzen dituen bilatzaile bat](#sinonimos). Dagoen lekura eramaten du.
- **Dokumentu batzuei galdetu eta idatzitako erantzun bat jasotzea**: [RAG bat](#rag). Gemini Notebookek egiten du jada, ezer sortu gabe.
- **Aplikazio propio batek dokumentu batzuetan oinarrituta erantzutea**: [RAG propio bat](#propio). Zailena da, eta ia inoiz ez da behar.

## Sinonimoak ulertzen dituen bilatzaile bat {#sinonimos}

Bilatzaile soil batek hitz zehatzak baino ez ditu aurkitzen. Fitxa baten izenburua «Txanden zozketa» bada, «norbait ausaz aukeratu» idazten duenak ez du ikusten, eta ez dagoela pentsatzen du.

AAk konpon dezake, gauza bera esan nahi duten hitzen zerrenda batekin eta jendeak egingo lituzkeen galderekin. Dena orriaren barruan doa: ez da zerbitzaririk edo konturik behar, eta idazten dena ez da inora bidaltzen. Gida honetako bilatzaileak horrela funtzionatzen du.

1. **Nork bilatuko duen eta orain zer gertatzen den kontatzea.** Adibidez: «Webgune honetako bilatzaileak fitxak aurkitzea nahi dut, beste hitz batzuekin, tilderik gabe edo akatsen batekin idatzita ere. Pentsatu nola eskatuko lukeen izenburua ezagutzen ez duen norbaitek. Idazten dena ezin da orritik atera».
2. **Probatzeko eskatzea.** «Asmatu jendeak egingo lituzkeen moduko hogei bilaketa, probatu eta erakutsi huts egiten dutenak».
3. **Beste pertsona batekin probatzea.** Zer aurkitu behar duen esaten zaio, izenburua esan gabe, eta zer idazten duen begiratzen da. Aurkitzen ez duena AAri kontatzen zaio: «"Nori tokatzen zaio" idatzi du eta zozketa ez da agertzen».

Fitxa berri bat gehitzean, haren sinonimoak ere eskatu behar zaizkio.

::: plegado Sinonimoen zerrenda nahikoa ez denean {#significado}
Milaka testurekin, edo egunero aldatzen badira, zaila da hitz guztiak aurreikustea. Bada beste modu bat, **esanahiaren araberako bilaketa**: AA eredu batek galderak esan nahi duena eta testu bakoitzak dioena alderatzen ditu, inolako zerrendarik gabe.

Trukean, eredu hori deskargatu edo zerbitzari bat izan behar da. Ikasgela edo ikastetxe baten webgunerako ez du merezi izaten. Zalantzarik izanez gero, AAri galdetzen zaio: «Hirurehun bat testu ditut. Nahikoa ditut sinonimoak edo esanahiaren arabera bilatu behar dut? Esan zer aldatzen den orria erabiltzen duenarentzat eta zer mantendu beharko nukeen nik».
:::

## Dokumentu batzuei galdetzea: zer den RAG bat {#rag}

Adibiderik ezagunena **[Gemini Notebook](https://notebook.google.com/)** da, lehen NotebookLM izena zuena. Dokumentu batzuk ematen zaizkio, galdera bat egiten zaio eta haietan oinarrituta erantzuten du, jatorrizko zatira eramaten duten aipuekin.

Dokumentu asko daudenean, [galdera horretarako garrantzitsuena ateratzen du, eta horrekin prestatzen du erantzuna](https://support.google.com/gemininotebook/answer/16164461?hl=es). Hori da RAG bat: **lehenik bilatu eta gero erantzun**. Siglek, ingelesez, «berreskuratze bidez areagotutako sorkuntza» esan nahi dute.

{{esquema:rag}}

Hori jakiteak hobeto erabiltzen laguntzen du:

- **Galdera zehatz batek hobeto funtzionatzen du** orokor batek baino, bilaketak gehiago asmatzen duelako.
- **Ez aurkitzeak ez du frogatzen ez dagoenik.** Beste hitz batzuekin galde daiteke.
- **Zenbatzea edo dena errepasatzea da okerren egiten duena.** «Zenbat aldiz hitz egiten da mugikorrei buruz?» galdetuta, baliteke aurkitu dituen zatiak bakarrik zenbatzea.
- **Oker ere badabil batzuetan.** Erantzun bat ontzat eman aurretik, aipua ireki eta irakurri egiten da.

Dokumentuak Googleren zerbitzarietara igotzen dira: ez dute ikasleen daturik izan behar, eta erabiltzeko eskubidea eduki behar da.

## Noiz behar den propio bat {#propio}

Ia beti nahikoa da Gemini Notebook. Koadernoa [esteka batekin parteka daiteke](https://support.google.com/gemininotebook/answer/16322204?hl=es), eta esteka hori aplikazioan edo webgunean jartzen da. Irekitzen duenak Googleko kontu bat behar du.

RAG propio batek bi kasutan du zentzua: dokumentuak ordenagailutik atera ezin badira edo erantzunak aplikazioaren barruan agertu behar badu. Hasi aurretik, komeni da AArekin hitz egitea:

«Ikastetxeko arauak eta dokumentuak PDFn ditut, eta haiei galderak egin ahal izatea nahi dut. Haiek diotenarekin bakarrik erantzun behar du, dokumentua eta orrialdea adierazi, eta ez badago, ez dakiela esan. Ez egin ezer oraindik: esan nahikoa dudan Gemini Notebookekin, zer irabaziko nukeen propio batekin, zenbat kostatuko litzatekeen hilean eta nora joango liratekeen dokumentuak».

Gero sortzen bada, hiru gauza zaindu behar dira:

- **Erantzuna AA batek idazten du**, eta zerbitzu hori erabileraren arabera ordaintzen da normalean. Aplikazioa edonorentzat irekita badago, gastua ere bai: muga bat jarri behar da.
- **Zerbitzu horren gakoa ezin da orrian joan**, edonork kopiatu ahal izango lukeelako. Gakoa gordeko duen zerbitzari bat behar da.
- **Erantzuna ezaguna duten galderekin probatu behar da**, eta dokumentuetan ez dagoen batekin ere bai, hori onartzen duen edo asmatu egiten duen ikusteko.

Nahikoa bada zatia aurkitzea, idatzitako erantzunik gabe, aski da [bilatzaile bat](#sinonimos): errazagoa da, ez du ezer kostatzen eta ez du erantzunik asmatzen.
