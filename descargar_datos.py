"""
Descarga los datos crudos y arma los extractos livianos que usa el notebook.

Fuentes:
  - Open Food Facts (ODbL): exportación oficial completa en CSV (~1,6 GB comprimido).
    Se lee mientras se descarga y se guardan solo los productos de Argentina.
  - Precios Claros - Base SEPA (CC-BY 4.0): un ZIP con los precios de un día (~340 MB).
    Se resume a un precio por producto (código EAN) y cadena.

Salidas (en data/processed/, se suben al repo):
  - off_productos_ar.csv     productos argentinos de Open Food Facts
  - sepa_precios_por_comercio.csv precio mediano de cada producto en cada cadena
  - sepa_productos.csv       descripción, marca y presentación de cada producto
  - sepa_comercios.csv       cadenas de supermercados incluidas en SEPA

Uso:
    python descargar_datos.py          # descarga y procesa todo
    python descargar_datos.py off      # solo Open Food Facts
    python descargar_datos.py sepa     # solo SEPA

La limpieza y el cruce de las fuentes se hacen en el notebook, no acá.
"""

import csv
import gzip
import io
import sys
import zipfile
from pathlib import Path

import pandas as pd
import requests

RAIZ = Path(__file__).parent
RAW = RAIZ / "data" / "raw"
PROCESSED = RAIZ / "data" / "processed"

USER_AGENT = "proyecto-final-sin-tacc/1.0 (curso Data Analysis)"

OFF_URL = "https://static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz"
SEPA_URL = (
    "https://datos.produccion.gob.ar/dataset/6f47ec76-d1ce-4e34-a7e1-621fe9b1d0b5/"
    "resource/91bc072a-4726-44a1-85ec-4a8467aad27e/download/sepa_viernes.zip"
)

# Columnas de Open Food Facts que nos interesan (el CSV original tiene más de 200)
OFF_COLUMNAS = [
    "code", "product_name", "brands", "quantity",
    "categories_tags", "main_category", "pnns_groups_1", "pnns_groups_2",
    "labels_tags", "allergens", "traces_tags", "countries_tags",
    "nutriscore_grade", "nova_group", "nutrient_levels_tags", "additives_n",
    "energy-kcal_100g", "fat_100g", "saturated-fat_100g", "carbohydrates_100g",
    "sugars_100g", "fiber_100g", "proteins_100g", "salt_100g", "sodium_100g",
    "completeness", "last_modified_datetime",
]

# Columnas de SEPA que se leen de cada productos.csv
SEPA_COLUMNAS = [
    "id_comercio", "id_producto", "productos_ean", "productos_descripcion",
    "productos_marca", "productos_cantidad_presentacion",
    "productos_unidad_medida_presentacion", "productos_precio_lista",
    "productos_precio_referencia", "productos_cantidad_referencia",
    "productos_unidad_medida_referencia",
]


# ---------------------------------------------------------------------------
# Open Food Facts
# ---------------------------------------------------------------------------
def descargar_off():
    """Lee el CSV completo de Open Food Facts en streaming y guarda solo Argentina."""
    salida = PROCESSED / "off_productos_ar.csv"
    print(f"Open Food Facts: descargando {OFF_URL}")
    print("  (se filtra mientras baja; puede tardar varios minutos)")

    csv.field_size_limit(2**31 - 1)  # hay campos de texto muy largos
    leidos = guardados = 0

    with requests.get(OFF_URL, headers={"User-Agent": USER_AGENT}, stream=True, timeout=60) as r:
        r.raise_for_status()
        texto = io.TextIOWrapper(gzip.GzipFile(fileobj=r.raw), encoding="utf-8", errors="replace")
        lector = csv.reader(texto, delimiter="\t", quoting=csv.QUOTE_NONE)
        encabezado = next(lector)
        indices = [encabezado.index(c) for c in OFF_COLUMNAS]
        i_paises = encabezado.index("countries_tags")

        with open(salida, "w", newline="", encoding="utf-8") as f:
            escritor = csv.writer(f)
            escritor.writerow(OFF_COLUMNAS)
            for fila in lector:
                leidos += 1
                if leidos % 500_000 == 0:
                    print(f"  {leidos:,} productos leídos, {guardados:,} de Argentina")
                if len(fila) != len(encabezado):
                    continue  # fila mal formada
                if "en:argentina" not in fila[i_paises]:
                    continue
                escritor.writerow([fila[i] for i in indices])
                guardados += 1

    print(f"  Listo: {guardados:,} productos de Argentina (de {leidos:,}) -> {salida}")


