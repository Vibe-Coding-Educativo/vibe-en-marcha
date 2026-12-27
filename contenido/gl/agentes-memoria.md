paso: 5
titulo: Que aprendan do que xa se fixo
entrada: Para non comezar de cero cada vez. O axente lembra o que se lle corrixiu e cada traballo novo toma como modelo os anteriores.

{{etapas}}

## Corrixir unha vez, non cada semana

Normalmente, cada sesión comeza sen lembrar a anterior. No Diario de IA Educativa mediuse: en vinte noites houbo [234 correccións ao axente que redacta](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0119-la-experiencia-de-los-agentes.md), case sempre sobre o mesmo. Desde entón, os axentes anotan o que se lles corrixe e len esas notas antes de comezar.

{{prompt:agente-memoria}}

Desta experiencia saen tres regras:

- **As notas concretas funcionan mellor ca os consellos.** Dicir que hai que buscar antes de entregar reduciu os fallos; «explica as palabras técnicas» non os reduciu.
- **As notas teñen un límite.** O que se repite xúntase e o que xa non vale retírase.
- **Hai que comprobar se serven.** Se o fallo persiste, cámbiase a nota.

## Un traballo serve de modelo para o seguinte {#modelo}

Os axentes que poñen ao día esta guía fixéronse a partir dos do diario. Aproveitouse que un corrixe e outro comproba de cero, e que ningún pode publicar pola súa conta. Cambiouse o ritmo: o diario sae cada noite, pero na guía un programa vixía os datos cada día e os axentes traballan [unha vez por semana](creditos.html#mantenimiento).

Para facer o mesmo, cóntase en que consiste o novo traballo e engádese:

{{formulario:agente-modelo}}

Na proba pediuse revisar as imaxes tomando como modelo a revisión de ligazóns. A IA atopou as notas daquel traballo, mantivo o informe breve cos fallos ao principio e a segunda comprobación, e explicou que cambiaba por se tratar de imaxes.

## A memoria expandida {#expandida}

Para tomar un traballo como modelo, a IA ten que poder atopalo e saber por que se fixo así. A [memoria expandida](https://jjdeharo.github.io/memoria-expandida/gl/) é un sistema libre que o fai posible. Compártena todos os axentes do ordenador: o que se lle corrixe a un sérvelles aos demais e o que se resolveu nun proxecto aprovéitase no seguinte. Ten catro capas:

{{info:memoria}}

Unha revisión diaria mantena ao día. Para tela abonda cun axente instalado no ordenador, de escritorio ou de consola (Claude Code, Codex ou Antigravity), sen servidor. Nas versións web non funciona, porque non poden ler nin escribir os ficheiros do ordenador. Instálase **unha vez en cada ordenador**, non dentro de cada proxecto.

As notas conteñen información persoal: quedan no ordenador e non se deben subir a un repositorio público.

::: paso {#instalar-memoria}
### Abrir unha conversa nova

Ábrese o [programa do ordenador](paso-3.html) ou a [consola](paso-4.html) e comézase unha conversa nova. No programa de Claude úsase a lapela **Code**, con **Local**, e no de ChatGPT, a parte de **Codex**: o chat normal non serve. Non fai falta usar o cartafol de ningún proxecto: vale un novo e baleiro.
:::

::: paso
### Pegar o prompt e envialo

{{prompt:memoria-expandida}}

O programa pode pedir [permiso](ayuda:permiso) para descargar, executar ou instalar Python, que a memoria necesita (versión 3.9 ou posterior). Convén ler o que quere facer antes de aceptar.
:::

::: paso
### Contestar e comprobar

Pregunta, dunha en unha, só o que non pode pescudar. Crea a memoria no cartafol «memoria-expandida», dentro do cartafol persoal (o do usuario do ordenador); se se prefire outro sitio, indícaselle. Ao rematar conta que montou, onde está e como se quita. Para comprobalo, ábrese outra conversa e pregúntase: «Que sabes de min?».
:::

Desde entón trabállase como sempre, cada proxecto no seu cartafol: cada un garda as súas notas e o que serve para todos vai á memoria común. Se hai varios axentes, non hai que repetir a instalación, que xa engade as instrucións a cada un. Convén ler as notas de cando en vez, porque os axentes seguen tamén as que están mal.

## Gardar un xeito de traballar {#oficio}

{{info:oficio}}

Un xeito de traballar que se repite en varios proxectos pódese gardar como unha [«skill»](ayuda:skill). Antes de instalar unha feita por outra persoa, convén ler [este aviso](buenas-practicas.html#skills).

{{prompt:agente-skill}}

## Que facer agora

Cando cun axente non abonda, pódese [formar un equipo](agentes-equipo.html).
