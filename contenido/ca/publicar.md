paso: 0
titulo: On publicar
entrada: Per compartir una aplicació ja provada. El lloc depèn de qui l'ha de veure i de quant temps ha de durar.

## Aconseguir un enllaç per a l'alumnat {#enlace}

::: paso
### Pujar l'aplicació

- **Si el centre té aula virtual**, el més senzill és [pujar-hi el fitxer](#moodle). No cal cap altre compte i només hi entren les persones autoritzades.
- **Si no en té**, [Netlify Drop](#netlify) dona un enllaç en arrossegar la carpeta. Qualsevol persona que el tingui la pot obrir.
- **Per a una prova ràpida**, serveix [l'enllaç del xatbot](paso-1.html#compartir), que pot demanar un compte.
:::

::: paso
### Provar l'enllaç abans de donar-lo

S'obre en una finestra privada del navegador i en un mòbil. Ha d'aparèixer l'activitat i funcionar, sense mostrar la conversa amb la IA ni dades personals. Si demana iniciar sessió, l'alumnat també ho haurà de fer.
:::

## Triar un altre lloc

| Què cal | On | Avantatge | Límit |
|---|---|---|---|
| **Provar-la avui amb un grup** | L'enllaç que dona el xatbot o la web per compartir l'aplicació | És immediat | Depèn d'aquella plataforma, que pot demanar un compte per obrir-la |
| **Que la faci servir l'alumnat del centre** | L'aula virtual, com Moodle | Queda al costat de la resta de l'assignatura | Només la veuen les persones amb accés a l'aula |
| **Una web pública i duradora** | [GitHub Pages](github.html) | És gratuït, i guarda totes les versions | Amb el compte gratuït, els fitxers són públics |
| **Una web pública sense fer servir GitHub** | [Netlify Drop](https://app.netlify.com/drop) | S'arrossega la carpeta i s'obté un enllaç | Cal entrar amb un compte: sense, la pàgina demana una contrasenya temporal |
| **Compartir un fitxer ZIP o d'eXeLearning** | [Visor Web-ZIP](https://visor-webzip.github.io/) | S'obre amb un enllaç, sense tenir una web | El fitxer ha de ser en un lloc públic, com un núvol |

N'hi ha molts més, com [Codeberg Pages](https://codeberg.page), d'una associació sense ànim de lucre, o [Cloudflare Pages](https://pages.cloudflare.com). En cas de dubte, **per a una aplicació que es farà servir durant anys convé GitHub Pages**: és on hi ha publicades més de la meitat de les aplicacions del [repositori de recursos de Vibe Coding Educativo](https://vibe-coding-educativo.github.io/app_edu/).

{{boton:Publicar amb GitHub, amb ajuda de la IA|github.html}}

## Com es fa

::: plegado Pujar-la a una aula virtual amb Moodle {#moodle}
1. A l'assignatura, s'activa el mode d'edició.
2. Al tema triat, s'afegeix un recurs de tipus «Fitxer».
3. S'escriu el nom i s'arrossega el [fitxer HTML](ayuda:html) al requadre dels fitxers.
4. A les opcions d'aparença, es tria «Obre» perquè ocupi tota la finestra.
5. Es desa i es prova amb el rol d'estudiant.

Si l'aplicació té diversos fitxers, es puja el ZIP, es descomprimeix allà mateix i es marca «index.html» com a fitxer principal.
:::

::: plegado Publicar-la amb Netlify Drop {#netlify}
1. S'entra a [Netlify Drop](https://app.netlify.com/drop) amb un compte. Sense, la pàgina queda protegida amb una contrasenya temporal.
2. S'arrossega la carpeta de l'aplicació. El fitxer principal s'ha de dir «index.html».
3. Es copia l'enllaç i s'obre en una finestra privada. Si no es veu, el projecte està com a privat i cal fer-lo públic a Netlify.

{{captura:netlify-drop.webp|Pàgina de Netlify Drop amb un requadre per arrossegar-hi el projecte|Netlify Drop: la carpeta, el ZIP o el fitxer HTML s'arrossega al requadre.}}
:::

## Privacitat i control {#privacidad}

Una aplicació publicada queda en mans de l'empresa o la institució que gestiona el lloc. **Si no envia dades personals, el risc és petit. Si envia noms, respostes o notes a un servidor, ha de ser un d'autoritzat pel centre**, mai una web qualsevol.

- **Enllaç del xatbot o de la web on s'ha creat.** És on es té menys control: l'empresa decideix quant de temps funciona i quines persones el poden obrir. Si demana un compte, a més sap qui hi entra. Si l'aplicació utilitza IA, també rep el que s'hi escriu.
- **Aula virtual.** És on hi ha més control, sempre que la gestioni el centre o l'administració educativa: les dades es queden allà i només hi entren les persones autoritzades.
- **GitHub Pages, Netlify i Cloudflare Pages.** Són d'empreses estatunidenques; GitHub pertany a Microsoft. L'alumnat no s'ha de registrar, però l'empresa rep l'adreça IP de cada visita, i [GitHub la desa per seguretat](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages). Qualsevol persona pot copiar el que es publica, i en esborrar-ho no desapareixen aquestes còpies.
- **Codeberg Pages.** És d'una associació alemanya, que [retalla l'adreça IP](https://codeberg.org/codeberg/org/src/branch/main/PrivacyPolicy.md) als seus registres. També és públic.
- **Visor Web-ZIP.** El fitxer continua al núvol on s'ha pujat, que rep cada visita. A més, la seva adreça pot passar per serveis intermedis, de manera que no ha de contenir dades personals.

**Per no dependre de cap lloc, convé desar sempre una còpia dels fitxers a l'ordinador.** Si l'empresa canvia les condicions o tanca, l'aplicació es pot portar a un altre lloc.

La mateixa aplicació també pot enviar dades sense que es noti, per exemple en carregar tipus de lletra, vídeos o comptadors d'altres webs. Abans de publicar-la, es demana a la IA que ho revisi:

{{prompt:revisar-privacidad}}

## Abans de donar l'enllaç

::: plegado Afegir la llicència i l'ús d'IA
El peu de l'aplicació ha de dir qui l'ha feta, amb quina [llicència](ayuda:licencia) es pot reutilitzar i que s'ha creat amb IA.

{{prompt:licencia}}
:::

::: plegado Donar-la a conèixer a altres docents
La comunitat [Vibe Coding Educativo](https://vibe-coding-educativo.github.io/) reuneix aplicacions dels seus membres al seu repositori de recursos i resol dubtes al seu [grup de Telegram](https://t.me/vceduca).
:::
