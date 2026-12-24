# 11. Un buscador que lleva al apartado

Fecha: 2026-12-24 · Estado: aceptado

## Contexto

La guía tiene unos 180 apartados, muchos plegados, y quien la usa suele estar atascado. Juan José de Haro pidió «un buen buscador», con el de Escuela Bilateria como posible modelo, y aprobó la propuesta.

## Decisión

- **Todo en el navegador** (`recursos/buscador.js`): lo que se escribe no se envía ni se guarda. El índice (`<idioma>/indice.js`, unos 110 KB) lo hace `construir.py` con las páginas ya montadas, y se pide al abrir el buscador.
- **Cada apartado, su dirección**, igual en los cinco idiomas: la que lleva en el Markdown (`{#clave}`) o la que sale de su título en castellano.
- **De Escuela Bilateria** (su ADR 30): las palabras de relleno no cuentan, valen la misma raíz y las que aquí dicen lo mismo, y lo que va entre comillas es literal. Se añaden las erratas y que una palabra desconocida no anule las demás.
- **`datos/busqueda.json`**: los sinónimos y, por apartado, cómo lo preguntaría quien no sabe el título. Si una de esas preguntas encaja casi entera, pesa más que cualquier palabra suelta.
- **Se llega al sitio**: se abre lo plegado y se señalan las palabras, que van en la dirección solo hasta que se llega. Las fichas de la Ayuda se abren sin salir de la página.
- Sin filtros ni búsqueda avanzada.

## Alternativas descartadas

- **Pagefind**: busca por palabras y raíces, pero no por sinónimos ni preguntas, y añade una dependencia al construir.
- **Buscar por significado con un modelo**: muchos megas de descarga o un servidor.

## Validación

`node herramientas/busquedas.mjs` mide cuántas búsquedas enseñan una buena respuesta entre las tres primeras, y falla por debajo del 90 % en castellano. Las 340 las escribió otro modelo sin ver el buscador ni sus palabras, en tres tandas; en las dos primeras partía de cómo pregunta la gente en los grupos, sin copiar a nadie. A la primera, antes de corregir lo que enseñaba cada una:

| Tanda | Castellano | Los cinco idiomas |
|---|---|---|
| 1 | 43 de 60 (72 %) | 73 de 100 (73 %) |
| 2 | 49 de 60 (82 %) | 103 de 120 (86 %) |
| 3 | 53 de 60 (88 %) | 109 de 120 (91 %) |

Con lo corregido después, las tres juntas pasan del 99 %, pero esa cifra ya no es independiente: la esperable con preguntas nuevas es la de la tercera tanda. Son preguntas inventadas; la guía no guarda lo que se busca.
