# Datos

## Estructura

```
data/
├── raw/         # datos crudos descargados de las fuentes (NO se suben a GitHub, ver .gitignore)
└── processed/   # extractos livianos que usa el notebook (sí se suben)
```

**Extractos sin limpiar** (los genera `descargar_datos.py`; solo se filtró Argentina en Open Food Facts y se resumió SEPA a un precio por producto y cadena):

| Archivo | Filas | Contenido |
|---|---|---|
| `off_productos_ar.csv` | 17.262 | Productos argentinos de Open Food Facts (27 columnas seleccionadas de más de 200) |
| `sepa_precios_por_comercio.csv` | 143.085 | Precio mediano de cada producto en cada cadena |
| `sepa_productos.csv` | 84.876 | Descripción, marca y presentación de cada producto de SEPA |
| `sepa_comercios.csv` | 28 | Cadenas y banderas incluidas en SEPA |

**Datasets limpios** (los genera el notebook, sección 2):

| Archivo | Filas | Contenido |
|---|---|---|
| `precios_limpio.csv` | 8.294 | Productos de supermercado de las categorías analizadas, con precio por kg y marca sin TACC |
| `nutricion_limpio.csv` | 2.010 | Productos de Open Food Facts de las categorías analizadas, con nutrientes clave |
| `cruce_limpio.csv` | 895 | Productos que están en las dos fuentes (precio + nutrientes) |

## Fuentes

| Fuente | Qué aporta | Licencia | Link |
|---|---|---|---|
| **Open Food Facts** | Productos argentinos: etiqueta "sin gluten", categoría, información nutricional por 100 g, Nutri-Score, NOVA | ODbL | https://world.openfoodfacts.org/ |
| **Precios Claros – Base SEPA** | Precios de lista de supermercados argentinos por producto (código EAN), comercio y sucursal | CC-BY 4.0 | https://datos.gob.ar/dataset/produccion-precios-claros---base-sepa |

## Cómo se cruzan

Ambas fuentes identifican cada producto por su **código de barras (EAN)**:
- en Open Food Facts es el campo `code`;
- en SEPA es el campo `id_producto` (cuando `productos_ean = 1`).

## Cómo descargar los datos crudos

No hace falta para correr el notebook: los extractos ya están en `processed/`. Solo si se quieren regenerar con datos actualizados:

```
python descargar_datos.py          # todo
python descargar_datos.py off      # solo Open Food Facts
python descargar_datos.py sepa     # solo SEPA
```

- **Open Food Facts:** se descarga la exportación oficial completa (`en.openfoodfacts.org.products.csv.gz`, ~1,6 GB) y se filtra mientras baja, así que no ocupa espacio en disco. Tarda bastante: en este análisis fueron unos 35 minutos.
- **SEPA:** se descarga el ZIP del último viernes (~340 MB) a `raw/` y se resume. Los precios del repo corresponden al **11/12/2026**.

Versiones usadas en este análisis: exportación de Open Food Facts del 16/12/2026 y SEPA del 11/12/2026.
