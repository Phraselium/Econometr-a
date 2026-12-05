"""V19.2 · b. siu (2/2): CSV por municipio (código INE) desde los datos alfanuméricos del SIU.

No hace falta agregar los shapefiles: el propio SIU publica las tablas municipales en Excel.
Salidas:
  - siu_municipio.csv: areas_desarrollo_mun (superficie de las áreas de suelo de desarrollo, % sin iniciar la
    urbanización y % urbanizado o en edificación = fase de gestión, viviendas previstas y pendientes, edificabilidad
    residencial y de actividades) + clases_suelo_mun (% de cada clase de suelo), con los nombres originales del SIU.
  - siu_sectores_clase_municipio.csv: suma por municipio, clase de suelo y uso predominante de la tabla de sectores
    (número de sectores, superficie m2s, edificabilidad m2t).
  - siu_diccionario.csv: significado de cada columna (hojas de metadatos del SIU).
"""
import io
import sys
import zipfile
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import LIC_ESP, RAIZ, registrar  # noqa: E402

FAM = "siu"
ZIP = RAIZ / FAM / "SIU_datos_alfanumericos_excel_20261126.zip"
URL = ("https://cdn.mivau.gob.es/portal-web-mivau/urbanismo-suelo/planeamiento-urbanistico/"
       "Datos%20alfanumericos%20SIU%20-%20Excel%20-%2020261126.zip")
ED = "MIVAU, SIU, datos alfanuméricos en Excel (fichero fechado 20261126)"


def leer(z: zipfile.ZipFile, nombre: str, **kw) -> pd.DataFrame:
    return pd.read_excel(io.BytesIO(z.read(nombre)), **kw)


def main() -> None:
    with zipfile.ZipFile(ZIP) as z:
        ad = leer(z, "areas_desarrollo_mun.xlsx", dtype={"ProvINE": str})
        cs = leer(z, "clases_suelo_mun.xlsx", dtype={"ProvINE": str})
        se = leer(z, "tabla_sectores.xlsx", dtype={"ProvINE": str})
        meta = pd.concat([leer(z, n, header=None).iloc[:, :2].assign(tabla=t) for n, t in
                          [("Metadatos areas desarrollo.xlsx", "areas_desarrollo_mun"),
                           ("Metadadatos clases de suelo.xlsx", "clases_suelo_mun")]])
    for d in (ad, cs, se):
        d["ProvINE"] = d["ProvINE"].str.zfill(5)
    m = ad.merge(cs.drop(columns=["DenoMun"]).rename(columns={"Planeamiento": "Planeamiento_cs"}),
                 on="ProvINE", how="outer").rename(columns={"ProvINE": "codigo_ine"})
    m = m.sort_values("codigo_ine")
    d1 = RAIZ / FAM / "siu_municipio.csv"
    m.to_csv(d1, index=False, lineterminator="\n")
    registrar(FAM, d1, URL, ED, LIC_ESP, "Derivado de areas_desarrollo_mun.xlsx y clases_suelo_mun.xlsx (nombres de columna del SIU)")

    g = (se.groupby(["ProvINE", "ClaseSuelo", "UsoPredominante"], dropna=False)
         .agg(n_sectores=("IdSector", "size"), sup_m2s=("SupTotADGr", "sum"), edif_m2t=("EdifSuma", "sum"))
         .reset_index().rename(columns={"ProvINE": "codigo_ine"}))
    d2 = RAIZ / FAM / "siu_sectores_clase_municipio.csv"
    g.to_csv(d2, index=False, lineterminator="\n")
    registrar(FAM, d2, URL, ED, LIC_ESP, "Derivado de tabla_sectores.xlsx: sectores, superficie (m2s) y edificabilidad (m2t) por clase y uso")

    meta.columns = ["columna", "descripcion", "tabla"]
    d3 = RAIZ / FAM / "siu_diccionario.csv"
    meta.dropna(subset=["columna"]).to_csv(d3, index=False, lineterminator="\n")
    registrar(FAM, d3, URL, ED, LIC_ESP, "Metadatos del SIU (significado de las columnas)")

    print("municipios:", len(m), "con áreas de desarrollo:", m.munnumviv.notna().sum(),
          "viviendas previstas:", int(m.munnumviv.sum()), "pendientes:", int(m.munnvivpnd.sum()))
    print("sectores:", len(se), g.groupby("ClaseSuelo").sup_m2s.sum().div(1e6).round(1).to_dict())


if __name__ == "__main__":
    main()
