paso: 1
titulo: Orri bat txatean
entrada: Hutsetik hasteko. Nabigatzaile bat eta AAren txat bateko kontu bat bakarrik behar dira.

{{info:camino}}

## Lehen baliabidea sortzea {#crear-la-primera-aplicacion}

Baliabidea aplikazio bat izango da: nabigatzailean irekitzen den orri interaktibo bat.

::: paso
### Prompta prestatzea

Hasteko, nahikoa da gaia eta adina adieraztea: [promptaren](ayuda:prompt) gainerakoa idatzita dago jada. Ez da formula bat, eta ideia norberaren hitzekin ere konta daiteke. Zer sortu jakin ezean, badaude [hasteko ideiak](ideas.html).

{{formulario:paso-1-crear}}
:::

::: paso
### Txatbot batean itsastea

Web-orriak sor ditzakeen edozein txatbotek balio du, doako kontuarekin ere bai. Hauek dira ezagunenetako batzuk:

{{chatbots}}

Beste asko daude, hala nola Qwen, DeepSeek, Copilot edo Mistral. Aukeratzeko, bakoitzaren ezaugarriak kontsulta daitezke [doako txatboten konparatiban](https://jjdeharo.github.io/comparativa-chatbots/).

{{captura:chat-prompt.webp|Prompta ChatGPTren koadroan idatzita|Prompta ChatGPTn, bidali aurretik.}}
:::

::: paso
### Aplikazioa probatzea

Txatbotaren arabera, aplikazioa elkarrizketaren ondoan irekitzen da edo [HTML fitxategi](ayuda:html) gisa deskargatzen da, eta klik bikoitza eginez irekitzen da. Batzuetan txatak lagin-irudi bat bakarrik erakusten du, adibide honetan bezala, eta aplikazioa deskargatzeko botoia sakatu behar da.

Komeni da hainbat galderari ondo eta gaizki erantzutea, nola erantzuten duen ikusteko. Irekitzen ez bada edo fitxategia agertzen ez bada, laguntza dago [beheraxeago](#no-abre).

{{captura:chat-resultado.webp|ChatGPTren erantzuna jardueraren lagin batekin eta Descargar página HTML botoiarekin|ChatGPTren erantzuna prompt horri. Aplikazioa «Descargar página HTML» sakatuta lortzen da.}}
:::


::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Aplikazioa irekitzen ez bada {#no-abre}

::: plegado AAk kodea eman du, eta ez fitxategi bat {#codigo}
Prompt honekin eskatzen zaio fitxategia:

{{prompt:rescate}}

Txatak ezin badu fitxategirik sortu, kode osoa kopiatzen da, testu-editore soil batean itsasten da, Windowsen Notepad programan adibidez, eta .html amaiera duen izen batekin gordetzen da, hala nola «zatikiak.html». Mac batean, TextEdit formaturik gabeko testuaren moduan egon behar da. Beste txatbot batekin ere proba daiteke.
:::

::: plegado Ez da deskargatzeko botoirik agertzen {#descarga}
Aplikazioa elkarrizketaren ondoan ikusten bada, aurrebista bat da eta dagoeneko proba daiteke. Gordetzeko, beheranzko gezi bat edo menu bat bilatzen da haren ondoan. Ez badago, aurreko ataleko prompta erabiltzen da.

{{captura:chat-descargar.webp|Clauderen menua, Descargar como HTML eta Guardar como artefacto aukerekin|Clauden, «Copiar» botoiaren ondoko geziak fitxategia deskargatzeko aukera ematen du.}}
:::

::: plegado Fitxategia ez da aurkitzen edo ez da jakiten nola ireki {#abrir}
- **Ordenagailuan**, «Deskargak» karpetan geratu ohi da eta klik bikoitza eginez irekitzen da. Beste programa batekin irekitzen bada, eskuineko botoiarekin klik egin eta nabigatzailearekin irekitzea aukeratzen da.
- **Androiden**, fitxategien aplikazioan dago, «Deskargak» atalean, eta nabigatzailearekin irekitzen da.
- **iPhone eta iPad gailuetan**, «Fitxategiak» aplikazioaren aurrebistak orria erakuts dezake botoiek funtzionatu gabe. Seguruagoa da esteka batekin irekitzea, [partekatzean](#compartir) bezala.

Aplikazioaren ordez kodea ikusten bada, konponbidea [Zerbait gaizki badoa](si-algo-falla.html) orrian dago.
:::

## Zer egin orain

Aplikazioa ondo dagoenean, [ikasleekin parteka daiteke](#compartir) edo, nahikoa ez bada, [beste aukera batzuk ikusi](#siguiente).

::: plegado Edukia zuzena dela egiaztatzea
AAk huts egin dezake erantzun edo azalpen batean. Prompt honek berrikuspen bat eskatzen dio, baina irakasleak ere berrikusi egin behar du.

{{prompt:revisar}}
:::

::: plegado Ikasleekin partekatzea {#compartir}
Aplikazioa partekatzen da, ez elkarrizketan ari denean nabigatzailearen goialdean ikusten den helbidea. Seguruena [HTML fitxategia](ayuda:html) deskargatzea da eta, inora igo aurretik, [zer datu eskatzen dituen berrikustea](publicar.html#privacidad). Gero, kasuaren arabera aukeratzen da:

- **Ikasgela birtualarekin**: fitxategia [Moodlera](publicar.html#moodle) edo [Classroomera](publicar.html#classroom) igotzen da.
- **Ikasgela birtualik gabe**: fitxategiari «index.html» izena jartzen zaio, [Netlify Dropera](publicar.html#netlify) arrastatzen da, kontu batekin sartuta, eta esteka bat lortzen da.
- **Proba azkar baterako**: txatbotaren partekatzeko botoiak balio du, esteka ematen badu. Baliteke kontu bat eskatzea. Ikastetxeko kontu batekin desaktibatuta egon daiteke: Geminin, [kontuak administratzen dituenak erabakitzen du](https://support.google.com/gemini/answer/13743730?hl=es).

Clauden, adibidez, ordainpeko plan batekin artefaktu gisa gordetzen da, «Compartir» sakatzen da eta «Solo tú» aukeraren ordez «Cualquier persona con el enlace» hautatzen da. Doako kontuarekin, esteka hori ez da aplikazio baterako eskaintzen; dokumentu, aurkezpen eta kalkulu-orrietarako bakarrik.

{{captura:chat-compartir.webp|Clauderen partekatzeko leihoa, Solo personas invitadas eta Cualquier persona con el enlace aukerekin|Clauden partekatzea. Lehen aukerarekin, esteka ez da norberaren kontutik kanpo irekitzen.}}

Esteka eman aurretik, [leiho pribatu](publicar.html#probar-el-enlace-antes-de-darlo) batean irekitzen da: horrela, ikasleek ikusiko duten gauza bera ikusten da. Aplikazioa zabaldu aurretik, komeni da [Vibe coding arduratsuaren](https://vibe-coding-educativo.github.io/vibe-responsable/eu/guia.html) gomendioak kontsultatzea.
:::

::: plegado Beste zerbait behar bada {#siguiente}
Jarduera askotarako, nahikoa da txata. Hainbat pantailatarako, ezer instalatu gabe, [sortzeko webgune bat](paso-2.html). Fitxategiak ordenagailuan izateko, edo AA zati batzuk aldatzean beste batzuk hondatzen hasten bada, [ordenagailuko programa bat](paso-3.html) edo, nahiago bada, [terminala](paso-4.html). Ez da beharrezkoa batetik igarotzea bestera iristeko.
:::
