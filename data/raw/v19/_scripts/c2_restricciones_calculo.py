"""V19.2 · c. restricciones (2/2): porcentaje de la superficie municipal en Red Natura 2000 y en zonas inundables.

Entrada (data/raw/v19/restricciones/_originales/, no versionado; sha256 en el manifiesto):
  - ign_au/au_*.gml: unidades administrativas del IGN (WFS INSPIRE). Municipio = nationalCode de 11 cifras
    34 CC PP MMM con las 5 últimas cifras distintas de 00000; código INE = 5 últimas cifras (PP+MMM).
    Se excluyen los códigos 54xxx (territorios que no son municipios del INE, entre ellos Gibraltar).
  - rn2000-shp.zip: Red Natura 2000 (LIC/ZEC + ZEPA; regiones Mediterránea-Alpina-Atlántica y Macaronésica).
  - snczi/*.zip (opcional): láminas T100 y zona de flujo preferente del SNCZI descargadas a mano.
Cálculo: áreas en ETRS89-LAEA (EPSG:3035, equivalente). La parte de cada capa dentro de cada municipio se
une antes de medir (los LIC y las ZEPA se solapan: no se cuenta dos veces). Las superficies marinas quedan fuera
porque solo se mide dentro del término municipal.
Salida: data/raw/v19/restricciones/restricciones_municipio.csv
  (codigo_ine, municipio_ign, sup_km2, pct_natura2000, pct_inundable_t100, pct_flujo_preferente)
"""
import sys
import zipfile
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd
import shapely

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import RAIZ, registrar  # noqa: E402

FAM = "restricciones"
ORIG = RAIZ / FAM / "_originales"
EPSG = 3035


def municipios() -> gpd.GeoDataFrame:
    partes = [gpd.read_file(f, columns=["nationalCode", "text"]) for f in sorted((ORIG / "ign_au").glob("au_*.gml"))]
    g = pd.concat(partes, ignore_index=True)
    g["nationalCode"] = g["nationalCode"].astype(str)
    g = g[(g.nationalCode.str.len() == 11) & (g.nationalCode.str[-5:] != "00000")].copy()
    g["codigo_ine"] = g.nationalCode.str[-5:]
    g = g[g.codigo_ine.str[:2] == g.nationalCode.str[4:6]]
    # Fuera: códigos 54xxx del IGN (plazas de soberanía sin municipio, Gibraltar, Isla de los Faisanes)
    g = g[g.codigo_ine.str[:2].astype(int) <= 52]
    g = gpd.GeoDataFrame(g, geometry="geometry", crs="EPSG:4258").to_crs(EPSG)
    g = g.dissolve(by="codigo_ine", aggfunc={"text": "first"}).reset_index()
    g["geometry"] = shapely.make_valid(g.geometry.values)
    return g.rename(columns={"text": "municipio_ign"})


def leer_zip_shp(zp: Path) -> gpd.GeoDataFrame:
    with zipfile.ZipFile(zp) as z:
        shps = [n for n in z.namelist() if n.lower().endswith(".shp")]
    capas = [gpd.read_file(f"zip://{zp.as_posix()}!{n}", columns=[]).to_crs(EPSG) for n in shps]
    return pd.concat(capas, ignore_index=True)


def pct_dentro(mun: gpd.GeoDataFrame, capa: gpd.GeoDataFrame) -> pd.Series:
    # piezas simples (las láminas vienen como grandes multipolígonos que cruzan cientos de términos) y
    # reparación solo de las no válidas
    geoms = shapely.get_parts(capa.geometry.values)
    malas = ~shapely.is_valid(geoms)
    if malas.any():
        geoms[malas] = shapely.make_valid(geoms[malas])
        geoms = shapely.get_parts(geoms)
    geoms = geoms[~shapely.is_empty(geoms) & (shapely.get_type_id(geoms) == 3)]  # solo polígonos
    print("  piezas:", len(geoms), "reparadas:", int(malas.sum()), flush=True)
    arbol = shapely.STRtree(geoms)
    i_mun, i_cap = arbol.query(mun.geometry.values, predicate="intersects")
    area = pd.Series(0.0, index=mun.index)
    orden = np.argsort(i_mun, kind="stable")  # pares agrupados por municipio (evita recorrer todos en cada uno)
    i_mun, i_cap = i_mun[orden], i_cap[orden]
    cortes = np.flatnonzero(np.diff(i_mun)) + 1
    for j, (ks, cs) in enumerate(zip(np.split(i_mun, cortes), np.split(i_cap, cortes))):
        m = mun.geometry.values[ks[0]]
        # se recorta cada pieza al término antes de unir (las láminas cruzan muchos municipios)
        recortes = shapely.intersection(geoms[cs], m)
        area.iloc[ks[0]] = shapely.area(shapely.union_all(recortes[~shapely.is_empty(recortes)]))
        if j % 1000 == 0:
            print(f"  {j} municipios con intersección procesados", flush=True)
    return 100 * area / mun.geometry.area


def main() -> None:
    mun = municipios()
    print("municipios:", len(mun), flush=True)
    out = pd.DataFrame({"codigo_ine": mun.codigo_ine, "municipio_ign": mun.municipio_ign,
                        "sup_km2": (mun.geometry.area / 1e6).round(4)})
    out["pct_natura2000"] = pct_dentro(mun, leer_zip_shp(ORIG / "rn2000-shp.zip")).round(3)
    sn = ORIG / "snczi"
    for col, pref in [("pct_inundable_t100", "q100"), ("pct_flujo_preferente", "zfp")]:
        zips = sorted(sn.glob(f"*{pref}*.zip")) if sn.exists() else []
        if zips:
            capa = pd.concat([leer_zip_shp(z) for z in zips], ignore_index=True)
            print(col, "objetos:", len(capa), flush=True)
            out[col] = pct_dentro(mun, capa).round(3)
        else:
            out[col] = pd.NA  # NO DISPONIBLE: descarga del SNCZI protegida por desafío ALTCHA
    out = out.sort_values("codigo_ine")
    dest = RAIZ / FAM / "restricciones_municipio.csv"
    out.to_csv(dest, index=False, lineterminator="\n")
    notas = ("Derivado (geopandas, EPSG:3035) de IGN WFS Unidades Administrativas y MITECO RN2000 202412; "
             "columnas SNCZI vacías si no se dispone de las láminas")
    registrar(FAM, dest, "derivado: ver _scripts/c2_restricciones_calculo.py", "V19.2", "Derivado de fuentes CC BY 4.0", notas)
    print(out.describe().T)


if __name__ == "__main__":
    main()
