# Comer sin TACC en Argentina: precio, calidad nutricional y oportunidad para restaurantes

Proyecto final del curso **Data Analysis con Python** — Comunidad IT.

**Autor:** Martín Cabrera
**Rol:** consultor externo que le presenta a restaurantes una oportunidad del mercado sin TACC.

## Pregunta de investigación

> ¿En qué categorías de alimentos sin TACC hay mayor brecha de precio y peor calidad nutricional, y dónde puede un restaurante ofrecer una alternativa mejor?

## Dataset

Se combinan dos fuentes públicas, cruzadas por código de barras (EAN):

| Fuente | Qué aporta | Licencia |
|---|---|---|
| [Open Food Facts](https://world.openfoodfacts.org/) | Productos argentinos, etiqueta "sin gluten", categoría e información nutricional | ODbL |
| [Precios Claros – Base SEPA](https://datos.gob.ar/dataset/produccion-precios-claros---base-sepa) | Precios de supermercados argentinos por producto | CC-BY 4.0 |

Detalle de las fuentes, el cruce y cómo descargar los datos crudos: [data/README.md](data/README.md).

| | Open Food Facts | SEPA |
|---|---|---|
| Registros | 17.262 productos argentinos (2.010 tras la limpieza) | 84.876 productos, resumen de más de 15 millones de precios (8.294 tras la limpieza) |
| Período | Productos cargados entre 2016 y 2026 (exportación del 16/12/2026) | Precios de un día: 11/12/2026 |
| Variables principales | Etiqueta sin gluten, alérgenos, categoría, Nutri-Score, NOVA, nutrientes por 100 g | Precio de lista, precio por kg/litro, cadenas y sucursales donde se vende |

## Estructura del repositorio

```
data-course-proyectofinal-cabrera-martin/
├── README.md           # este archivo
├── notebook.ipynb      # análisis completo
├── descargar_datos.py  # descarga las fuentes y arma los extractos de data/processed/
├── requirements.txt    # librerías necesarias
├── imagenes/           # gráficos que genera el notebook (para las slides)
└── data/
    ├── README.md       # fuentes y cómo descargar los datos
    ├── raw/            # datos crudos (no se suben, se descargan de la fuente)
    └── processed/      # datos limpios que usa el notebook
```

## Cómo correr el notebook

_Se completa al final del proyecto._

## Resumen de resultados

_Se completa al final del proyecto._
