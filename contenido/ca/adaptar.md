paso: 0
titulo: Adaptar una aplicació
entrada: Sovint és més ràpid partir d'una aplicació feta que començar de zero.

## Demanar un canvi {#adaptar}

Serveixen les d'[Idees per començar](ideas.html) i qualsevol altra que tingui una llicència que ho permeti. S'obre, es desa amb Ctrl + S (Cmd + S al Mac), s'adjunta el fitxer al xatbot i s'hi explica, amb paraules pròpies, **un sol canvi**. Aquests prompts en són exemples:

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

## L'aplicació és a GitHub {#de-github}

Un [repositori](ayuda:repositorio) és la carpeta d'un projecte: per això s'hi veuen fitxers. No cal obrir-los ni entendre'ls. Si es parteix d'una aplicació amb l'adreça «nom.github.io/aplicacio», el seu repositori sol ser a «github.com/nom/aplicacio».

### Saber primer què és {#saber-que-es}

1. **Baixar per la pàgina.** Sota la llista de fitxers sol haver-hi un text de presentació, anomenat «README», que explica què és. Si porta un enllaç per provar l'aplicació, es prova.
2. **Preguntar a la IA.** Es copia l'adreça de la barra del navegador i s'enganxa en un [xatbot](paso-1.html) que pugui obrir pàgines web, amb la cerca web activada si té aquest botó. Per exemple: «Mira aquest repositori: [l'adreça copiada]. Explica'm sense tecnicismes per a què serveix, si el puc fer servir sense instal·lar res i què permet la seva llicència. Si no el pots obrir, digues-m'ho».
3. **Si no el pot obrir**, es copia el text de presentació i s'enganxa a la conversa.
4. **Decidir.** Si serveix tal com està, es fa servir. Si cal canviar alguna cosa, es [descarrega per canviar-la](#cambiarla). Abans d'instal·lar alguna cosa que no se sap què fa, es pregunta a la IA.

{{captura:github-presentacion.webp|Pàgina d'un repositori de GitHub: a dalt, la llista de fitxers; a sota, el text de presentació, amb el títol assenyalat|GitHub: el text de presentació comença sota la llista de fitxers. És un repositori d'exemple, en anglès.}}

### Canviar-la {#cambiarla}

Amb Ctrl + S poden quedar fora alguns fitxers. És millor descarregar el projecte sencer.

1. **Mirar la [llicència](ayuda:licencia)**, que GitHub sol mostrar a la part de dalt d'aquella pàgina. Diu què es pot fer i amb quines condicions, com citar qui la va crear. Si no hi apareix, pot estar indicada a la mateixa aplicació o al text d'aquella pàgina. Si no en té, no se'n pot publicar una versió pròpia sense demanar permís.
2. **Descarregar-la.** Es prem el botó verd «Code», damunt de la llista de fitxers (no la pestanya «Code» de dalt), i després «Download ZIP». Es descarrega un fitxer ZIP, que es descomprimeix en una carpeta nova.
3. **Obrir aquella carpeta** amb un [programa de l'ordinador](paso-3.html) i explicar el canvi. Per exemple: «Llegeix aquesta aplicació i digues-me què permet la seva llicència. Després afegeix-hi el català sense treure els idiomes que té, també als botons, als missatges i als exercicis. Prova-la i digues-me què has canviat». Si és un sol fitxer HTML, també es pot adjuntar en un xatbot.
4. **[Publicar la versió pròpia](publicar.html)**, dient-hi de quina aplicació parteix, qui la va fer i amb quina llicència.

{{captura:github-zip.webp|Repositori de GitHub amb el menú del botó verd «Code» obert; hi ha assenyalats aquest botó i «Download ZIP»|GitHub: primer es prem el botó verd «Code» i després «Download ZIP».}}

## Per practicar: un canvi, de principi a fi {#practicar}

Serveix per assajar la conversa amb una aplicació que ja funciona, sense tenir abans una idea pròpia.

1. **Buscar què es pot millorar.** S'obre [«Ordenar invents en el temps»](https://vibe-coding-educativo.github.io/vibe-en-marcha/aplicaciones/es/cronologia.html), es col·loquen les sis targetes, dues d'elles malament expressament, i es prem «Comprobar». De seguida surten l'ordre correcte i les dates, sense cap altre intent per corregir-ho.
2. **Explicar-ho i demanar opinió.** Es desa l'aplicació, s'adjunta en un xatbot i s'hi explica amb paraules corrents. Per exemple: «Quan fallen, veuen la solució de seguida i no tornen a pensar. Tu què faries? No canviïs res encara».
3. **Decidir.** Es tria una de les seves propostes o se li porta la contrària amb un motiu, com «Si assenyales les que estan malament, no han de pensar quines són. Digues només quantes n'hi ha». Després es demana només aquest canvi.
4. **Comprovar.** Es [descarrega la versió nova](paso-1.html#descarga), s'obre i es proven tres casos: tot bé a la primera, un error seguit d'un encert i dos errors seguits.

Al primer error s'ha de saber que alguna cosa està malament, però sense veure l'ordre correcte, i hi ha d'haver un altre intent. L'explicació amb les dates arriba al final. Si no surt així, es diu a la IA què s'ha vist i què s'esperava.

Amb una aplicació pròpia es fa el mateix.
