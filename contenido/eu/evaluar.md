paso: 0
titulo: Ebaluatu eta aitortu
entrada: Aplikazio bat partekatu aurreko bi egiaztapen: ikasgelarako egokia den eta AAk zenbateraino esku hartu duen.

## Aplikazioa VCER ebaluazioaren bidez ebaluatzea {#vcer}

VCER ebaluazioak (hezkuntzako vibe coding arduratsua) hamar alderdi berrikusten ditu: edukia, datu pertsonalak, funtzionamendua, mendekotasunak, irisgarritasuna, besteren materiala, erabakien erregistroa, AAren erabileraren aitorpena, lizentzia eta berrerabilpena. AA batek egiten du eta minutu batzuk behar ditu.

::: paso
### Elkarrizketa berri bat irekitzea

Hobe da aplikazioa sortu duen AA ez den beste bat erabiltzea edo, gutxienez, elkarrizketa berri bat irekitzea. Horrela ez du bere lana ontzat ematen besterik gabe.
:::

::: paso
### Aplikazioa eta argibideak eranstea

Aplikazioaren [HTML fitxategia](ayuda:html) eta [ebaluazio-fitxategia]({{vcer-md}}) eransten dira. Mahaigaineko aplikazioan edo kontsolan, nahikoa da proiektuaren karpeta irekitzea.

{{prompt:evaluar}}

{{captura:vcer-adjuntar.webp|ChatGPTren laukia, erantsitako bi fitxategiekin eta ebaluazioko promptarekin|Bi fitxategiak eta prompta ChatGPTn, bidali aurretik.}}
:::

::: paso
### Emaitza irakurtzea

| Emaitza | Zer esan nahi duen |
|---|---|
| **Gomendagarria** | Funtsezkoa betetzen du eta erabil edo argitara daiteke |
| **Hobetzekoa** | Akatsak ditu, eta aurretik zuzentzea komeni da |
| **Ez gomendagarria** | Akats nabarmenak ditu edukian edo ikasleen datuak ikastetxetik kanpora bidaltzen ditu |

Txostena puntuazioa gehien igoko luketen hiru hobekuntzekin amaitzen da. Komeni da aplikazioa sortu zuen AArekin komentatzea, zeintzuk interesatzen diren erabakitzea, banan-banan aplikatzea eta berriro ebaluatzea.

{{captura:vcer-informe.webp|Txostena: Recomendable emaitza, 20tik 15 puntu eta alderdi bakoitzaren puntuazioa|ChatGPTren txostenaren hasiera, «La balanza de las ecuaciones» aplikazioari buruz.}}
:::

::: plegado Benetako adibide bat {#ejemplo}
{{incluir:comun-vcer}}
:::

::: plegado Noraino iristen den ebaluazioa
AAk akatsak oharkabean utz ditzake, edo akats ez direnak seinalatu. Edukia gaia ezagutzen duen pertsona batek berrikusi behar du. Errubrika osoa eta haren azalpena [VCER ebaluazioaren orrian]({{vcer}}) daude.
:::

## AAren erabilera MIAErekin aitortzea {#miae}

MIAEk (Hezkuntza-zereginetan AA sortzailea integratzeko esparrua) sei maila bereizten ditu, AAk zer ekarpen egiten duen eta pertsonak zer eginkizun duen kontuan hartuta. Aplikazioa nola egin den argi azaltzeko balio du.

{{niveles}}

Vibe coding egitean, kodea AAk idatzi ohi du. Horregatik komeni da prozesu osoari erreparatzea:

- **5. maila**: prompt bat eman da, emaitza berrikusi da eta ia bere horretan erabili da.
- **4. maila**: aplikazioa elkarrizketa bidez sortu da, bi aldeek erabakiak, probak eta aldaketak eginez.

Zatiak era ezberdinean egin badira, bakoitza bere aldetik aitortzen da: adibidez, «galderak AArik gabe, 0. maila; kodea, 5. maila».

{{declaracion}}

Testua aplikazioaren oinean edo partekatzen den tokian gehitzen da. Deskribapen osoa, adibideekin, [MIAEren webgunean]({{miae}}) dago.

## Zer egin orain

Aplikazioa ebaluatuta eta AAren erabilera aitortuta, [argitara daiteke](publicar.html) jada.
