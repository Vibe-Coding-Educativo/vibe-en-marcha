paso: 0
titulo: Dokumentu batzuei galdetzea (RAG)
entrada: Zer den RAG bat, nola eskatu bat AAri eta zein programak egiten duten jada.

## Zer den RAG bat {#rag}

RAG bat dokumentu jakin batzuetan oinarrituta galderei erantzuten dien programa bat da: ikastetxe bateko arauak, apunte batzuk edo talde baten aktak izan daitezke dokumentu horiek. **Lehenik bilatu eta gero erantzuten du**: galderari buruzko zatiak aurkitzen ditu, eta AA batek haiekin idazten du erantzuna. Ondo eginda badago, gauza bakoitza nondik ateratzen den adierazten du. Siglek, ingelesez, «berreskuratze bidez areagotutako sorkuntza» esan nahi dute.

{{esquema:rag}}

Orrialde gutxi batzuk badira, ez da RAGik behar: nahikoa da txatean eranstea eta galdetzea. Erabilgarria da AAk aldi berean guztiak irakurri ezin dituen adina dokumentu daudenean.

## Nola eskatu AAri {#pedir}

Ez da jakin behar barrutik nola egiten den. Azaldu behar da zer dokumentu dauden, nork galdetuko duen eta nolakoak izan behar duten erantzunek. Erosoena karpeta batekin lan egiten duen programa bat da, [ordenagailuan](paso-3.html).

::: paso
### Dokumentuak biltzea

