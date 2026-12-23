paso: 5
titulo: Donar-los memòria
entrada: Perquè un agent no repeteixi els errors que ja se li han corregit. Serveix tant per a un sol agent com per a un equip.

{{etapas}}

## Que recordi el que aprèn

Normalment, cada sessió comença sense recordar l'anterior: el que es corregeix un dilluns s'oblida el dilluns següent. Això es resol amb un fitxer que l'agent llegeix en començar i posa al dia en acabar.

{{prompt:agente-memoria}}

Convé llegir aquest fitxer de tant en tant. Si hi ha cap nota errònia, l'agent la seguirà igualment.

## Instruccions, «skills» i memòria {#oficio}

{{info:oficio}}

El que es repeteix en diversos agents es pot guardar en una [«skill»](ayuda:skill). Abans d'instal·lar-ne una de tercers, convé llegir [aquest avís](buenas-practicas.html#skills).

{{prompt:agente-skill}}

## La memòria expandida {#expandida}

Quan es treballa amb diversos agents o programes, cadascun acaba sabent coses diferents. La [memòria expandida](https://jjdeharo.github.io/memoria-expandida/ca/) és un sistema lliure que tots comparteixen: el que es corregeix a un serveix per als altres. Té quatre capes:

{{info:memoria}}

Una revisió diària la posa al dia: agrupa el que es repeteix i corregeix el que ha canviat. Funciona al mateix ordinador amb Claude Code, Codex i Antigravity. La IA l'instal·la amb aquest prompt:

{{prompt:memoria-expandida}}

Les notes contenen informació personal. Per això es queden a l'ordinador i no s'han de pujar a cap repositori públic.

## Què fer ara

Amb un agent que treballa sol i recorda el que aprèn, es pot [formar un equip](agentes-equipo.html).
