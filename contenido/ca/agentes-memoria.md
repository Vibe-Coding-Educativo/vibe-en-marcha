paso: 5
titulo: Que aprenguin del que ja s'ha fet
entrada: Per no haver de començar de zero cada vegada. L'agent recorda les correccions que se li han fet i cada feina nova pren les anteriors com a model.

{{etapas}}

## Corregir-ho una vegada, no cada setmana

Normalment, cada sessió comença sense recordar l'anterior. Al Diario de IA Educativa ho van comptar: en vint nits es van fer [234 correccions a l'agent que redacta](https://github.com/diarioiaeducativa/periodico/blob/main/docs/adr/0119-la-experiencia-de-los-agentes.md), gairebé sempre sobre el mateix. Des d'aleshores, els agents anoten les correccions que se'ls fan i les llegeixen abans de començar.

{{prompt:agente-memoria}}

D'aquesta experiència en surten tres regles:

- **Les notes concretes funcionen millor que els consells.** Indicar què calia buscar abans de lliurar la feina va reduir els errors. Dir «explica els termes tècnics» no els va reduir.
- **Les notes tenen un límit.** S'agrupen les que es repeteixen i es treuen les que ja no serveixen.
- **Cal comprovar si serveixen.** Si l'error es repeteix, es canvia la nota.

## Una feina serveix de model per a la següent {#modelo}

Els agents que posen al dia aquesta guia es van fer a partir dels del diari. Es va aprofitar que un corregeix i l'altre comprova la feina des de zero, i que cap dels dos no pot publicar pel seu compte. Es va canviar el ritme: el diari surt cada nit, però a la guia un programa vigila les dades cada dia i els agents treballen [un cop per setmana](creditos.html#mantenimiento).

Per fer el mateix, s'explica la feina nova i s'hi afegeix:

{{formulario:agente-modelo}}

A la prova es va demanar que es revisessin les imatges prenent com a model la revisió d'enllaços. La IA va trobar les notes d'aquella feina, va mantenir l'informe breu amb els errors al principi i la segona comprovació, i va explicar què canviava pel fet de treballar amb imatges.

## La memòria expandida {#expandida}

Per prendre una feina com a model, la IA ha de poder trobar-la i saber per què es va fer d'aquella manera. La [memòria expandida](https://jjdeharo.github.io/memoria-expandida/ca/) és un sistema lliure que ho fa possible. La comparteixen tots els agents de l'ordinador: el que es corregeix a un serveix per als altres, i el que es va resoldre en un projecte s'aprofita en el següent. Té quatre capes:

{{info:memoria}}

Una revisió diària la posa al dia. Funciona al mateix ordinador amb Claude Code, Codex i Antigravity. La IA l'instal·la amb aquest prompt:

{{prompt:memoria-expandida}}

Les notes contenen informació personal. Per això es queden a l'ordinador i no s'han de pujar a cap repositori públic. Convé llegir-les de tant en tant, perquè els agents també segueixen les que són errònies.

## Guardar una manera de treballar {#oficio}

{{info:oficio}}

Una manera de treballar que es repeteix en diversos projectes es pot guardar en una [«skill»](ayuda:skill). Abans d'instal·lar-ne una de tercers, convé llegir [aquest avís](buenas-practicas.html#skills).

{{prompt:agente-skill}}

## Què fer ara

Quan amb un sol agent no n'hi ha prou, es pot [formar un equip](agentes-equipo.html).