Karpeta berri batean kopiatzen dira, ikasleen daturik gabe: RAGa prestatzen duen AAk irakur ditzake, eta horrek ia beti esan nahi du AA hori eskaintzen duen enpresari bidaltzea. Erabiltzeko eskubidea ere eduki behar da. Ordenagailutik atera ezin badira, aurrera egin baino lehen komeni da [kasu horretan zer egin](#sin-salir) irakurtzea.
:::

::: paso
### Zer behar den azaltzea

[Karpeta programan irekitzen da](paso-3.html#abrir-la-carpeta), eta testu-koadroan honelako zerbait idazten da. Adibide bat da: datuen ordez, norberarenak jartzen dira.

```{=html}
<div class="copiable prompt"><p class="texto" tabindex="0">Karpeta honetan hirurogei bat PDF daude, nire ikastetxeko arauekin eta protokoloekin. Batzuk eskaneatuta daude, eta urtean behin aldatzen dira. Nire hitzekin galderak egin eta erantzuna jaso nahi dut: RAG bat. Nik bakarrik erabiliko dut, ordenagailu honetan. Dokumentuek diotenarekin bakarrik erantzun behar du, gauza bakoitza zein dokumentutatik eta orrialdetatik ateratzen den adierazi, eta erantzuna hor ez badago, ez dakiela esan. Ez dakit programatzen, eta nahiago dut dirurik ez kostatzea. Ez egin ezer oraindik: esan nahikoa dudan hori jada egiten duen programa batekin, zer proposatzen didazun, zer instalatu beharko litzatekeen, zenbat kostatuko litzatekeen eta nora bidaliko liratekeen dokumentuak. Galdetu falta zaizuna.</p><button type="button" class="copiar"><svg class="icono" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="14" height="14" x="8" y="8" rx="2" ry="2" /><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2" /></svg><span>Kopiatu prompta</span></button></div>
```

Hauek dira AAri gehien laguntzen dioten datuak:

- **Zer dokumentu diren**: zeri buruzkoak diren, zenbat dauden, zer formatutan dauden eta baten bat eskaneatuta dagoen.
- **Zenbatean behin aldatzen diren**, eguneratzea erraza izan dadin.
- **Nork galdetuko duen eta nondik**: pertsona bakar batek bere ordenagailuan edo hainbatek web-orri batetik. Horrek aldatzen du gehien emaitza.
- **Nola erantzun behar duen**: dokumentuekin bakarrik, aipuarekin eta aurkitzen ez duena onartuz.
- **Zer muga dauden**: zenbat gasta daitekeen eta dokumentuak interneteko zerbitzu batera bidal daitezkeen.
:::

::: paso
### Proposamenaz hitz egitea

AAk proposamen batekin erantzungo du, eta agian galderekin. Zerbait ulertzen ez bada, esan egiten zaio: «Azaldu hitz teknikorik gabe», «Ba al dago modu errazagorik?» edo «Zer egin beharko nuke nik dokumentu bat aldatzen den bakoitzean?». Proposamena egokia iruditzen denean, lau edo bost dokumenturekin hasteko eskatzen zaio, eta RAGa nola irekitzen den eta galderak non idazten diren azaltzeko.
:::

::: paso
### Erantzun ezaguneko galderekin probatzea

AAk esan bezala irekitzen da, eta erantzuna ezaguna duten hainbat galdera egiten dira, baita dokumentuetan erantzunik ez duen bat ere, hori onartzen duen edo erantzuna asmatzen duen ikusteko. Aipu bakoitza ireki eta alderatu egiten da. Huts egiten duena gertatu den bezala kontatzen da: «Txangoei buruz galdetu diot, eta jantokiko arauarekin erantzun du. Begiratu zergatik aukeratu duen zati hori, eta zuzendu». Ondo erantzuten duenean, gainerako dokumentuak gehitzeko eskatzen zaio.
:::

::: plegado Beste pertsona batzuek webgune batetik erabiliko badute
Hasieratik esaten da: «Irakasleek web-orri batetik erabiliko dute». Bi gauza aldatzen dira:

- **Gakoa.** Erantzuna interneteko zerbitzu batek idazten badu, zerbitzu horrek gako bat ematen du, pasahitz baten antzekoa. Ezin da orrian joan, [edonork kopiatu ahal izango lukeelako](https://aistudio.google.com/docs/api-key): zerbitzari bat behar da, hau da, gakoa gordeko duen eta internetera konektatuta dagoen ordenagailu bat. AAri galde dakioke: «Non gordetzen da gakoa, eta nork ikus lezake?».
- **Gastua.** Doako zati bat egon daiteke; hortik aurrera erabileraren arabera ordaintzen da, eta komeni da muga bat jartzea.

Zerbitzuaren baldintzak ere irakurri behar dira: zerbitzu batzuek doan bidaltzen zaiena beren produktuak hobetzeko erabiltzen dute. Adibidez, [Geminik norberaren aplikazioetarako duen zerbitzuaren baldintzek](https://aistudio.google.com/docs/terms) ez dituzte onartzen 18 urtetik beherakoei zuzendutako aplikazioak, eta ordainpeko modalitatea eskatzen dute Europako Esparru Ekonomikoko, Suitzako edo Erresuma Batuko pertsonek erabiliko badituzte.
:::

::: plegado Dokumentuak ordenagailutik atera ezin badira {#sin-salir}
AAri inolako dokumenturik eman aurretik esaten zaio, eta dena asmatutako dokumentuekin prestatzen da. Erantzuna ordenagailuan instalatutako AA batek idatz dezake: ez du erabileragatik kobratzen eta ez ditu dokumentuak bidaltzen, baina ordenagailu indartsua behar du eta okerrago erantzun ohi du. Benetako dokumentuak amaieran gehitzen dira, karpeta hori RAGa sortu duen programarekin ireki gabe.
:::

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

## Nola erabili hobeto {#utilizar}

- **Galdera zehatz batek hobeto funtzionatzen du** orokor batek baino, bilaketak gehiago asmatzen duelako.
- **Ez aurkitzeak ez du frogatzen ez dagoenik.** Beste hitz batzuekin galde daiteke.
- **Zenbatzea edo dena errepasatzea da okerren egiten duena.** «Zenbat aldiz hitz egiten da mugikorrei buruz?» galdetuta, baliteke aurkitu dituen zatiak bakarrik zenbatzea.
- **Oker ere badabil batzuetan.** Erantzun bat ontzat eman aurretik, aipua ireki eta irakurri egiten da.

## Jada egiten duten programak {#propio}

Badira pieza horiek guztiak dituzten programak: dokumentuak igo eta galdetu egiten da. Dokumentuak programa eskaintzen duen enpresari bidaltzen zaizkio; beraz, horiek ere ez dute ikasleen daturik izan behar. Bi adibide:

- **[Gemini Notebook](https://notebook.google.com/)**, lehen NotebookLM izena zuena. Koadernoa [esteka batekin parteka daiteke](https://support.google.com/gemininotebook/answer/16322204?hl=es), eta esteka hori aplikazioan edo webgunean jartzen da. Irekitzen duenak Googleko kontu bat behar du; ikastetxekoa bada, [kontua administratzen duenak programa aktibatuta eduki behar du](https://support.google.com/gemininotebook/answer/16164461?hl=es).
- **Clauderen proiektuak.** Material gutxi dagoenean, AAk osorik irakurtzen du, baita doako kontuetan ere. Asko dagoenean, zatiak bilatzen ditu, baina [ordainpeko planetan bakarrik](https://support.claude.com/en/articles/11473015-retrieval-augmented-generation-rag-for-projects).

Propio batek zentzua du dokumentuak ordenagailutik atera ezin badira, erantzunak aplikazio baten barruan agertu behar badu edo agente batek lanean ari dela kontsultatu behar baditu. Nahikoa bada zatia aurkitzea, idatzitako erantzunik gabe, aski da [bilatzaile bat](buscador.html): errazagoa da eta ez du erantzunik asmatzen.

## Agenteek kontsulta dezaten {#agentes}

Ordenagailuan lan egiten duen [agente](paso-5.html) batek karpeta bateko fitxategiak ireki eta haietan hitzak bila ditzake. Ehunka dokumenturekin denbora gehiago behar du, eta beste modu batera esandakoak ihes egiten dio. Horretarako balio du esanahiaren arabera bilatzen duen eta agenteak erabil dezakeen bilatzaile batek: jarduera bat prestatzean, agenteak lehenik gordetako gidetan, arauetan eta materialetan bilatzen du, eta gauza bakoitza nondik ateratzen den esaten du.

Honela eska dakioke:

«Dokumentu asko ditut karpeta honetan, eta nirekin lan egiten duzunean kontsultatzea nahi dut. Prestatu bilatzaile bat, beste hitz batzuekin esandakoa ere aurkituko duena, nire ordenagailuan eta kosturik gabe funtzionatuko duena, eta dokumentuak gehitzen ditudanean eguneratuko dena. Idatzi zure jarraibideetan interneten bilatu aurretik erabiltzeko eta dokumentua eta orrialdea aipatzeko. Egin aurretik, azaldu zer instalatuko duzun».

Bilatzaileak osorik ordenagailuan funtziona dezake, baina **aurkitzen dituen zatiak agenteak irakurtzen ditu**, eta horrek ia beti esan nahi du agentea eskaintzen duen enpresari bidaltzea. Karpeta horretan ez da ikasleen daturik egon behar.
