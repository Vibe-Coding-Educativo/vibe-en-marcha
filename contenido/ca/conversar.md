paso: 0
titulo: Conversar amb la IA
entrada: Com passar d'un primer prompt a l'aplicació que cal, amb un exemple real.

## Una conversa real {#conversar}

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

## Repetir fins que quedi bé {#repetir}

Gairebé cap aplicació queda bé a la primera. La primera versió serveix per veure la idea funcionant; les següents la converteixen en un recurs que es pot portar a l'aula. **La clau és repetir amb ordre.**

{{ciclo}}

- **Provar com l'alumnat.** Respondre malament, deixar buits, prémer dues vegades, arribar al final i obrir-la en un mòbil.
- **Parlar d'un canvi cada vegada.** Amb cinc canvis junts, és difícil saber quin ha espatllat alguna cosa.
- **Dir què es veu i què s'esperava.** «No funciona» no ajuda; «en prémer Següent a l'últim exercici no passa res, i hi hauria de sortir el resum», sí. També s'hi pot enganxar una captura de pantalla.
- **Guardar cada versió que funciona**, abans de demanar el canvi següent. En un xat, es [descarrega](paso-1.html#descarga) el fitxer i se li canvia el nom, amb un número: «fraccions-1.html», «fraccions-2.html»… Per tornar enrere, s'obre una conversa nova, s'adjunta l'última que anava bé i es diu a la IA: «Continua a partir d'aquesta versió», juntament amb el canvi que es vol. Amb un programa que treballa en una carpeta ([a l'ordinador](paso-3.html) o [al terminal](paso-4.html)), es demana a la IA que guardi una còpia abans de cada canvi i, si alguna cosa falla, que torni a l'anterior.
- **Repetir sempre les mateixes proves.** S'apunten tres o quatre coses que s'han de complir i es comproven després de cada canvi, [també les que no hi tenen res a veure](#comprobar-cambios).
- **Parar a temps.** Està acabada quan serveix per a la classe, no quan és perfecta.

::: plegado Comprovar que no s'ha espatllat una altra cosa {#comprobar-cambios}
Hi ha errors que no es veuen en obrir l'aplicació, com un recompte d'encerts mal fet. Una llista curta ajuda a descobrir-los abans de la classe.

1. **Apuntar la llista.** Per a una pràctica de fraccions, per exemple: al primer error surt una pista; al segon, l'explicació; el resum compta bé els encerts; es pot fer servir al mòbil.
2. **Guardar la versió que funciona**, abans de demanar el canvi, [com s'explica més amunt](#repetir).
3. **Recórrer tota la llista després del canvi.** S'obre la versió nova i es prova cada punt. Per comprovar el recompte, es fallen dues preguntes expressament i es mira si el resum diu el mateix. Si alguna cosa s'ha deixat de complir, es torna a la versió guardada i es demana el canvi d'una altra manera.
4. **Demanar una altra revisió, si l'aplicació és llarga o calcula resultats.** En una altra IA, o almenys en una conversa nova, s'adjunten les dues versions, s'enganxa la llista i s'explica quin canvi s'havia demanat. Per exemple: «Et passo dues versions d'una aplicació, l'anterior i la nova, i la llista del que ha de complir. Vaig demanar que la pista es veiés més gran. Digue'm què ha canviat, si hi ha algun canvi que no vaig demanar, quins punts de la llista no es compleixen i quins no has pogut comprovar. No arreglis res».
5. **Provar a mà el que la IA no hagi pogut comprovar**, i també els errors que assenyali. Aquesta revisió tampoc no ho troba tot: encara que no assenyali res, hi pot quedar algun error.
:::

::: plegado Un exemple real: una pista en lloc de la resposta {#un-ejemplo-real}
{{ejemplo-iteracion}}
:::

::: plegado De la idea a l'aula: el recorregut complet en set punts {#aula}
1. **Triar una dificultat concreta**, com comparar fraccions. S'ha de poder dir en una frase què s'aprendrà.
2. **Explicar-la a la IA**, parlar de com podria ser i crear la primera versió, com [al xat](paso-1.html).
3. **Provar un encert i un error.** En tots dos casos ha de quedar clar què ha passat.
4. **Parlar amb la IA d'un sol problema**, per exemple que dona la solució al primer error, i decidir el canvi.
5. **Repetir les proves** i [revisar que el contingut és correcte](evaluar.html).
6. **[Aconseguir l'enllaç](publicar.html#enlace)** i obrir-lo des de fora del compte propi.
7. **Desar una còpia del fitxer** per poder continuar un altre dia.
:::

::: plegado Quan la IA no l'encerta: què fer si l'error continua {#cuando-la-ia-no-acierta}
Si després de dos o tres intents l'error continua, insistir en el mateix sol empitjorar-ho. Val més tornar a l'última versió que funcionava i demanar un altre enfocament, o començar una conversa nova amb l'aplicació i una descripció clara del problema.

{{prompt:atasco}}
:::

## Que a més quedi bonica {#bonita}

No cal una IA especial ni saber disseny: serveix qualsevol xatbot, com els d'[Al xat](paso-1.html). Si no se li diu res de l'aspecte, pot sortir un disseny semblant a molts altres. D'això també se'n parla:

1. **Dir per a qui és i quin ambient es busca**: «Que sigui visualment atractiva, per a alumnat de 8 anys, com un conte il·lustrat».
2. **Demanar diversos dissenys abans de triar**: «Ensenya'm tres estils diferents de la primera pantalla».
3. **Ensenyar-li un exemple.** S'adjunta una captura d'una pàgina que agradi i se li diu per què: els colors, el tipus de lletra o l'ordre. Se n'agafa l'estil, [sense copiar-ne les imatges](imagenes.html) ni els logotips.
4. **Explicar el que es veu**, i demanar els canvis d'un en un: «Tot sembla igual d'important» o «Els botons es veuen apagats».
5. **Mirar-la en un mòbil** i comprovar que el text es llegeix bé sobre el fons.

::: plegado Per saber-ne més: assenyalar a la pantalla el que es vol canviar {#senalar}
A Google AI Studio, un dels webs per [crear sense instal·lar res](paso-2.html), hi ha un [mode d'anotació](https://aistudio.google.com/docs/aistudio-build-mode) («Annotation mode»): es marca una part de l'aplicació i s'escriu quin canvi es vol.
:::
