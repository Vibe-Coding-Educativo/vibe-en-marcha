paso: 5
titulo: Formar un equipo
entrada: Cando cun axente non abonda, repártese o traballo entre varios. O equipo medra pouco a pouco, a medida que se ve que falta.

{{etapas}}

## Cada problema indica que engadir {#crecer}

O [Diario de IA Educativa](https://diarioiaeducativa.github.io/redaccion.html) escríbeo cada noite unha redacción de axentes. Comezou con sete e, sete semanas despois, ten 18. Estes son algúns dos problemas que a fixeron medrar:

- **Un debuxo saíu con manchas negras e ninguén o mirara.** Engadiuse [un axente que revisa os debuxos](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0005-revision-de-dibujos.md), ademais dun programa que comproba as cores e os rótulos.
- **Ninguén vixiaba as normas de estilo**, porque a quen revisaba os datos xa lle chegaba con ese traballo. Engadiuse [un corrector](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0083-revision-de-estilo-cada-noche-con-programa-y-con-corrector.md).
- **Un fallo podía deixar un día sen diario.** Preparáronse [artigos de reserva](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0021-ningun-dia-sin-numero.md).
- **Os fallos da madrugada quedaban pendentes de que alguén os arranxase.** Engadiuse [un axente que os arranxa](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0087-un-agente-reparador-para-cualquier-fallo.md).

A regra vale para calquera traballo: primeiro vese o problema e despois decídese se o resolve outro axente, un programa sen IA ou un cambio nas instrucións.

Este é hoxe o percorrido dun artigo:

{{info:equipo}}

Outro exemplo é [o equipo que mantén ao día esta guía](creditos.html#mantenimiento).

## Comezar por quen revisa {#dos}

O axente que revisa é distinto do que fixo o traballo e volve ás fontes en vez de fiarse do que está escrito.

{{formulario:agente-equipo}}

Na proba, a IA deu por rota unha ligazón que funcionaba. O axente que revisaba, sen saber que había un erro, abriu a páxina orixinal e atopouno.

## Que convén acordar coa IA {#reparto}

- **Que pasa co que non supera a revisión.** No diario, un dato que non se pode confirmar retírase e un debuxo que non se entende devólvese.
- **Cantas veces pode volver atrás** un traballo, para que non dea voltas sen fin.
- **Que parte pode facer un programa sen IA.** Para contar, medir, comprobar ligazóns e publicar non fai falta un axente.
- **Que modelo utiliza cada un.** No mantemento desta guía, un lixeiro filtra os cambios, outro corríxeos e o máis capaz compróbaos.
- **Canto pode gastar.** Cada axente que se engade aumenta o consumo: convén [medilo](agentes-cuidados.html#credito).
- **Que decide sempre a persoa**: o que se publica e o que cambia as normas.

## Que facer agora

Un equipo que traballa só precisa algo de atención: [como mantelo en marcha](agentes-cuidados.html).
