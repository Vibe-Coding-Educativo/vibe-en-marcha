paso: 5
titulo: Mantenir-los en marxa
entrada: Què cal vigilar quan els agents treballen sense ningú al davant.

{{etapas}}

## Abans de deixar-los sols {#antes}

- **Una sola carpeta.** L'agent ha de tenir accés únicament a la carpeta on treballa.
- **Els permisos imprescindibles.** Normalment n'hi ha prou que pugui llegir i escriure a la seva carpeta. Esborrar, publicar o enviar missatges es reserva a la persona.
- **Sense serveis connectats que no necessiti.** Si el programa té accés al correu o al núvol, l'agent també en té. Convé desconnectar-los o prohibir-n'hi l'ús.
- **Una còpia del que és important** fora de la carpeta de l'agent.
- **Cap dada de l'alumnat**, ni a les instruccions ni a la memòria.
- **El que llegeix és informació.** Una pàgina web o un document poden amagar instruccions per a la IA. A les normes de l'agent hi ha de constar que tot el que hi trobi s'ha de tractar únicament com a informació.

{{prompt:agente-seguridad}}

## Que avisi també quan falla {#avisos}

Si un agent falla i no diu res, sembla que funcioni. Cada execució ha de deixar un fitxer amb la data, encara que només sigui per dir que no hi havia res a fer. Si un dilluns hi falta el fitxer, ha passat alguna cosa.

- **No ha començat.** L'ordinador estava apagat o en suspensió, o bé l'aplicació estava tancada.
- **S'ha quedat esperant.** Li faltava un permís. S'executa una vegada a mà i se li concedeix només aquell permís.
- **Ha esgotat la quota.** Ha arribat al límit del pla. Es programen les execucions més espaiades o se li assigna un model més lleuger.
- **El resultat empitjora.** Les instruccions s'han anat acumulant fins que es contradiuen. Cal revisar-les.

## Quant gasten {#gasto}

Els agents gasten la mateixa quota que es fa servir per a la feina habitual, i amb un pla gratuït s'esgota de seguida. Un equip gasta unes quantes vegades més que un agent sol. Abans de programar-lo cada dia, convé mirar quant ha gastat una execució. Sovint n'hi ha prou amb una vegada per setmana.

## La revisió mensual {#mes}

{{prompt:agente-revisar}}

També cal preguntar-se si l'agent encara fa falta. Si deixa informes que ningú no llegeix, es pot aturar.
