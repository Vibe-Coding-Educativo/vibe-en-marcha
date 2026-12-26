paso: 0
titulo: Bones pràctiques
entrada: Costums que estalvien temps i eviten problemes. Serveixen per als cinc passos.

## Conversar amb la IA {#conversar}

**Un prompt serveix per començar; l'aplicació es fa conversant.** La IA coneix la tècnica, i cada docent coneix el seu grup. En parlar s'ajunten totes dues coses, i això no cap en un text escrit per endavant.

Aquesta conversa és real. Es va fer en castellà per a la guia amb Claude, sense utilitzar cap plantilla. Les respostes de la IA estan abreujades.

{{dialogo}}

{{captura:dialogo-tabla.webp|Taula amb quatre caselles: objectes grans i petits que suren, i grans i petits que s'enfonsen|L'última pantalla, després de la conversa. La primera versió només tenia dues llistes: els que suren i els que s'enfonsen.}}

{{boton:Obrir l'aplicació|../aplicaciones/es/flota.html}}

Hi ha quatre coses que la van fer avançar, i serveixen per a qualsevol altra:

- **Explicar la dificultat, no l'aplicació.** La idea va sortir de la conversa.
- **Demanar opinió.** La IA va proposar tres opcions, va dir quina preferia i va preguntar com s'utilitzaria.
- **Descartar amb un motiu.** Una gràfica difícil per a aquesta edat es va deixar fora abans de crear-la.
- **Provar i explicar els dubtes.** Una pregunta sobre el que podia entendre la classe va canviar els objectes i la pantalla final.

També cal saber decidir: la IA proposa, de vegades amb molta seguretat, i la persona accepta, canvia o rebutja. Una aplicació feta així correspon al [nivell 4 del MIAE](evaluar.html#miae), el de la cocreació.

### Que a més quedi bonica {#bonita}

No cal una IA especial ni saber disseny: serveix qualsevol xatbot, com els del [pas 1](paso-1.html). Si no se li diu res de l'aspecte, pot sortir un disseny semblant a molts altres. D'això també se'n parla:

1. **Dir per a qui és i quin ambient es busca**: «Que sigui visualment atractiva, per a alumnat de 8 anys, com un conte il·lustrat».
2. **Demanar diversos dissenys abans de triar**: «Ensenya'm tres estils diferents de la primera pantalla».
3. **Ensenyar-li un exemple.** S'adjunta una captura d'una pàgina que agradi i se li diu per què: els colors, el tipus de lletra o l'ordre. Se n'agafa l'estil, sense copiar-ne les imatges ni els logotips.
4. **Explicar el que es veu**, i demanar els canvis d'un en un: «Tot sembla igual d'important» o «Els botons es veuen apagats».
5. **Mirar-la en un mòbil** i comprovar que el text es llegeix bé sobre el fons.

::: plegado Per saber-ne més: assenyalar a la pantalla el que es vol canviar {#senalar}
A Google AI Studio, el web del [pas 2](paso-2.html), hi ha un [mode d'anotació](https://aistudio.google.com/docs/aistudio-build-mode) («Annotation mode»): es marca una part de l'aplicació i s'escriu quin canvi es vol.
:::

## Repetir fins que quedi bé {#repetir}

Gairebé cap aplicació queda bé a la primera. La primera versió serveix per veure la idea funcionant; les següents la converteixen en un recurs que es pot portar a l'aula. **La clau és repetir amb ordre.**

{{ciclo}}

- **Provar com l'alumnat.** Respondre malament, deixar buits, prémer dues vegades, arribar al final i obrir-la en un mòbil.
- **Parlar d'un canvi cada vegada.** Amb cinc canvis junts, és difícil saber quin ha espatllat alguna cosa.
- **Dir què es veu i què s'esperava.** «No funciona» no ajuda; «en prémer Següent a l'últim exercici no passa res, i hi hauria de sortir el resum», sí. També s'hi pot enganxar una captura de pantalla.
- **Guardar cada versió que funciona**, abans de demanar el canvi següent.
- **Parar a temps.** Està acabada quan serveix per a la classe, no quan és perfecta.

### Un exemple real

{{ejemplo-iteracion}}

### De la idea a l'aula {#aula}

1. **Triar una dificultat concreta**, com comparar fraccions. S'ha de poder dir en una frase què s'aprendrà.
2. **Explicar-la a la IA**, parlar de com podria ser i crear la primera versió, com en el [pas 1](paso-1.html).
3. **Provar un encert i un error.** En tots dos casos ha de quedar clar què ha passat.
4. **Parlar amb la IA d'un sol problema**, per exemple que dona la solució al primer error, i decidir el canvi.
5. **Repetir les proves** i [revisar que el contingut és correcte](evaluar.html).
6. **[Aconseguir l'enllaç](publicar.html#enlace)** i obrir-lo des de fora del compte propi.
7. **Desar una còpia del fitxer** per poder continuar un altre dia.

### Quan la IA no l'encerta

Si després de dos o tres intents l'error continua, insistir en el mateix sol empitjorar-ho. Val més tornar a l'última versió que funcionava i demanar un altre enfocament, o començar una conversa nova amb l'aplicació i una descripció clara del problema.

{{prompt:atasco}}

## Abans de començar

- **Pensar primer en l'activitat**: què ha d'aprendre l'alumnat, quant temps hi ha i què veurà en equivocar-se.
- **Concretar en lloc d'assignar un paper.** No cal començar amb «actua com un expert»: millora més el resultat explicar què farà l'alumnat i què ha de passar quan falli.
- **Començar amb poc.** Una activitat petita que funciona s'amplia millor que una de gran a mitges.
- **Buscar si ja existeix.** Al [repositori de recursos](https://vibe-coding-educativo.github.io/app_edu/) n'hi pot haver una que serveixi o que es pugui adaptar.

## Mentre es crea

- **Revisar els continguts en persona.** La IA escriu amb la mateixa seguretat el que és correcte i el que és erroni.
- **No escriure dades de l'alumnat**, ni al prompt ni als fitxers.
- **Desconfiar del que no s'ha demanat**: registres, comptadors o connexions amb altres serveis.
- **Comprovar que es pot fer servir** amb el teclat, amb lletra gran i sense dependre només del color.
- [**Instal·lar només extensions de confiança.**]{#skills} Les «skills» són instruccions que s'afegeixen a la IA, que les obeeix sense més. Algunes són falses: el desembre de 2026, l'empresa de seguretat JFrog [en va trobar unes 10.000](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/), fetes per robar contrasenyes a Windows. Convé instal·lar-les des de la web de l'autor, sense refiar-se del nombre de descàrregues, i descartar les que demanin executar alguna cosa en instal·lar-se.

{{prompt:revisar}}

## Avaluar-la amb la VCER {#vcer}

La VCER (vibe coding educatiu responsable) és una avaluació que fa una IA per saber si una aplicació és adequada per a l'aula. Revisa deu aspectes, entre els quals el contingut, les dades personals, el funcionament, l'accessibilitat i la llicència, i acaba amb un resultat: recomanable, millorable o no recomanable.

1. **Obrir una conversa nova**, millor en una IA diferent de la que va crear l'aplicació, perquè no doni per bo el seu propi treball.
2. **Adjuntar dos fitxers**: el [fitxer HTML](ayuda:html) de l'aplicació i el [fitxer d'avaluació]({{vcer-md}}), que conté les instruccions per a la IA.
3. **Enviar aquest prompt**:

{{prompt:evaluar}}

4. **Demanar les millores que proposa l'informe**, d'una en una, i tornar a avaluar.

La IA es pot equivocar, de manera que el contingut el revisa sempre una persona que conegui la matèria. A [Avaluar i declarar](evaluar.html#vcer) hi ha el detall, amb un exemple real.

## Abans de portar-la a l'aula

- **Provar-la als aparells del centre** i amb la seva connexió, que pot bloquejar algunes webs.
- **Demanar a una altra persona que la faci servir** sense explicar-li res: on dubta, hi falta alguna cosa.
- **Tenir una alternativa** per si aquell dia no funciona.
- **Consultar les deu recomanacions** de [Vibe coding responsable](https://vibe-coding-educativo.github.io/vibe-responsable/ca/guia.html) abans de publicar-la.
