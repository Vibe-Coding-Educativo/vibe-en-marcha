paso: 0
titulo: Idees per començar
entrada: Per quan no se sap què crear. Cada idea té un prompt per començar. El que l'ajusta a cada grup és la conversa que ve després.

## Triar una idea

Es copia el prompt i s'enganxa en un xatbot, com al [pas 1](paso-1.html), o en qualsevol dels altres passos. El resultat és un punt de partida: després es prova i [es continua parlant amb la IA](buenas-practicas.html#conversar).

Cada idea inclou l'aplicació que es va obtenir amb aquell prompt, per provar-la abans. Amb una altra IA, o en repetir-lo, el resultat serà diferent.

{{ideas}}

## Adaptar una aplicació que ja existeix {#adaptar}

Sovint és més ràpid partir d'una aplicació feta. Serveixen les dotze d'aquesta pàgina i qualsevol altra que tingui una llicència que ho permeti. S'obre, es desa amb Ctrl + S (Cmd + S al Mac), s'adjunta el fitxer al xatbot i s'hi explica, amb paraules pròpies, **un sol canvi**. Aquests prompts en són exemples:

::: plegado Canviar l'edat
{{prompt:adaptar-edad}}
:::

::: plegado Afegir pistes
{{prompt:adaptar-pistas}}
:::

::: plegado Graduar la dificultat
{{prompt:adaptar-dificultad}}
:::

::: plegado Posar-hi altres exercicis
{{prompt:adaptar-ejercicios}}
:::

::: plegado Canviar l'idioma
{{prompt:adaptar-idioma}}

**Si no es domina aquell idioma**, convé revisar la traducció abans de publicar l'aplicació: la IA es pot equivocar encara que soni molt segura.

