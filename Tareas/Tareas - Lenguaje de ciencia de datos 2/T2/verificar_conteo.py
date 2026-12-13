from pathlib import Path

import pandas as pd

ruta = Path(__file__).with_name("DATASET_DE_DATOS_LLAMADAS_CENTRAL_EMERGENCIAS.csv")
columnas = ["IDABOMENSAJE", "TIPOCASO", "SUBTIPOCASO", "TURNO", "ZONA", "SECTOR", "FECHA_LLAMADA"]
datos = pd.read_csv(ruta, sep=";", encoding="utf-8-sig", dtype="string")
seleccion = datos[columnas]
sin_duplicados = seleccion.drop_duplicates()
limpios = sin_duplicados.dropna()

print(f"Filas originales: {len(datos)}")
print(f"Columnas originales: {len(datos.columns)}")
for campo in ["IDABOMENSAJE", "NUMERO_CASO"]:
    valores = datos[campo]
    print(f"{campo}: {valores.nunique()} valores únicos, "
          f"{valores.notna().sum() - valores.nunique()} repeticiones adicionales, "
          f"{valores.isna().sum()} nulos")

print(f"Sin duplicados exactos en las siete columnas: {len(sin_duplicados)}")
print(f"Sin duplicados exactos ni filas con nulos: {len(limpios)}")
print(f"IDs únicos tras la limpieza: {limpios['IDABOMENSAJE'].nunique()}")
print(f"IDs asociados a más de un tipo tras la limpieza: "
      f"{limpios.groupby('IDABOMENSAJE')['TIPOCASO'].nunique().gt(1).sum()}")
print("Nulos en las siete columnas antes de limpiar:")
print(seleccion.isna().sum().to_string())

fechas = pd.to_datetime(datos["FECHA_LLAMADA"], format="%Y%m%d", errors="coerce")
print(f"Cobertura: {fechas.min().date()} a {fechas.max().date()}; "
      f"{fechas.isna().sum()} fechas sin interpretar")
sectores = limpios["SECTOR"].str.strip().str.replace('"', '', regex=False)
sectores = sectores.str.replace("SECTOR", "", regex=False).str.strip().astype(int)
tabla = pd.crosstab(sectores, limpios["ZONA"])
print("Conteo por sector y zona:")
print(tabla.to_string())
print(f"Total de la tabla: {tabla.to_numpy().sum()}")
