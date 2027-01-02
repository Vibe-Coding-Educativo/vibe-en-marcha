paso: 0
titulo: Si alguna cosa falla
entrada: Els problemes més habituals, molts dels quals s'han consultat al grup de Vibe Coding Educativo, i què dir a la IA en cada cas.

## Explicar bé l'error

Gairebé tots els errors s'arreglen explicant a la IA què s'ha fet, què ha passat i què s'esperava. Una captura de pantalla ajuda molt. Per exemple: «En prémer Següent a l'últim exercici no passa res, i hi hauria de sortir el resum. A què creus que es deu?».

Si l'explicació no convenç, se li diu. També se li pot demanar que comprovi que la resta continua funcionant.

::: plegado Trobar el missatge d'error
A l'ordinador, amb l'aplicació oberta, es prem la tecla F12 i es tria la pestanya «Consola». En alguns portàtils cal prémer també la tecla Fn. Els missatges en vermell són els errors: es copien i s'enganxen a la conversa amb la IA, encara que no s'entenguin.

{{captura:error-consola.webp|Aplicació oberta al navegador amb la pestanya Consola al costat i un error en vermell|La consola de Chrome, amb l'error que apareix en prémer un botó que no funciona.}}
:::

## En obrir l'aplicació

::: plegado La pàgina surt en blanc {#blanco}
Sol passar en descarregar una aplicació que depenia del xatbot o de la web on es va crear. També passa en obrir directament un projecte que cal preparar abans, com els de Google AI Studio.

{{prompt:blanco}}
:::

::: plegado Es veu el codi en lloc de l'aplicació
El fitxer s'ha guardat com a text. El seu nom ha d'acabar en .html, i no en .txt ni en .html.txt. En alguns núvols les pàgines web no s'obren i cal descarregar el fitxer; Google Drive sí que les mostra en marxa des del desembre del 2026. Per compartir-lo, es pot triar un altre lloc a [On publicar](publicar.html).
:::

::: plegado Funciona en un ordinador i al centre no
La xarxa del centre pot bloquejar la web on està publicada o alguna cosa que l'aplicació carrega d'una altra web. Convé provar-la allà abans de la classe.

**Per saber què passa:**

1. S'obre en un altre aparell del centre, connectat a la mateixa xarxa. Un mòbil amb les seves pròpies dades no serveix per a aquesta prova. Si allà funciona bé, el problema pot ser al primer aparell: s'hi prova amb un altre navegador.
2. Si falla en tots dos, es mira què passa. Si la pàgina no s'obre, pot estar bloquejat el lloc on està publicada. Si s'obre descol·locada o li falten parts, pot estar bloquejada alguna cosa que carrega d'una altra web.

**Si s'obre descol·locada o incompleta:**

1. A la conversa on es va crear, es diu a la IA: «A la xarxa del centre aquesta aplicació es veu descol·locada. Mira si carrega res d'altres webs, com ara tipus de lletra, estils o programes, i fica-ho tot dins del fitxer HTML. Si alguna cosa necessita internet per funcionar, digues-m'ho».
2. A casa, es descarrega el [fitxer HTML](ayuda:html) nou, es desconnecta internet i s'arrossega el fitxer a una [finestra privada](publicar.html#probar-el-enlace-antes-de-darlo) acabada d'obrir. S'ha de veure i ha de funcionar igual, tret del que la IA hagi dit que necessita internet.
3. Es connecta internet, es [canvia l'aplicació publicada](publicar.html#cambiar) per la nova i es prova al centre.

**Si no s'obre**, no s'ha d'intentar saltar-se el bloqueig. Hi ha dues sortides:

- **Pujar el fitxer a l'aula virtual del centre**, com s'explica a [On publicar](publicar.html#enlace). Ho ha de portar tot a dins: serveix el mateix missatge a la IA.
- **Demanar a qui administra la xarxa que autoritzi la web.** Se li dona l'adreça i se li explica per a què serveix.
:::

::: plegado Windows no deixa obrir el programa al centre {#windows-bloquea}
Windows, o qui administra els equips, pot impedir que s'obrin programes desconeguts o sense autoritzar, com un d'acabat de crear amb IA. Als ordinadors del centre no s'ha d'intentar saltar-se el bloqueig, ni amb fitxers .bat ni desactivant la protecció.

**El més senzill és no necessitar un programa.** Moltes activitats d'aula poden ser una pàgina web en un sol [fitxer HTML](ayuda:html), que s'obre amb el navegador sense instal·lar res:

1. S'explica a la IA que va crear el programa. Per exemple: «Als ordinadors del centre, Windows no deixa obrir aquest programa. Vull el mateix com a pàgina web en un sol fitxer HTML, sense instal·lar res. Abans de fer-ho, digues-me quines funcions es perdrien».
2. Es prova la pàgina en un ordinador del centre.
3. Es fa arribar a l'alumnat com s'explica a [On publicar](publicar.html).

**Si ha de ser un programa**, perquè necessita fer a l'ordinador alguna cosa que una pàgina no pot, es demana a qui administra els equips que el revisi i l'autoritzi. Convé explicar-li per a què serveix i lliurar-li el codi.
:::

::: plegado Funciona en unes pantalles digitals de l'aula i en d'altres no {#pantallas}
Cada pantalla pot portar un navegador diferent, de vegades més antic que el de l'ordinador, i a més es fa servir amb el dit.

**Per sortir del pas**, s'obre l'aplicació en un ordinador connectat a la pantalla.

**Per arreglar-ho:**

1. A la pantalla que falla es mira quin navegador és i la seva versió. A Chrome per a Android: menú dels tres punts > «Configuració» > «Sobre Chrome».
2. S'actualitza, si es pot. Les versions actuals de Chrome [necessiten Android 10 o posterior](https://support.google.com/chrome/answer/95346?hl=ca&co=GENIE.Platform%3DAndroid).
3. Si continua fallant, es diu a la IA el model de la pantalla, el navegador, la seva versió i què passa. Per exemple: «A la pantalla digital de l'aula no puc arrossegar les peces amb el dit, i a l'ordinador sí. El navegador és antic i no es pot actualitzar. Fes que funcioni també allà».
4. Es prova en cada model de pantalla on s'hagi d'utilitzar.
:::

## En utilitzar-la

::: plegado La part que fa servir IA ha deixat de funcionar {#sin-ia}
Una aplicació que demana preguntes o respostes a una IA només funciona dins la plataforma on es va crear, o amb una clau que no s'ha de publicar. El més senzill és que porti els continguts inclosos.

{{prompt:sin-ia}}
:::

::: plegado El text no es llegeix en mode fosc
El fons canvia amb el tema del dispositiu i el text no, o a l'inrevés. Es pot demanar així: «En mode fosc hi ha text que no es llegeix. Revisa tots els colors en tots dos temes i corregeix els que tinguin poc contrast».
:::

::: plegado Al mòbil no es veu bé
S'envia una captura del mòbil i es diu què queda tallat o massa petit. Convé indicar el model del mòbil o la mida de la pantalla.
:::

::: plegado No recorda la feina feta
Moltes aplicacions no guarden res, i algunes webs, com Google Sites, ho poden impedir. Per conservar el resultat sense recollir dades, es pot demanar un botó que el descarregui en un fitxer i un altre que el recuperi. Si és perquè el vegi el docent, n'hi ha prou de [lliurar un resum](publicar.html#recoger).
:::

::: plegado La veu llegeix amb un altre accent o pronuncia malament {#voz}
Cada aparell i cada navegador tenen les seves veus. Per això una aplicació pot sonar bé en un ordinador i amb un altre accent en una tauleta.

1. **Dir a la IA quina variant es vol**, a la conversa on es va crear l'aplicació. Per exemple: «La veu llegeix amb accent estatunidenc i a classe practiquem el britànic. Demana la veu en anglès britànic (en-GB), deixa triar entre les que tingui l'aparell i, si no n'hi ha cap, avisa en lloc de fer-ne servir una altra».
2. **Provar la versió nova als aparells de l'aula**: prémer els botons d'escoltar i sentir totes les frases senceres. Han de sonar amb la variant demanada o, si l'aparell no la té, ha de sortir l'avís.
3. **Si falla una paraula**, demanar que canviï només el que llegeix la veu. Per exemple: «La veu pronuncia malament aquest nom. Escriu-lo d'una altra manera només per a la veu, sense canviar el que es veu a la pantalla».
4. **Si continua sense sonar bé, fer servir àudios gravats**, que sonen igual a tots els aparells, com s'explica a sota.

**Gravar els àudios.** La veu identifica qui parla: convé que gravi una persona adulta que parli aquesta variant i que sàpiga on se sentirà, no l'alumnat.

1. Amb la gravadora del mòbil, es grava un àudio per frase.
2. Es passen a l'ordinador, a la carpeta de l'aplicació, amb el número de cada frase com a nom: 1, 2, 3…
3. Amb un programa que treballi en aquesta carpeta, com els que s'instal·len [a l'ordinador](paso-3.html), se li diu: «Fes servir aquestes gravacions en lloc de la veu del navegador. El número de cada fitxer és el de la seva frase».
4. Es prova: en prémer per escoltar, ha de sonar la veu gravada. Si després falla una frase, n'hi ha prou de repetir aquell àudio amb el mateix nom.

**En publicar-la**, hi han d'anar també els àudios: es puja la carpeta sencera o, si ha de ser un sol fitxer, es demana a la IA que els posi dins de l'HTML.

**Per al català**, els àudios es poden crear sense gravar res amb la [demostració de Matxa](https://huggingface.co/spaces/projecte-aina/matxa-alvocat-tts-ca), del Projecte Aina. És gratuïta, només per a usos no comercials, i té veus central, valenciana, balear i nord-occidental. El text s'envia a aquella web: no ha de portar dades de l'alumnat. La pàgina és en anglès: es tria la variant a «Accent», s'escriu el text (fins a 500 caràcters) a «Input text» i es prem «Submit», el botó d'enviar. S'escolta l'àudio i, si el reproductor permet descarregar-lo, serveix com les gravacions.
:::

## En publicar-la

::: plegado Funcionava a Google AI Studio i a GitHub no {#estatica}
Algunes aplicacions cal preparar-les abans de publicar-les, i d'altres necessiten un servidor. GitHub Pages només admet pàgines ja preparades. Es pot demanar a una IA que treballi amb els fitxers, com [a l'ordinador](paso-3.html) o [al terminal](paso-4.html):

{{prompt:estatica}}

Si n'hi ha prou amb un enllaç i es fa servir un compte personal de Google, també es pot provar de [publicar-la des de Google AI Studio](publicar.html#ai-studio), sense preparar res.
:::

::: plegado Els canvis no apareixen a la web
La publicació pot trigar uns minuts, i el navegador pot mostrar la versió anterior. Es prova en una [finestra privada](publicar.html#probar-el-enlace-antes-de-darlo). Si allà tampoc no apareixen, es demana a la IA que comprovi si l'última versió està publicada.
:::

## En treballar amb la IA

::: plegado Arregla una cosa i n'espatlla una altra {#atasco}
És el senyal que convé tornar a l'última versió que funcionava i demanar els canvis d'un en un, com s'explica a [Conversar amb la IA](conversar.html#repetir). Per descobrir-ho a temps, convé [repetir les mateixes proves després de cada canvi](conversar.html#comprobar-cambios).

{{prompt:atasco}}
:::

::: plegado Oblida el que se li havia demanat {#olvida}
En una conversa molt llarga, la IA pot resumir el que hi ha abans i perdre alguna condició del principi.

**En un xat:**

1. Se li demana: «Fes una llista del que hem decidit i de les condicions que t'he posat». Es revisa i s'hi afegeix el que falti.
2. Es descarrega l'última versió de l'aplicació que funciona.
3. S'obre una conversa nova, s'adjunta aquest fitxer i s'hi enganxa la llista.

**Amb un programa que treballa en una carpeta** ([a l'ordinador](paso-3.html) o [al terminal](paso-4.html)), les condicions es deixen escrites en un fitxer que la IA llegeix en començar. N'hi ha prou amb dir-li: «Apunta aquestes condicions a les instruccions del projecte, per tenir-les sempre en compte». Convé comprovar que hi són totes.
:::

::: plegado Es nega a fer una part per seguretat {#se-niega}
Els controls de seguretat de la IA també s'equivoquen i poden frenar una cosa inofensiva. No cal inventar excuses ni disfressar la petició, sinó explicar-la bé. Si la pega és que es recullen [dades de l'alumnat](publicar.html#datos), és millor canviar el que es demana.

1. **Preguntar què passa**, a la mateixa conversa: «Quina part no pots fer i per què? Què sí que pots fer per aconseguir el mateix?».
2. **Explicar per a què és**: la matèria, l'edat de l'alumnat i el que s'aprendrà. Per exemple: «És perquè alumnat de 15 anys reconegui els perills del laboratori i sàpiga evitar-los. No necessito saber com es prepara cap substància».
3. **Treure el que no calgui** i tornar-ho a demanar. Si s'hi continua negant, obrir una conversa nova, adjuntar el fitxer de l'aplicació, si ja n'hi ha, i explicar el que falta.
4. **Provar amb una altra IA**, de la mateixa manera. El que una no fa, una altra ho pot fer.

Quan la part estigui feta, es prova l'aplicació sencera. Si s'hi neguen diverses, convé canviar el que es demana.
:::

::: plegado S'ha esgotat el límit d'ús
Els plans gratuïts, i també els de pagament, tenen un límit que es renova sol, passades unes hores o uns dies. Es pot esperar o continuar amb una altra IA: només cal donar-li els fitxers de l'aplicació i explicar-li què falta. Per això convé [guardar cada versió](conversar.html#repetir).

En els plans de pagament de Claude, l'apartat [«Settings > Usage»](https://support.claude.com/en/articles/9797557-usage-limit-best-practices) indica quan es renova. De vegades, [Claude](https://support.claude.com/en/articles/17007452-what-is-a-limit-reset) i [Codex](https://help.openai.com/en/articles/20001498-how-resets-work-in-codex) ofereixen en alguns plans un reinici gratuït. Convé mirar si n'hi ha cap a l'apartat d'ús: cal activar-lo a mà i caduca.

Canviar de programa amb el mateix compte no sempre serveix: [Claude i Claude Code](https://support.claude.com/en/articles/11145838) gasten del mateix límit i, en alguns plans, també [ChatGPT i Codex](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan).

**Perquè duri més:**

- **Una conversa per a cada aplicació.** Com més llarga és, més gasta. Si s'allarga molt i es vol continuar amb la mateixa aplicació, s'obre una altra conversa amb l'última versió del fitxer i [una llista del que s'ha decidit](#olvida).
- **Primer parlar de la idea** i demanar l'aplicació quan ja estigui decidida.
- **Explicar cada canvi complet en un sol missatge**: què es veu i què s'esperava. Així no calen més missatges per aclarir-ho.
- **Triar el model, si es pot**, perquè també influeix en la despesa. El més capaç, per crear l'aplicació o resoldre un error difícil; un de més lleuger, per a textos, colors i retocs.
- **Abans de pagar un pla superior**, apuntar durant un parell de setmanes quantes vegades s'esgota el límit.

Si hi ha agents treballant, també gasten: s'explica a [Controlar el crèdit disponible](agentes-cuidados.html#credito).
:::

::: plegado La resposta es talla per la meitat
S'escriu «continua». Si el fitxer queda incomplet, se li demana que el lliuri sencer. Quan passa sovint, l'aplicació és massa llarga per al xat i convé passar a [un programa a l'ordinador](paso-3.html).
:::

## Si no es resol

Al [grup de Telegram de Vibe Coding Educativo](https://t.me/vceduca) s'hi pot preguntar. Ajuda dir amb quina IA s'ha creat l'aplicació, què passa i on es pot veure.
