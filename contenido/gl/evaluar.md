paso: 0
titulo: Avaliar e declarar
entrada: Dúas comprobacións antes de compartir unha aplicación: se é adecuada para a aula e canto interveu a IA.

## Avaliar a aplicación coa VCER {#vcer}

A avaliación VCER (vibe coding educativo responsable) revisa dez aspectos: contido, datos persoais, funcionamento, dependencias, accesibilidade, material alleo, rexistro de decisións, declaración do uso de IA, licenza e reutilización. Faina unha IA e tarda uns minutos.

::: paso
### Abrir unha conversa nova

É preferible utilizar unha IA distinta da que creou a aplicación, ou polo menos unha conversa nova. Así non dá por bo o seu propio traballo.
:::

::: paso
### Anexar a aplicación e as instrucións

Anéxanse o [ficheiro HTML](ayuda:html) da aplicación e o [ficheiro de avaliación]({{vcer-md}}). Na aplicación de escritorio ou na consola abonda con abrir o cartafol do proxecto.

{{prompt:evaluar}}

{{captura:vcer-adjuntar.webp|Cadro de ChatGPT cos dous ficheiros anexos e o prompt de avaliación|Os dous ficheiros e o prompt en ChatGPT, antes de envialo.}}
:::

::: paso
### Ler o resultado

| Resultado | Que significa |
|---|---|
| **Recomendable** | Cumpre o esencial e pódese utilizar ou publicar |
| **Mellorable** | Ten fallos que convén corrixir antes |
| **Non recomendable** | Hai erros evidentes no contido ou envía datos do alumnado fóra do centro |

O informe remata coas tres melloras que máis subirían a puntuación. Convén comentalas coa IA que creou a aplicación, decidir cales interesan, aplicalas dunha en unha e volver avaliar.

{{captura:vcer-informe.webp|Informe co resultado Recomendable, 15 puntos de 20 e a puntuación de cada aspecto|Comezo do informe de ChatGPT sobre «La balanza de las ecuaciones».}}
:::

::: plegado Un exemplo real {#ejemplo}
{{incluir:comun-vcer}}
:::

::: plegado Ata onde chega a avaliación
A IA pode pasar por alto erros ou sinalar algúns que non o son. O contido ten que revisalo unha persoa que coñeza a materia. A rúbrica completa e a súa explicación están na [páxina da avaliación VCER]({{vcer}}).
:::

## Declarar o uso de IA co MIAE {#miae}

O MIAE (Marco para a integración da IA xenerativa nas tarefas educativas) distingue seis niveis, segundo o que achega a IA e o papel da persoa. Serve para explicar con claridade como se fixo a aplicación.

{{niveles}}

En vibe coding, o código adoita escribilo a IA. Por iso convén mirar o proceso completo:

- **Nivel 5**: deuse un prompt, revisouse o resultado e utilizouse case tal cal.
- **Nivel 4**: a aplicación construíuse nun diálogo, con decisións, probas e cambios nos dous sentidos.

Se as partes se fixeron de forma distinta, declárase cada unha: por exemplo, «preguntas sen IA, nivel 0; código, nivel 5».

{{declaracion}}

O texto engádese ao pé da aplicación ou ao lugar onde se comparte. A descrición completa, con exemplos, está na [web do MIAE]({{miae}}).

## Que facer agora

Coa aplicación avaliada e o uso de IA declarado, xa se pode [publicar](publicar.html).
