paso: 5
titulo: Mantenir-los en marxa
entrada: Què cal vigilar quan els agents treballen sense ningú al davant: la seguretat, les fallades i el crèdit que gasten.

## Abans de deixar-los sols {#antes}

**Deixar que un agent faci servir els fitxers té un risc per a la privacitat.** El que llegeix s'envia gairebé sempre a l'empresa que ofereix la IA. A més, triar una carpeta no l'hi tanca a dins: segons el programa i els [permisos](ayuda:permiso) que se li hagin donat, pot llegir altres fitxers de l'ordinador sense preguntar. Per reduir el risc:

- Es crea una carpeta només per a l'agent, amb còpies del que necessita, i es tria aquesta en començar la conversa.
- No se li donen dades de l'alumnat, ni en aquesta carpeta ni a les instruccions ni a les notes.
- Si a l'ordinador hi ha documents amb aquestes dades, convé fer servir l'agent en un altre que no en tingui, o consultar-ho abans amb el centre.

Després, a la conversa on s'ha creat l'agent, es demana a la IA que revisi la resta:

{{prompt:agente-seguridad}}

En provar aquest prompt, la IA va advertir d'un detall que pot passar per alt: si el programa té accés al correu o al núvol, l'agent també en té. Convé desconnectar els serveis que no necessiti o prohibir-n'hi l'ús.

Al diari i en aquesta guia, els agents llegeixen textos que pot haver escrit qualsevol persona i que podrien amagar ordres. Per això [només poden escriure a la seva carpeta i no poden publicar](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0002-agentes-sin-terminal.md): de publicar se n'encarrega un programa, després de comprovar el resultat.

::: plegado Per saber-ne més: fins on pot llegir un agent {#leer}
Per exemple, en el mode «Auto», en què treballa sense demanar permís a cada pas, Claude Code [pot llegir sense preguntar fitxers de l'ordinador que són fora de la carpeta triada](https://code.claude.com/docs/en/permission-modes), si no se'n canvia la configuració.

Per bloquejar-ho, amb la carpeta de l'agent oberta, se li diu: «Configura't per no poder llegir fitxers de fora d'aquesta carpeta». Per comprovar-ho, en una conversa nova se li demana que llegeixi un document sense importància d'una altra carpeta. Si el llegeix, no està bloquejat.

[Aquest bloqueig no ho cobreix tot](https://code.claude.com/docs/en/permissions): les ordres del terminal i els serveis connectats van a part. Demanar-li només a les instruccions que no surti de la carpeta ajuda, però no l'hi impedeix. El més segur és que aquests fitxers no siguin a l'ordinador.
:::

## Quan alguna cosa falla {#avisos}

Si un agent falla i no diu res, sembla que funcioni. Per això convé que deixi sempre un resultat, encara que no hi hagi novetats: si un dia no hi és, ha passat alguna cosa.

{{prompt:agente-fallo}}

Per provar-ho, es va espatllar el programa expressament i es va esborrar l'informe. La IA va trobar la causa de la fallada, la va resoldre, va fer la revisió que faltava i va anotar com evitar que es repetís.

Altres vegades la causa és externa: l'ordinador està apagat, l'aplicació està tancada, la sessió ha caducat o s'ha esgotat el crèdit.

## Controlar el crèdit disponible {#credito}

**Els agents no es paguen a part.** A [Claude](https://support.claude.com/en/articles/15036540-use-the-claude-agent-sdk-with-your-claude-plan), ChatGPT (Codex) i Antigravity gasten del límit de la subscripció, també quan treballen sols. No cal l'API (interfície de programació d'aplicacions), una connexió per a programes que funciona amb una clau i es cobra segons l'ús. Per assegurar-se'n, es pot dir a la IA: «Comprova que l'agent funciona amb la meva subscripció i no amb una clau d'API. Si no és així, digues-me com canviar-ho».

El límit és el mateix per a tota la feina amb la IA. Si un agent l'esgota, els altres s'aturen i tampoc es pot continuar a mà fins que es renova. Hi sol haver dos límits alhora: un de poques hores i un de setmanal.

{{prompt:agente-credito}}

En provar-ho amb la revisió d'enllaços, la IA no va poder veure el saldo i va explicar on es podia mirar. També va comprovar que aquesta feina no gasta crèdit: la fa el programa que ella mateixa havia escrit, i només cal la IA si apareix algun dubte.

Aquestes són les regles que se segueixen amb els agents del diari i d'aquesta guia:

- **Primer es reserva el crèdit per a les feines que es fan soles cada dia.** Després ve l'ús habitual, i les feines que gasten molt es fan amb el que sobra.
- **El límit setmanal es reparteix entre els dies**: una setena part per a cadascun. Si ja s'ha gastat més del que tocava fins aquell dia, la feina llarga s'ajorna.
- **Una feina llarga té un límit de consum**, fixat abans de començar. Quan hi arriba, la IA apunta on s'ha quedat i continua un altre dia.
- **Es mesura el consum**: es mira el crèdit abans i després d'una execució i així se sap quant costa.
- **Les tasques senzilles les fa un model lleuger**, i les que segueixen regles fixes, un programa sense IA.
- **L'agent només treballa si hi ha feina.** En aquesta guia, un programa comprova les dades cada dia i la IA només les corregeix si n'ha canviat alguna.

La conversa també hi influeix: quan és molt llarga, per donar cada resposta la IA torna a llegir tot el que s'ha dit abans i gasta més crèdit.

El crèdit que queda es consulta així:

- **Claude**: amb l'ordre <b>/usage</b> a la consola ([ajuda oficial](https://code.claude.com/docs/en/costs)).
- **ChatGPT (Codex)**: amb <b>/status</b> a la consola o al tauler d'ús ([ajuda oficial](https://learn.chatgpt.com/docs/pricing)).
- **Antigravity**: a <b>Settings > Usage</b>, o amb <b>/usage</b> a la consola ([ajuda oficial](https://antigravity.google/docs/plans)).

Alguns plans permeten continuar fent servir el servei amb un pagament addicional quan s'esgota el límit. Convé comprovar si aquesta opció està activada abans de deixar que un agent treballi sol.

::: plegado Per saber-ne més: com no pagar l'API sense voler {#api}
Si a l'ordinador hi ha configurada una clau d'API, la consola la pot fer servir i cobrar a part.

A Claude Code, l'ordre <b>/status</b> mostra amb què s'ha entrat, però no n'hi ha prou que hi aparegui la subscripció. Quan l'agent treballa sol, [fa servir sempre la clau si la troba](https://code.claude.com/docs/en/authentication), encara que abans s'hagi contestat que no es volia utilitzar. Si <b>/status</b> també mostra una clau, encara que digui que no s'utilitza, cal treure-la.

Es pot demanar a la IA: «Comprova si hi ha cap clau d'API configurada en aquest ordinador o a la tasca de l'agent. No me la mostris. Si n'hi ha, digues-me com treure-la perquè l'agent funcioni amb la meva subscripció».

A Codex, [amb una clau també es paga segons l'ús](https://learn.chatgpt.com/docs/pricing), en lloc de gastar del límit de ChatGPT.
:::

## Revisar com van {#revision}

{{prompt:agente-revisar}}

Al diari es fa una revisió semblant cada setmana.