# ---------------------------------------------------------------------------
# SEPA
# ---------------------------------------------------------------------------
def descargar_sepa_zip():
    """Descarga el ZIP de SEPA si todavía no está en data/raw/."""
    destino = RAW / "sepa_viernes.zip"
    if destino.exists():
        print(f"SEPA: usando el archivo ya descargado {destino}")
        return destino
    print(f"SEPA: descargando {SEPA_URL} (~340 MB)")
    with requests.get(SEPA_URL, headers={"User-Agent": USER_AGENT}, stream=True, timeout=60) as r:
        r.raise_for_status()
        with open(destino, "wb") as f:
            for bloque in r.iter_content(chunk_size=1 << 20):
                f.write(bloque)
    return destino


def leer_csv_sepa(zip_interno, nombre):
    """Lee un CSV de SEPA (separado por '|'). Algunos comercios usan latin-1 en vez de utf-8."""
    crudo = zip_interno.read(nombre)
    try:
        texto = crudo.decode("utf-8")
    except UnicodeDecodeError:
        texto = crudo.decode("latin-1")
    return texto


def procesar_sepa():
    """Resume los ~15 millones de precios de SEPA a un precio por producto."""
    zip_path = descargar_sepa_zip()
    externo = zipfile.ZipFile(zip_path)
    por_comercio = []   # mediana de precio de cada producto en cada cadena
    descripciones = []  # descripción, marca y presentación de cada producto
    comercios = []

    for info in externo.infolist():
        if not info.filename.endswith(".zip"):
            continue
        interno = zipfile.ZipFile(io.BytesIO(externo.read(info)))
        if "productos.csv" not in interno.namelist():
            continue

        # Datos de la cadena (comercio.csv)
        if "comercio.csv" in interno.namelist():
            com = pd.read_csv(io.StringIO(leer_csv_sepa(interno, "comercio.csv")), sep="|", dtype=str)
            comercios.append(com[com["id_comercio"].str.isdigit().fillna(False)])

        texto = leer_csv_sepa(interno, "productos.csv")
        df = pd.read_csv(io.StringIO(texto), sep="|", dtype=str, usecols=SEPA_COLUMNAS)
        del texto

        # La última línea del archivo es "Ultima actualizacion: ...": se descarta al convertir a número
        df["precio_lista"] = pd.to_numeric(df["productos_precio_lista"], errors="coerce")
        df["precio_referencia"] = pd.to_numeric(df["productos_precio_referencia"], errors="coerce")
        df = df[df["precio_lista"].notna() & df["id_producto"].str.isdigit().fillna(False)]

        # Mediana por producto dentro de la cadena (todas sus sucursales)
        med = (
            df.groupby(["id_comercio", "id_producto"])
              .agg(precio_lista=("precio_lista", "median"),
                   precio_referencia=("precio_referencia", "median"),
                   n_sucursales=("precio_lista", "size"))
              .reset_index()
        )
        por_comercio.append(med)
        descripciones.append(
            df.drop_duplicates("id_producto")[
                ["id_producto", "productos_ean", "productos_descripcion", "productos_marca",
                 "productos_cantidad_presentacion", "productos_unidad_medida_presentacion",
                 "productos_cantidad_referencia", "productos_unidad_medida_referencia"]
            ]
        )
        print(f"  {info.filename.split('/')[-1]}: {len(df):,} precios, {len(med):,} productos")
        del df

    # Precio de cada producto en cada cadena. El resumen final (mediana entre cadenas)
    # se hace en el notebook, para poder excluir antes los comercios que no son supermercados.
    por_comercio = pd.concat(por_comercio, ignore_index=True).rename(columns={"id_producto": "ean"})
    salida = PROCESSED / "sepa_precios_por_comercio.csv"
    por_comercio.to_csv(salida, index=False, encoding="utf-8")
    print(f"  Listo: {len(por_comercio):,} precios (producto x cadena) -> {salida}")

    # Descripción de cada producto (una fila por producto)
    descripciones = (
        pd.concat(descripciones, ignore_index=True)
        .drop_duplicates("id_producto")
        .rename(columns={"id_producto": "ean"})
    )
    salida = PROCESSED / "sepa_productos.csv"
    descripciones.to_csv(salida, index=False, encoding="utf-8")
    print(f"  {len(descripciones):,} productos -> {salida}")

    comercios = pd.concat(comercios, ignore_index=True)
    columnas_com = ["id_comercio", "id_bandera", "comercio_razon_social",
                    "comercio_bandera_nombre", "comercio_ultima_actualizacion"]
    comercios[columnas_com].to_csv(PROCESSED / "sepa_comercios.csv", index=False, encoding="utf-8")
    print(f"  {comercios['id_comercio'].nunique()} cadenas -> {PROCESSED / 'sepa_comercios.csv'}")


if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    que = sys.argv[1] if len(sys.argv) > 1 else "todo"
    if que in ("off", "todo"):
        descargar_off()
    if que in ("sepa", "todo"):
        procesar_sepa()