1. **Demanar una altra revisió.** Es [descarrega](paso-1.html#descarga) la versió traduïda i s'adjunta en una altra IA, o almenys en una conversa nova. Se li diu, per exemple: «Revisa el francès d'aquesta aplicació, també els botons, les pistes i els missatges d'error. Fes una llista del que estigui malament o soni estrany, digues-me en català què vol dir cada frase i com la canviaries. No canviïs res encara». Amb la llista al davant, es decideix què cal canviar, es demana i es descarrega la versió nova.
2. **Provar-la sencera en aquell idioma.** S'obre i es fa servir amb encerts i errors. Un text traduït pot ocupar més que l'original: es mira que cap no quedi tallat, també estrenyent la finestra, com en un mòbil. Si s'hi escriuen respostes, es comprova que dona per bones les correctes, amb els seus accents i signes.
3. **Demanar a algú que parli aquell idioma que la faci servir**, per exemple un altre docent o una família, i explicar a la IA el que hi vegi malament. És la comprovació que més val: la d'una altra IA no la substitueix.

Si no l'ha revisada ningú que parli l'idioma, es demana a la IA que ho digui a la mateixa aplicació, per exemple amb «Traducció feta amb IA, sense revisar per cap parlant».
:::

::: plegado Facilitar la lectura
{{prompt:adaptar-lectura}}
:::

Després de cada canvi convé provar un encert, un error seguit d'un encert i dos errors seguits. Així es veu si el canvi funciona i si la resta continua igual.

::: plegado L'aplicació és a GitHub {#de-github}
Amb Ctrl + S poden quedar fora alguns fitxers. És millor descarregar el projecte sencer.

1. **Anar al seu [repositori](ayuda:repositorio).** Si l'adreça de l'aplicació és «nom.github.io/aplicacio», sol ser a «github.com/nom/aplicacio».
2. **Mirar la [llicència](ayuda:licencia)**, que GitHub sol mostrar a la part de dalt d'aquella pàgina. Diu què es pot fer i amb quines condicions, com citar qui la va crear. Si no hi apareix, pot estar indicada a la mateixa aplicació o al text d'aquella pàgina. Si no en té, no se'n pot publicar una versió pròpia sense demanar permís.
3. **Descarregar-la** amb el botó «Code» > «Download ZIP» i descomprimir-la en una carpeta nova.
4. **Obrir aquella carpeta** amb el programa del [pas 3](paso-3.html) i explicar el canvi. Per exemple: «Llegeix aquesta aplicació i digues-me què permet la seva llicència. Després afegeix-hi el català sense treure els idiomes que té, també als botons, als missatges i als exercicis. Prova-la i digues-me què has canviat». Si és un sol fitxer HTML, també es pot adjuntar en un xatbot.
5. **[Publicar la versió pròpia](publicar.html)**, dient-hi de quina aplicació parteix, qui la va fer i amb quina llicència.
:::

::: plegado Per practicar: un canvi, de principi a fi {#practicar}
Serveix per assajar la conversa amb una aplicació que ja funciona, sense tenir abans una idea pròpia.

1. **Buscar què es pot millorar.** S'obre [«Ordenar invents en el temps»](https://vibe-coding-educativo.github.io/vibe-en-marcha/aplicaciones/es/cronologia.html), es col·loquen les sis targetes, dues d'elles malament expressament, i es prem «Comprobar». De seguida surten l'ordre correcte i les dates, sense cap altre intent per corregir-ho.
2. **Explicar-ho i demanar opinió.** Es desa l'aplicació, s'adjunta en un xatbot i s'hi explica amb paraules corrents. Per exemple: «Quan fallen, veuen la solució de seguida i no tornen a pensar. Tu què faries? No canviïs res encara».
3. **Decidir.** Es tria una de les seves propostes o se li porta la contrària amb un motiu, com «Si assenyales les que estan malament, no han de pensar quines són. Digues només quantes n'hi ha». Després es demana només aquest canvi.
4. **Comprovar.** Es [descarrega la versió nova](paso-1.html#descarga), s'obre i es proven tres casos: tot bé a la primera, un error seguit d'un encert i dos errors seguits.

Al primer error s'ha de saber que alguna cosa està malament, però sense veure l'ordre correcte, i hi ha d'haver un altre intent. L'explicació amb les dates arriba al final. Si no surt així, es diu a la IA què s'ha vist i què s'esperava.

Amb una aplicació pròpia es fa el mateix.
:::

## Partir d'un material propi {#material}

Una fitxa o uns apunts es poden convertir en una activitat interactiva. S'adjunta el document al xatbot amb aquest prompt:

{{prompt:material}}

Després cal comparar els enunciats i les solucions amb l'original, perquè la IA els pot canviar. El document no ha de tenir noms, notes ni altres dades de l'alumnat, i ha de ser propi o amb una llicència que permeti adaptar-lo.

::: plegado Partir d'un full de càlcul {#hoja}
Un full que ja es fa servir a classe, encara que sigui incòmode, també és un bon començament. A la IA se li dona una còpia amb dades inventades.

1. **Preparar la còpia.** Es fa una còpia del full i l'original no es toca. A la còpia s'esborren les dades reals, també les d'altres pestanyes i els comentaris, i s'escriuen cinc o sis files inventades amb les mateixes columnes. Les fórmules es deixen.
2. **Explicar què s'hi fa.** S'adjunta la còpia en un xatbot i es diu què resulta incòmode. Per exemple: «Amb aquest full reparteixo el material del laboratori i sempre m'equivoco en sumar. Com seria una pàgina senzilla per fer-ho des de la tauleta? Les dades són inventades».
3. **Demanar la primera versió** quan la idea estigui clara, en un sol fitxer HTML. Es [descarrega](paso-1.html#descarga) i s'obre a l'ordinador. Per fer-la servir en una tauleta convé [publicar-la](publicar.html) i obrir-la amb l'enllaç.
4. **Comprovar els resultats.** S'escriuen a l'aplicació les dades inventades de la còpia i es comparen dos o tres resultats amb els d'aquesta còpia. Han de coincidir. Si no coincideixen, s'explica a la IA què ha sortit i què s'esperava.
5. **Mirar si desa el que s'hi escriu**, abans de deixar de fer servir el full. Una pàgina ho pot perdre quan es tanca. Es pregunta a la IA si ho desa i on, i es comprova amb les dades inventades: es tanca, es torna a obrir i es mira si encara hi són.

**Les notes, les necessitats educatives i les altres dades reals de l'alumnat no es donen a la IA de cap manera**, i tampoc s'escriuen a la vista prèvia del xat. No n'hi ha prou de canviar el nom per un número si se segueix sabent de qui és cada fila. Si l'aplicació acabada ha d'utilitzar aquestes dades, abans cal saber si les envia a un servidor, que [ha d'estar autoritzat pel centre](publicar.html#privacidad).
:::

### La mateixa fitxa, per emplenar-la a la pantalla {#rellenar}

Si no es vol un joc, sinó la fitxa de sempre amb espais per escriure-hi:

1. S'adjunta la fitxa (PDF, document o foto) en un xatbot i es demana amb paraules pròpies. Per exemple: «Converteix aquesta fitxa en una pàgina web perquè l'alumnat l'empleni a la pantalla, en un sol fitxer HTML que funcioni sense connexió i es llegeixi bé en un mòbil. Conserva els enunciats i el seu ordre. No corregeixis ni posis nota. Al final, posa-hi un botó per desar-la en PDF o imprimir-la amb les respostes senceres. No demanis el nom ni enviïs res a internet».
2. Es [descarrega el fitxer](paso-1.html#descarga), s'obre al navegador i es compara amb la fitxa original. Després s'emplena sencera, amb alguna resposta llarga, es prem el botó i es mira que al PDF es llegeixi tot.
3. Es [publica](publicar.html) i es prova en els dispositius de l'alumnat. Cada persona desa el seu PDF i el [lliura a l'aula virtual](publicar.html#recoger), on ja se sap qui és. Si el botó no funciona en algun dispositiu, serveix una captura de pantalla.

El que s'ha escrit es pot perdre si es tanca la pàgina abans de desar el PDF. Convé avisar-ne a classe.

## Trobar una idea pròpia

Funcionen millor les idees que parteixen d'una dificultat concreta de la classe:

- **Una cosa que costa d'entendre** perquè no es veu: una simulació on es canvia una dada i se n'observa el resultat.
- **Una cosa que requereix pràctica** amb resposta immediata: exercicis que expliquin els errors.
- **Una tasca que es repeteix** a l'aula: repartir torns, mesurar el temps o formar grups.
- **Una cosa que cal mirar des de diversos costats**: una figura en tres dimensions (3D) que es gira amb el dit, com un cos geomètric, una molècula o el relleu d'un terreny. Més avall n'hi ha [un exemple](#ejemplo-3d).

No cal tenir-la clara per començar. Es pot explicar la dificultat a la IA i buscar la idea amb ella, com en [aquesta conversa](buenas-practicas.html#conversar).

{{prompt:idea-propia}}

::: plegado Un exemple en 3D: figures que es giren {#ejemplo-3d}
Serveix qualsevol xatbot que pugui crear pàgines web. Al principi convé demanar poques figures i senzilles, com en aquest prompt, que és només un punt de partida:

«Crea una activitat perquè l'alumnat de 12 anys relacioni un cos geomètric amb les seves vistes. Mostra en 3D, d'un en un, un cub, un prisma triangular, una piràmide de base quadrada i un cilindre, que es giren amb el ratolí, el dit o les fletxes del teclat. Proposa sis reptes: apareix el dibuix pla d'una vista, des de dalt, de front o de costat, i cal girar la figura fins a veure-la així. En comprovar-ho, digues si és correcte; si no ho és, dona una pista i deixa un altre intent, i després explica la solució. Dibuixa les figures sense carregar res d'altres webs. Fes-ho com una pàgina HTML, en un sol fitxer, que funcioni sola al navegador, a l'ordinador i al mòbil, i que no demani ni guardi dades personals.»

1. **Crear-la.** Es copia el prompt i s'enganxa al xatbot, o s'explica la idea amb paraules pròpies. Ha de sortir una pàgina amb una figura que es gira i el dibuix de la vista que cal buscar.
2. **Provar-la a l'ordinador.** Es [descarrega](paso-1.html#descarga) i s'obre al navegador. Es giren les figures amb el ratolí i amb les fletxes del teclat, i es fa un repte bé i un altre malament. Si està bé, l'aplicació ho ha de dir; si no, ha de donar una pista i deixar un altre intent.
3. **Provar-la a l'aparell més antic que s'hagi d'utilitzar.** El 3D exigeix més que una pàgina corrent i pot anar a batzegades. Per obrir-la en una tauleta o en un mòbil convé [publicar-la](publicar.html) i fer servir l'enllaç. Allà es giren les figures amb el dit.
4. **Continuar parlant.** S'explica a la IA el que s'ha vist. Per exemple: «Quan la giro amb el dit es mou massa de pressa», o «A la tauleta va a batzegades. Dibuixa les figures d'una manera més senzilla, sense canviar els reptes».

Amb altres temes, com una molècula o un relleu, cal comparar a més la figura amb una font fiable, perquè la IA es pot equivocar en la forma.
:::

Al [repositori de recursos de Vibe Coding Educativo](https://vibe-coding-educativo.github.io/app_edu/) hi ha aplicacions d'altres docents que també serveixen d'inspiració.

## Trobar o preguntar {#encontrar}

Si un web ja té moltes fitxes, o si es vol preguntar a uns documents, a [Cercar i preguntar](buscar-y-preguntar.html) s'explica com demanar un cercador que entengui sinònims i què és un [RAG](ayuda:rag), com Gemini Notebook.
