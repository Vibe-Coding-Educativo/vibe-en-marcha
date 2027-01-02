paso: 1
titulo: Unha páxina no chat
entrada: Para comezar desde cero. Só fai falta un navegador e unha conta nun chat de IA.

{{info:camino}}

## Crear o primeiro recurso {#crear-la-primera-aplicacion}

O recurso será unha aplicación: unha páxina interactiva que se abre no navegador.

::: paso
### Preparar o prompt

Para comezar abonda con indicar o tema e a idade: o resto do [prompt](ayuda:prompt) xa está escrito. Non é unha fórmula, e tamén se pode contar a idea con palabras propias. Se non se sabe que crear, hai [ideas para comezar](ideas.html).

{{formulario:paso-1-crear}}
:::

::: paso
### Pegalo nun chatbot

Serve calquera chatbot que poida crear páxinas web, tamén cunha conta gratuíta. Estes son algúns dos máis coñecidos:

{{chatbots}}

Hai moitos máis, como Qwen, DeepSeek, Copilot ou Mistral. Para elixir, pódense consultar as características de cada un na [comparativa de chatbots gratuítos](https://jjdeharo.github.io/comparativa-chatbots/).

{{captura:chat-prompt.webp|O prompt escrito no cadro de ChatGPT|O prompt en ChatGPT, antes de envialo.}}
:::

::: paso
### Probar a aplicación

Segundo o chatbot, a aplicación ábrese xunto á conversa ou descárgase como [ficheiro HTML](ayuda:html), que se abre con dobre clic. Ás veces o chat ensina só unha imaxe de mostra, como neste exemplo, e a aplicación está no botón de descarga.

Convén responder ben e mal a varias preguntas para ver como reacciona. Se non se abre ou non aparece o ficheiro, hai axuda [un pouco máis abaixo](#no-abre).

{{captura:chat-resultado.webp|Resposta de ChatGPT cunha mostra da actividade e o botón Descargar página HTML|Resposta de ChatGPT a ese prompt. A aplicación obtense con «Descargar página HTML».}}
:::


::: paso {#repetir}
{{incluir:comun-iterar}}
:::

## Se a aplicación non se abre {#no-abre}

::: plegado A IA deu código e non un ficheiro {#codigo}
Pídeselle o ficheiro con este prompt:

{{prompt:rescate}}

Se o chat non pode crear ficheiros, cópiase todo o código, pégase nun editor de texto sinxelo, como o Bloc de notas, e gárdase cun nome rematado en .html, por exemplo «fraccions.html». En Mac, TextEdit debe estar en modo de texto sen formato. Tamén se pode probar con outro chatbot.
:::

::: plegado Non aparece ningún botón para descargar {#descarga}
Se a aplicación se ve xunto á conversa, é unha vista previa e xa se pode probar. Para gardala, búscase unha frecha cara a abaixo ou un menú ao seu carón. Se non hai ningún, serve o prompt do apartado anterior.

{{captura:chat-descargar.webp|Menú de Claude coas opcións Descargar como HTML e Guardar como artefacto|En Claude, a frecha xunto a «Copiar» permite descargar o ficheiro.}}
:::

::: plegado O ficheiro non se atopa ou non se sabe abrir {#abrir}
- **No ordenador** adoita quedar no cartafol «Descargas» e ábrese con dobre clic. Se se abre con outro programa, prémese co botón dereito e elíxese abrilo co navegador.
- **En Android** está na aplicación de ficheiros, en «Descargas», e ábrese co navegador.
- **En iPhone e iPad**, a vista previa de «Ficheiros» pode mostrar a páxina sen que funcionen os botóns. É máis seguro abrila cunha ligazón, como ao [compartila](#compartir).

Se se ve o código en lugar da aplicación, a solución está en [Se algo falla](si-algo-falla.html).
:::

## Que facer agora

Cando a aplicación estea ben, pódese [compartir co alumnado](#compartir) ou, se queda curta, [ver outras opcións](#siguiente).

::: plegado Comprobar que o contido é correcto
A IA pode equivocarse nunha resposta ou nunha explicación. Este prompt pídelle unha revisión, que non substitúe a do docente.

{{prompt:revisar}}
:::

::: plegado Compartila co alumnado {#compartir}
Compártese a aplicación, non o enderezo que se ve arriba no navegador mentres se conversa. O máis seguro é descargar o [ficheiro HTML](ayuda:html) e, antes de subilo a ningún sitio, [revisar que datos pide](publicar.html#privacidad). Despois elíxese segundo o caso:

- **Con aula virtual**: súbese o ficheiro a [Moodle](publicar.html#moodle) ou a [Classroom](publicar.html#classroom).
- **Sen aula virtual**: cámbiase o nome do ficheiro a «index.html», arrástrase a [Netlify Drop](publicar.html#netlify), entrando cunha conta, e obtense unha ligazón.
- **Para unha proba rápida**: serve o botón de compartir do chatbot, se dá unha ligazón. Pode pedir unha conta. Cunha conta de centro pode estar desactivado: en Gemini, [decídeo quen administra as contas](https://support.google.com/gemini/answer/13743730?hl=es).

En Claude, por exemplo, cun plan de pagamento gárdase como artefacto, prémese «Compartir» e cámbiase «Solo tú» por «Cualquier persona con el enlace». Coa conta gratuíta, esa ligazón non se ofrece para unha aplicación, só para documentos, presentacións e follas de cálculo.

{{captura:chat-compartir.webp|Ventá de compartir de Claude coas opcións Solo personas invitadas e Cualquier persona con el enlace|Compartir en Claude. Coa primeira opción, a ligazón non se abre fóra da propia conta.}}

Antes de dar a ligazón, ábrese nunha [xanela privada](publicar.html#probar-el-enlace-antes-de-darlo): así vese o mesmo que verá o alumnado. Antes de difundila convén consultar as recomendacións de [Vibe coding responsable](https://vibe-coding-educativo.github.io/vibe-responsable/gl/guia.html).
:::

::: plegado Se se necesita algo máis {#siguiente}
Para moitas actividades, o chat é suficiente. Para varias pantallas sen instalar nada, [unha web para crear](paso-2.html). Para ter os ficheiros no ordenador, ou se a IA comeza a estragar unhas partes ao cambiar outras, [un programa no ordenador](paso-3.html) ou, se se prefire, [o terminal](paso-4.html). Non fai falta pasar por un para chegar a outro.
:::
