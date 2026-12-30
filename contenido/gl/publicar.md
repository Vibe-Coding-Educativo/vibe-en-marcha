paso: 0
titulo: Onde publicar
entrada: Para compartir unha aplicación xa probada. O sitio depende de quen ten que vela e de canto tempo debe durar.

## Conseguir unha ligazón para o alumnado {#enlace}

::: paso
### Subir a aplicación

- **Se o centro ten aula virtual**, o máis sinxelo é subir alí o ficheiro, en [Moodle](#moodle) ou en [Classroom](#classroom). Non fai falta outra conta e só entran as persoas autorizadas.
- **Se non a ten**, [Netlify Drop](#netlify) dá unha ligazón ao arrastrar o cartafol. Calquera que a teña pode abrir a aplicación.
- **Se se creou en Google AI Studio** cunha conta persoal, [pódese publicar desde alí](#ai-studio), sen descargala.
- **Para unha proba rápida**, serve [a ligazón do chatbot](paso-1.html#compartir), se a ofrece. Pode pedir unha conta.
:::

::: paso
### Probar a ligazón antes de dala

Ábrese nunha xanela privada do navegador e nun móbil. Ten que aparecer a actividade e funcionar, sen mostrar a conversa coa IA nin datos persoais. Se pide iniciar sesión, o alumnado tamén terá que facelo.
:::

## Elixir outro sitio

| Que se necesita | Onde | Vantaxe | Límite |
|---|---|---|---|
| **Probala hoxe cun grupo** | A ligazón para compartir do chatbot ou da web onde se creou | É inmediato | Depende desa plataforma: pode non ofrecela ou pedir unha conta para abrila |
| **Que a use o alumnado do centro** | A aula virtual, como Moodle ou Classroom | Queda xunto ao resto da materia | Só a ven as persoas con acceso á aula |
| **Unha web pública e duradeira** | [GitHub Pages](github.html) | É gratis, e garda todas as versións | Coa conta gratuíta, os ficheiros son públicos |
| **Unha web pública sen utilizar GitHub** | [Netlify Drop](https://app.netlify.com/drop) | Arrástrase o cartafol e obtense unha ligazón | Hai que entrar cunha conta: sen ela, a páxina pide un contrasinal e dura unha hora |
| **Compartir un ficheiro ZIP ou de eXeLearning** | [Visor Web-ZIP](https://visor-webzip.github.io/) | Ábrese cunha ligazón, sen ter unha web | O ficheiro debe estar nun sitio público, como unha nube |

Hai moitos máis, como [Codeberg Pages](https://codeberg.page), dunha asociación sen ánimo de lucro, ou [Cloudflare Pages](https://pages.cloudflare.com). Ante a dúbida, **para algo que se vai utilizar durante anos convén GitHub Pages**: é onde están publicadas máis da metade das aplicacións do [repositorio de recursos de Vibe Coding Educativo](https://vibe-coding-educativo.github.io/app_edu/).

{{boton:Publicar con GitHub, con axuda da IA|github.html}}

## Como se fai

::: plegado Subila a unha aula virtual con Moodle {#moodle}
1. Na materia, actívase o modo de edición.
2. No tema elixido, engádese un recurso de tipo «Ficheiro».
3. Escríbese o nome e arrástrase o [ficheiro HTML](ayuda:html) ao recadro dos ficheiros.
4. Nas opcións de aparencia, elíxese «Abrir» para que ocupe toda a xanela.
5. Gárdase e próbase co rol de estudante.

{{captura:moodle-recurso.webp|Xanela de Moodle para engadir unha actividade ou un recurso, con «Archivo» sinalado|Moodle: co modo de edición activado, o botón «+» do tema abre esta xanela. Elíxese «Ficheiro» («Archivo» na imaxe).}}

{{captura:moodle-apariencia.webp|Axustes do recurso en Moodle: o ficheiro xa subido e, na aparencia, a opción «Abrir» sinalada|Moodle: o ficheiro xa está no recadro e, na aparencia, elixiuse «Abrir».}}

Se a aplicación ten varios ficheiros, súbese o ZIP, descomprímese alí mesmo e márcase «index.html» como ficheiro principal.
:::

::: plegado Poñela en Google Classroom {#classroom}
1. Créase unha tarefa ou un material e, en «Anexar», elíxese «Cargar».
2. Engádese o [ficheiro HTML](ayuda:html) e déixase que o alumnado só o poida ver.
3. Publícase, ábrese e compróbase que aparece a actividade.

{{captura:classroom-adjuntar.webp|Un material de Classroom co ficheiro HTML anexado e os botóns «Subir» e «Publicar» sinalados|Classroom: con «Cargar» («Subir» na imaxe) anéxase o ficheiro, que queda debaixo da descrición. Despois prémese «Publicar».}}

Desde decembro de 2026, [Drive mostra a aplicación en marcha](https://workspaceupdates.googleblog.com/2026/12/preview-html-files-natively-in-google-drive.html), en vez do seu código. Todo ten que estar [nun só ficheiro](imagenes.html#comprobar), que se lle pode pedir á IA. Google anúnciao para o navegador, así que no móbil hai que probalo antes. Se non se ve ben, engádese unha ligazón, por exemplo a de [Google Sites](#sites).
:::

::: plegado Poñela en Google Sites {#sites}
1. Súbese o ficheiro HTML a Google Drive e ábrese.
2. En «Abrir con», elíxese «Google Sites». Créase un sitio coa aplicación dentro.
3. Prémese «Publicar» e decídese se pode velo calquera ou só algunhas persoas.
4. Cópiase a ligazón, que tamén serve para Classroom.

{{captura:drive-sites.webp|Unha aplicación aberta en Google Drive, co menú «Abrir con» despregado e «Google Sites» sinalado|Google Drive: a aplicación xa funciona ao abrir o ficheiro, e desde «Abrir con» pasa a Google Sites.}}

{{captura:sites-publicar.webp|Xanela de publicación de Google Sites, con quen pode ver o sitio e «Publicar» sinalados|Google Sites: arriba escríbese o final do enderezo. En «Gestionar» decídese quen pode ver o sitio.}}

Se o sitio xa existe, [insírese nunha das súas páxinas](https://support.google.com/sites/answer/90569?hl=gl): «Inserir», outra vez «Inserir», a opción de inserir código, e pégase o código completo.

Ao volver entrar, a aplicación pode ter esquecido o que gardou. Se fai falta conservalo, pídeselle á IA un botón para descargalo.
:::

::: plegado Publicala con Netlify Drop {#netlify}
1. Éntrase en [Netlify Drop](https://app.netlify.com/drop) cunha conta. Sen ela, a páxina pide un contrasinal e bórrase ao cabo dunha hora.
2. Arrástrase o cartafol da aplicación. O ficheiro principal debe chamarse «index.html».
3. Cópiase a ligazón e ábrese nunha xanela privada. Se non se ve, o proxecto está como privado e hai que facelo público en Netlify.

{{captura:netlify-drop.webp|Páxina de Netlify Drop cun recadro para arrastrar o proxecto|Netlify Drop: o cartafol, o ZIP ou o ficheiro HTML arrástrase ao recadro.}}

{{captura:netlify-enlace.webp|Netlify mostra o enderezo da páxina publicada, cos botóns para copialo e abrilo|Netlify, sen conta: á dereita está a ligazón, e á esquerda, o contrasinal e o tempo que queda. Con «Claim this site» gárdase nunha conta.}}
:::

::: plegado Publicala desde Google AI Studio {#ai-studio}
É gratis e non pide tarxeta, cun máximo de 10 aplicacións publicadas. Fai falta unha conta persoal de Google: coas de centro ou de traballo (Google Workspace) non se pode publicar gratis, e [tampouco con todas as persoais](https://aistudio.google.com/docs/aistudio-deploying).

1. Coa aplicación aberta, prémese «Publish» ou «Publicar», arriba á dereita.
2. Se aparece «Get started», prémese e confírmase con «Continue». Se aparece «Continue with free URL», elíxese.
3. Prémese «Publish your app» e agárdase a que saia a ligazón. Calquera que a teña pode abrir a aplicación.

{{captura:web-publicar.webp|Barra superior de Google AI Studio co botón «Publicar» sinalado|Google AI Studio: o botón está arriba á dereita.}}

{{captura:web-publicar-empezar.webp|Panel de Google AI Studio co botón «Get started» sinalado|O primeiro paso para publicar. A conversa e o código seguen sendo privados.}}

{{captura:web-publicar-sin-plan.webp|Aviso «You are not eligible for the Starter Tier» e un menú para elixir un proxecto de Google Cloud|Se aparece «You are not eligible for the Starter Tier», esa conta non pode publicar gratis: para seguir, Google pide un proxecto de pagamento.}}

Se a conta non o permite, pódese [preparar a aplicación para outro sitio](si-algo-falla.html#estatica).

**Se a aplicación leva IA dentro**, por exemplo para inventar preguntas, non convén publicala así. [As condicións de Google](https://aistudio.google.com/docs/terms) non o permiten se é probable que a usen menores de 18 anos. Ademais, no Espazo Económico Europeo, Suíza e o Reino Unido esixen o servizo de pagamento para ofrecela a outras persoas, tamén adultas. O máis sinxelo é [que leve os contidos incluídos](si-algo-falla.html#sin-ia).
:::

::: plegado Cambiala despois sen dar outra ligazón {#cambiar}
Cámbiase a aplicación dentro do sitio onde xa está. Se se publica outra vez desde o principio, sae outra ligazón e quedan dúas versións.

- **Moodle.** Edítase o mesmo recurso: bórrase o ficheiro antigo, arrástrase o novo e gárdase. Se son varios ficheiros, vólvese marcar «index.html» como principal.
- **Classroom.** Edítase a tarefa ou o material, quítase o ficheiro antigo, engádese o novo e gárdase. Se se publicou en varias clases, repítese en cada unha.
- **Google Sites.** Ábrese o sitio xa creado, sen pasar por «Abrir con», que crea outro. Quítase a aplicación antiga, [insírese o código novo](#sites) e prémese «Publicar». Se aparecen as dúas versións para comparalas, prémese «Publicar» outra vez.
- **Netlify.** Éntrase no proxecto que xa existe e arrástrase o cartafol novo ao recadro de «Production deploys».
- **GitHub.** Pídeselle á IA, co prompt de [Actualizar a páxina](github.html#actualizar-la-pagina).

Despois ábrese a ligazón de sempre nunha xanela privada e compróbase que aparece o cambio. Nunha aula virtual haberá que iniciar sesión. Se sae a versión anterior, [pode tardar uns minutos](si-algo-falla.html#los-cambios-no-aparecen-en-la-web).
:::

## Privacidade e control {#privacidad}

Unha aplicación publicada queda en mans da empresa ou da institución que xestiona o sitio. **Se non envía datos persoais, o risco é pequeno. Se envía nomes, respostas ou notas a un servidor, ten que ser un autorizado polo centro**, nunca unha web calquera. Para ver o traballo da clase, [hai unha forma máis sinxela](#recoger).

**Para non depender de ningún sitio, convén gardar sempre unha copia dos ficheiros no ordenador.** Se a empresa cambia as condicións ou pecha, a aplicación pódese levar a outro lugar.

A propia aplicación tamén pode enviar datos sen que se note, por exemplo ao cargar tipos de letra, vídeos ou contadores doutras webs. Antes de publicala, pídeselle á IA que o revise:

{{prompt:revisar-privacidad}}

::: plegado Para saber máis: que sabe cada sitio de quen entra {#que-sabe}
- **Ligazón do chatbot ou da web onde se creou.** É onde menos control se ten: a empresa decide canto tempo funciona e que persoas poden abrila. Se pide unha conta, sabe ademais quen entra. Se a aplicación utiliza IA, tamén recibe o que se escribe nela.
- **Aula virtual.** É onde máis control hai, sempre que a xestione o centro ou a administración educativa: os datos quedan alí e só entran as persoas autorizadas.
- **Classroom e Google Sites.** Os ficheiros quedan en Google. Convén usar a conta do centro e non pedir datos do alumnado.
- **GitHub Pages, Netlify e Cloudflare Pages.** Son de empresas estadounidenses; GitHub pertence a Microsoft. O alumnado non ten que rexistrarse, pero a empresa recibe o enderezo IP de cada visita, e [GitHub gárdao por seguridade](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages). Calquera persoa pode copiar o que se publica, e ao borralo non desaparecen esas copias.
- **Codeberg Pages.** É dunha asociación alemá, que [recorta o enderezo IP](https://codeberg.org/codeberg/org/src/branch/main/PrivacyPolicy.md) nos seus rexistros. Tamén é público.
- **Visor Web-ZIP.** O ficheiro segue na nube onde se subiu, que recibe cada visita. O seu enderezo pode pasar ademais por servizos intermedios, así que non debe conter datos persoais.
:::

## Antes de dar a ligazón

::: plegado Recoller o traballo do alumnado {#recoger}
Non fai falta unha base de datos. Ao rematar, a aplicación mostra un resumo, e cada persoa entrégao na aula virtual, onde xa se sabe quen é.

1. Pídeselle á IA, por exemplo: «Ao rematar, mostra un resumo coas respostas e os intentos, e un botón para gardalo en PDF ou imprimilo. Non pidas o nome nin envíes nada a internet».
2. Próbase nos dispositivos que se van utilizar. Se o botón non funciona nalgún, serve unha captura de pantalla do resumo.
3. En Moodle ou en Classroom créase unha tarefa que permita entregar ficheiros, e cada persoa anexa alí o seu.

Nunha práctica de fraccións, por exemplo, o resumo pode mostrar que exercicios necesitaron unha segunda oportunidade, e con iso decídese que repasar. É información para o docente, non unha nota posta pola aplicación.

**Se de verdade fai falta reunir as respostas nunha base de datos**, ten que estar nun servizo autorizado polo centro, e consúltase antes de creala.
:::

::: plegado Engadir a licenza e o uso de IA
O pé da aplicación debe dicir quen a fixo, con que [licenza](ayuda:licencia) se pode reutilizar e que se creou con IA.

{{prompt:licencia}}
:::

::: plegado Dala a coñecer a outros docentes {#darla-a-conocer-a-otros-docentes}
A comunidade [Vibe Coding Educativo](https://vibe-coding-educativo.github.io/) reúne aplicacións dos seus membros no seu [repositorio de recursos](https://vibe-coding-educativo.github.io/app_edu/). Hai [dúas condicións](https://vibe-coding-educativo.github.io/app_edu/ayuda.html): que a aplicación sexa gratuíta, sen versións de pagamento, e que o seu código teña unha [licenza aberta](ayuda:licencia). Por iso, antes de enviala [engádense a licenza e o uso de IA](#anadir-la-licencia-y-el-uso-de-ia).

1. Publícase a aplicación e compróbase que a ligazón se abre nunha xanela privada, sen pedir unha conta.
2. Éntrase no [grupo de Telegram](https://t.me/vceduca) da comunidade.
3. Envíase a ligazón ao [Bot de IA Educativa](https://t.me/IAEducativa_bot), tamén en Telegram. O bot le a aplicación e prepara a súa ficha.
4. Revísase a ficha e dáselle o visto e prace. Entón publícase no repositorio.

Para cambiala ou quitala máis adiante, escríbeselle ao bot «/misrecursos».
:::
