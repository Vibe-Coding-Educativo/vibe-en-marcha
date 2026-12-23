La primera versió de l'aplicació de fraccions, creada amb Google AI Studio, funcionava. En fallar expressament van aparèixer dos problemes: donava la solució al moment, sense deixar pensar, i l'explicava amb «productes en creu», que als 11 anys no se solen haver estudiat. Es va demanar un sol canvi.

{{prompt:ejemplo-iteracion}}

<div class="antes-despues">

{{captura:iterar-antes.webp|En fallar, l'aplicació mostra la resposta correcta i esmenta els productes en creu|Abans: al primer error apareix la solució.}}

{{captura:iterar-despues.webp|En fallar, l'aplicació mostra dues barres de longitud diferent i ofereix un altre intent|Després: una pista amb dibuix i una altra oportunitat.}}

</div>

Va quedar comprovat fallant dues vegades: la primera dona la pista i la segona explica la solució amb una multiplicació. La iteració següent començaria per una altra cosa, com provar-la al mòbil.
