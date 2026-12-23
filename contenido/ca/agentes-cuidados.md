paso: 5
titulo: Mantenir-los en marxa
entrada: Què cal vigilar quan els agents treballen sense ningú al davant: la seguretat, les fallades i el crèdit que gasten.

{{etapas}}

## Abans de deixar-los sols {#antes}

{{prompt:agente-seguridad}}

En provar aquest prompt, la IA va advertir d'un detall que pot passar per alt: si el programa té accés al correu o al núvol, l'agent també en té. Convé desconnectar els serveis que no necessiti o prohibir-n'hi l'ús.

Al diari i en aquesta guia, els agents llegeixen textos que pot haver escrit qualsevol persona i que podrien amagar ordres. Per això [només poden escriure a la seva carpeta i no poden publicar](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0002-agentes-sin-terminal.md): de publicar se n'encarrega un programa, després de comprovar el resultat.

Cap agent no ha de rebre dades de l'alumnat, ni a les instruccions ni a les notes.

## Quan alguna cosa falla {#avisos}

Si un agent falla i no diu res, sembla que funcioni. Per això convé que deixi sempre un resultat, encara que no hi hagi novetats: si un dia no hi és, ha passat alguna cosa.

{{prompt:agente-fallo}}

Per provar-ho, es va espatllar el programa expressament i es va esborrar l'informe. La IA va trobar la causa de la fallada, la va resoldre, va fer la revisió que faltava i va anotar com evitar que es repetís.

Altres vegades la causa és externa: l'ordinador està apagat, l'aplicació està tancada, la sessió ha caducat o s'ha esgotat el crèdit.

## Controlar el crèdit disponible {#credito}

Els agents consumeixen el mateix crèdit que la resta de la feina amb la IA. Si un agent l'esgota, els altres s'aturen i tampoc es pot continuar a mà fins que el crèdit es renova. Hi sol haver dos límits alhora: un de poques hores i un de setmanal.

{{prompt:agente-credito}}

En provar-ho amb la revisió d'enllaços, la IA no va poder veure el saldo i va explicar on es podia mirar. També va comprovar que aquesta feina no gasta crèdit: la fa el programa que ella mateixa havia escrit, i només cal la IA si apareix algun dubte.

Aquestes són les regles que se segueixen amb els agents del diari i d'aquesta guia:

- **Primer es reserva el crèdit per a les feines que es fan soles cada dia.** Després ve l'ús habitual, i les feines que gasten molt es fan amb el que sobra.
- **El límit setmanal es reparteix entre els dies**: una setena part per a cadascun. Si ja s'ha gastat més del que tocava fins aquell dia, la feina llarga s'ajorna.
- **Una feina llarga té un límit de consum**, fixat abans de començar. Quan hi arriba, la IA apunta on s'ha quedat i continua un altre dia.
- **Es mesura el consum**: es mira el crèdit abans i després d'una execució i així se sap quant costa.
- **Les tasques senzilles les fa un model lleuger**, i les que segueixen regles fixes, un programa sense IA.
- **L'agent només treballa si hi ha feina.** En aquesta guia, un programa comprova les dades cada dia i crida la IA quan en canvia alguna.

La conversa també hi influeix: quan és molt llarga, per donar cada resposta la IA torna a llegir tot el que s'ha dit abans i gasta més crèdit.

El crèdit que queda es consulta així:

- **Claude**: amb l'ordre <b>/usage</b> a la consola ([ajuda oficial](https://code.claude.com/docs/en/costs)).
- **ChatGPT (Codex)**: amb <b>/status</b> a la consola o al tauler d'ús ([ajuda oficial](https://learn.chatgpt.com/docs/pricing)).
- **Antigravity**: a <b>Settings > Usage</b>, o amb <b>/usage</b> a la consola ([ajuda oficial](https://antigravity.google/docs/plans)).

Alguns plans permeten continuar fent servir el servei amb un pagament addicional quan s'esgota el límit. Convé comprovar si aquesta opció està activada abans de deixar que un agent treballi sol.

## Revisar com van {#revision}

{{prompt:agente-revisar}}

Al diari es fa una revisió semblant cada setmana.
