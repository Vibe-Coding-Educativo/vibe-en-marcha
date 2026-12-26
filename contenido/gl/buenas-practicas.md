paso: 0
titulo: Boas prácticas
entrada: Costumes que aforran tempo e evitan problemas. Serven para os cinco pasos.

## Conversar coa IA {#conversar}

**Un prompt serve para comezar; a aplicación faise conversando.** A IA coñece a técnica, e cada docente coñece o seu grupo. Ao falar xúntanse as dúas cousas, e iso non cabe nun texto escrito de antemán.

Esta conversa é real. Fíxose en castelán para a guía con Claude, sen utilizar ningún modelo. As respostas da IA están abreviadas.

{{dialogo}}

{{captura:dialogo-tabla.webp|Táboa con catro cadros: obxectos grandes e pequenos que aboian, e grandes e pequenos que afunden|A última pantalla, despois da conversa. A primeira versión só tiña dúas listas: os que aboian e os que afunden.}}

{{boton:Abrir a aplicación|../aplicaciones/es/flota.html}}

Hai catro cousas que a fixeron avanzar, e serven para calquera outra:

- **Contar a dificultade, non a aplicación.** A idea saíu da conversa.
- **Pedir opinión.** A IA propuxo tres opcións, dixo cal prefería e preguntou como se ía utilizar.
- **Descartar cun motivo.** Unha gráfica difícil para esa idade deixouse fóra antes de creala.
- **Probar e contar as dúbidas.** Unha pregunta sobre o que podía entender a clase cambiou os obxectos e a pantalla final.

