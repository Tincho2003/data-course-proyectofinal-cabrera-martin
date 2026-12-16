# Datos

## Estructura

```
data/
├── raw/         # datos crudos descargados de las fuentes (NO se suben a GitHub, ver .gitignore)
└── processed/   # datasets limpios y cruzados que usa el notebook (sí se suben)
```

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

_Se completa en el paso de carga de datos._
