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

Los datos ya procesados están en `data/processed/`, así que **no hace falta descargar nada** para correr el análisis.

**Requisitos:** Python 3.11 o superior (el proyecto se corrió con Python 3.14) y Git.

1. Clonar el repositorio y entrar a la carpeta:

   ```bash
   git clone https://github.com/Tincho2003/data-course-proyectofinal-cabrera-martin.git
   cd data-course-proyectofinal-cabrera-martin
   ```

2. Crear un entorno virtual e instalar las librerías:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # Windows
   source .venv/bin/activate     # macOS / Linux
   pip install -r requirements.txt
   ```

3. Abrir el notebook y ejecutar todas las celdas en orden (*Run All*):

   ```bash
   jupyter notebook notebook.ipynb
   ```

   También se puede abrir desde VS Code eligiendo como kernel el Python de `.venv`. El notebook corre completo en menos de un minuto y vuelve a generar los datasets limpios (`data/processed/*_limpio.csv`) y los gráficos de `imagenes/`.

**Opcional: rehacer los extractos desde las fuentes originales.** `python descargar_datos.py` vuelve a bajar Open Food Facts (1,6 GB, unos 35 minutos) y la base SEPA (340 MB). Se puede bajar una sola con `python descargar_datos.py off` o `python descargar_datos.py sepa`. Las fuentes se actualizan todos los días, así que los números pueden cambiar un poco respecto de los de este análisis. Detalles en [data/README.md](data/README.md).

### Qué hay en cada sección del notebook

| Sección | Contenido |
|---|---|
| 1. Dataset | Carga de las fuentes, diccionario de variables y período |
| 2. Limpieza y preparación | Filtros, precio por kg, marca sin TACC, categorías y embudo de registros |
| 3. Análisis exploratorio | Distribuciones, brecha de precio, oferta, nutrición, correlaciones y rankings |
| 4. Visualizaciones | 5 gráficos, cada uno responde una pregunta |
| 5. KPIs | 5 indicadores por categoría y tablero resumen |
| 6. Hallazgos | 5 hallazgos: dato → interpretación → conclusión |
| 7. Conclusiones y recomendaciones | Respuesta a la pregunta y propuesta para restaurantes |
| 8. Supuestos y limitaciones | Qué se asumió, qué les falta a los datos y próximos pasos |

## Resumen de resultados

**Respuesta corta:** las mayores diferencias de precio se concentran en categorías como harinas, galletitas, pastas y panificados. Sin embargo, estas diferencias no siempre están acompañadas por una mejor calidad nutricional. En este contexto, la disponibilidad limitada de productos sin TACC, especialmente en pastelería, representa una oportunidad para que los establecimientos gastronómicos amplíen su oferta.

**Hallazgos principales**

1. **El sobreprecio se concentra en productos elaborados con harinas.** Las mayores brechas de precio están en harinas y premezclas (2,33), galletitas (2,17), pastas (2,13) y panificados (1,79).
2. **El sobreprecio no depende únicamente de la certificación sin TACC.** En lácteos, naturalmente libres de gluten, la brecha es de 0,95.
3. **Sin TACC no significa necesariamente más saludable.** Los productos con Nutri-Score D o E bajan en galletitas (del 79 % al 44 %) y panificados (del 24 % al 6 %), pero suben en pastas (del 10 % al 23 %) y cereales y barras (del 40 % al 58 %).
4. **Existe una oferta limitada de productos sin TACC.** Son solamente el 2,8 % de las pastas, el 3,4 % de los panificados y el 4 % de las galletitas. En pastelería se identificaron 10 productos sin TACC entre 604, sin facturas ni tortas.
5. **Un precio más elevado no garantiza una mejor calidad nutricional.** Dentro de cada categoría, la correlación entre precio y Nutri-Score va de −0,01 a 0,36.

![Brecha de precio sin TACC por categoría](imagenes/01_brecha_precio.png)

![Mapa de oportunidad: brecha de precio vs. oferta sin TACC](imagenes/03_mapa_oportunidad.png)

**Recomendación:** que cafeterías, confiterías y restaurantes que ofrezcan desayunos, meriendas y postres incorporen una línea de pastelería sin TACC, especialmente tortas y facturas, con precios competitivos, recetas nutricionalmente equilibradas y procedimientos que eviten la contaminación cruzada.

**Principales limitaciones:** precios de supermercado de un solo día (11/12/2026), pocos productos sin TACC con datos nutricionales en algunas categorías y ausencia de datos de demanda. El detalle está en la sección 8 del notebook.