Tamén hai que saber decidir: a IA propón, ás veces con moita seguridade, e a persoa acepta, cambia ou rexeita. Unha aplicación feita así corresponde ao [nivel 4 do MIAE](evaluar.html#miae), o da cocreación.

### Que ademais quede bonita {#bonita}

Non fai falta unha IA especial nin saber deseño: serve calquera chatbot, como os do [paso 1](paso-1.html). Se non se lle di nada do aspecto, pode saír un deseño parecido a moitos outros. Isto tamén se fala:

1. **Dicir para quen é e que ambiente se busca**: «Que sexa visualmente atractiva, para alumnado de 8 anos, como un conto ilustrado».
2. **Pedir varios deseños antes de elixir**: «Ensíname tres estilos distintos da primeira pantalla».
3. **Ensinarlle un exemplo.** Achégase unha captura dunha páxina que guste e díselle por que: as cores, o tipo de letra ou a orde. Tómase o estilo, sen copiar as imaxes nin os logotipos.
4. **Contar o que se ve**, e pedir os cambios dun en un: «Todo parece igual de importante» ou «Os botóns vense apagados».
5. **Mirala nun móbil** e comprobar que o texto se le ben sobre o fondo.

::: plegado Para saber máis: sinalar na pantalla o que se quere cambiar {#senalar}
En Google AI Studio, a web do [paso 2](paso-2.html), hai un [modo de anotación](https://aistudio.google.com/docs/aistudio-build-mode) («Annotation mode»): márcase unha parte da aplicación e escríbese que cambio se quere.
:::

## Repetir ata que quede ben {#repetir}

Case ningunha aplicación queda ben á primeira. A primeira versión serve para ver a idea funcionando; as seguintes convértena en algo que se pode levar á aula. **A clave está en repetir con orde.**

{{ciclo}}

- **Probar como o alumnado.** Responder mal, deixar ocos, premer dúas veces, chegar ao final e abrila nun móbil.
- **Falar dun cambio cada vez.** Con cinco cambios xuntos, é difícil saber cal estragou algo.
- **Dicir qué se ve e qué se esperaba.** «Non funciona» non axuda; «ao premer Seguinte no último exercicio non pasa nada, e debería saír o resumo», si. Tamén se pode pegar unha captura de pantalla.
- **Gardar cada versión que funciona**, antes de pedir o cambio seguinte.
- **Parar a tempo.** Está rematada cando serve para a clase, non cando é perfecta.

### Un exemplo real

{{ejemplo-iteracion}}

### Da idea á aula {#aula}

1. **Elixir unha dificultade concreta**, como comparar fraccións. Tense que poder dicir nunha frase que se vai aprender.
2. **Contarlla á IA**, falar de como podería ser e crear a primeira versión, como no [paso 1](paso-1.html).
3. **Probar un acerto e un fallo.** Nos dous casos ten que quedar claro que pasou.
4. **Falar coa IA dun só problema**, por exemplo que dá a solución ao primeiro fallo, e decidir o cambio.
5. **Repetir as probas** e [revisar que o contido é correcto](evaluar.html).
6. **[Conseguir a ligazón](publicar.html#enlace)** e abrila desde fóra da propia conta.
7. **Gardar unha copia do ficheiro** para poder seguir outro día.

### Cando a IA non acerta

Se despois de dous ou tres intentos o fallo segue, insistir co mesmo adoita empeoralo. É mellor volver á última versión que funcionaba e pedir outro enfoque, ou comezar unha conversa nova coa aplicación e unha descrición clara do problema.

{{prompt:atasco}}

## Antes de comezar

- **Pensar primeiro na actividade**: que ten que aprender o alumnado, canto tempo hai e que verá ao equivocarse.
- **Concretar en lugar de asignar un papel.** Non fai falta comezar con «actúa como un experto»: mellora máis o resultado explicar que fará o alumnado e que debe ocorrer cando falle.
- **Comezar por pouco.** Unha actividade pequena que funciona amplíase mellor ca unha grande a medias.
- **Buscar se xa existe.** No [repositorio de recursos](https://vibe-coding-educativo.github.io/app_edu/) pode haber unha que sirva ou que se poida adaptar.

## Mentres se crea

- **Revisar os contidos en persoa.** A IA escribe coa mesma seguridade o correcto e o erróneo.
- **Non escribir datos do alumnado**, nin no prompt nin nos ficheiros.
- **Desconfiar do que non se pediu**: rexistros, contadores ou conexións con outros servizos.
- **Comprobar que se pode usar** co teclado, con letra grande e sen depender só da cor.
- [**Instalar só extensións de confianza.**]{#skills} As «skills» son instrucións que se engaden á IA, que as obedece sen máis. Algunhas son falsas: en decembro de 2026, a empresa de seguridade JFrog [atopou unhas 10.000](https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/), feitas para roubar contrasinais en Windows. Convén instalalas desde a web do seu autor, sen fiarse do número de descargas, e descartar as que pidan executar algo ao instalarse.

{{prompt:revisar}}

## Avaliar a aplicación coa VCER {#vcer}

A VCER (vibe coding educativo responsable) é unha avaliación que fai unha IA para saber se unha aplicación é adecuada para a aula. Revisa dez aspectos, entre eles o contido, os datos persoais, o funcionamento, a accesibilidade e a licenza, e remata cun resultado: recomendable, mellorable ou non recomendable.

1. **Abrir unha conversa nova**, mellor nunha IA distinta da que creou a aplicación, para que non dea por bo o seu propio traballo.
2. **Anexar dous ficheiros**: o [ficheiro HTML](ayuda:html) da aplicación e o [ficheiro de avaliación]({{vcer-md}}), que contén as instrucións para a IA.
3. **Enviar este prompt**:

{{prompt:evaluar}}

4. **Pedir as melloras que propón o informe**, dunha en unha, e volver avaliar.

A IA pode equivocarse, así que o contido revísao sempre unha persoa que coñeza a materia. En [Avaliar e declarar](evaluar.html#vcer) está o detalle, cun exemplo real.

## Antes de levala á aula

- **Probala nos aparellos do centro** e coa súa conexión, que pode bloquear algunhas webs.
- **Pedirlle a outra persoa que a use** sen explicarlle nada: onde dubida, falta algo.
- **Ter unha alternativa** por se ese día non funciona.
- **Consultar as dez recomendacións** de [Vibe coding responsable](https://vibe-coding-educativo.github.io/vibe-responsable/gl/guia.html) antes de publicala.
