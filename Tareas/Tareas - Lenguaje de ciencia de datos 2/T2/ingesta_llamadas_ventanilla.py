"""Descarga el CSV de llamadas de la Central de Emergencias de Ventanilla."""

import argparse
import csv
from http.client import HTTPException
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import urlopen


ARCHIVO = "DATASET_DE_DATOS_LLAMADAS_CENTRAL_EMERGENCIAS.csv"
URL_OFICIAL = "https://www.datosabiertos.gob.pe/sites/default/files/" + ARCHIVO
URL_ARCHIVADA = "https://web.archive.org/web/20251104185329id_/" + URL_OFICIAL


def descargar_csv(destino):
    for url in (URL_OFICIAL, URL_ARCHIVADA):
        print(f"Descargando desde {url}", flush=True)
        try:
            with urlopen(url, timeout=60) as respuesta:
                if respuesta.status != 200:
                    raise ValueError(f"Se esperaba una respuesta completa, llegó HTTP {respuesta.status}")
                contenido = respuesta.read()

            primera_linea = contenido.partition(b"\n")[0].decode("utf-8-sig").rstrip("\r")
            columnas = next(csv.reader([primera_linea], delimiter=";"), [])
            if not {"IDABOMENSAJE", "FECHA_LLAMADA", "TIPOCASO", "SECTOR", "ZONA"}.issubset(columnas):
                raise ValueError("El archivo recibido no tiene las columnas esperadas del CSV")
        except (OSError, HTTPException, ValueError, csv.Error) as error:
            print(f"Descarga fallida: {error}", flush=True)
            continue

        # El archivo de origen ya es CSV. Se guarda con su separador y codificación originales.
        with NamedTemporaryFile(dir=destino.parent, delete=False) as temporal:
            ruta_temporal = Path(temporal.name)
        try:
            ruta_temporal.write_bytes(contenido)
            ruta_temporal.replace(destino)
        finally:
            ruta_temporal.unlink(missing_ok=True)
        print(f"CSV guardado en {destino} ({len(contenido):,} bytes)")
        return

    raise SystemExit("No se pudo descargar el CSV de ninguna de las dos fuentes.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--salida", type=Path, default=Path(__file__).with_name(ARCHIVO),
                        help="Ruta del CSV de salida. Por defecto se guarda junto al script.")
    descargar_csv(parser.parse_args().salida.resolve())
