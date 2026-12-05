"""V19.2 · a. areas_urbanas: delimitación oficial de las áreas urbanas (MIVAU) y áreas urbanas funcionales (Eurostat).

1. MIVAU, Atlas Digital de las Áreas Urbanas de España (atlasau.mivau.gob.es), edición 2026 (población 2025):
   listado de municipios según categoría urbana (código INE, código urbano 0-3, código de Gran Área Urbana, interacción
   funcional) y listado de municipios de las Grandes Áreas Urbanas (de él sale el nombre de cada GAU).
   Nota: el nombre «AUDES» corresponde a un proyecto académico de la UCLM; la fuente oficial es este Atlas del MIVAU.
   La edición vigente no delimita «pequeñas áreas urbanas» como conjuntos: clasifica los municipios urbanos no
   incluidos en una GAU en las categorías 2 (20.000-50.000 hab.) y 3 (5.000-20.000 hab.).
2. Eurostat/GISCO: tabla LAU 2025 - NUTS 2024 (incluye CITY ID y FUA ID de cada LAU, delimitación EU-OCDE) y tabla
   FUA-LAU 2021 (composición de las FUA).
Salidas derivadas: areas_urbanas_municipio_2026.csv y lau_fua_ES.csv.
"""
import re
import sys
import unicodedata
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import LIC_ESP, LIC_EUROSTAT, RAIZ, descargar, registrar  # noqa: E402

FAM = "areas_urbanas"
AU = "https://atlasau.mitma.gob.es/documentos/{}"
ED_AU = "MIVAU, Atlas Digital de las Áreas Urbanas de España, edición 2026 (padrón a 1-1-2025)"
LAU = ("https://ec.europa.eu/eurostat/documents/345175/501971/EU-27-LAU-2025-NUTS-2024.xlsx/"
       "574c9e4a-2dae-99fe-5510-3fd18d8e90c2?t=1771601900130")
FUA = "https://ec.europa.eu/eurostat/documents/345175/501971/FUA-LAU-2021.xlsx"
CAT = {0: "Municipio no urbano", 1: "Gran Área Urbana (GAU)",
       2: "Municipio urbano de 20.000 a 50.000 hab. no incluido en una GAU",
       3: "Municipio urbano de 5.000 a 20.000 hab. no incluido en una GAU"}


def norm(s) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z]", "", s)


def main() -> None:
    cat_x = descargar(FAM, "listado_municipios_categoria_urbana_2026.xlsx",
                      AU.format("listado_municipios_categoria_urbana_2026.xlsx"), ED_AU, LIC_ESP,
                      "Municipio (código INE) -> código urbano 0-3, código GAU e interacción funcional (AUF)")
    gau_x = descargar(FAM, "listado_2026.xlsx", AU.format("listado_2026.xlsx"), ED_AU, LIC_ESP,
                      "Municipios de las Grandes Áreas Urbanas con superficie y población 2025")
    descargar(FAM, "Metodologia_delimitacion_AU_2026.pdf", AU.format("Metodologia_delimitacion_AU_2026.pdf"),
              ED_AU, LIC_ESP, "Metodología de la delimitación (7 páginas)")
    descargar(FAM, "variables_estadisticas_AU_2026.xlsx", AU.format("variables_estadisticas_AU_2026.xlsx"),
              ED_AU, LIC_ESP, "Contenidos estadísticos del Atlas Digital")
    lau_x = descargar(FAM, "EU-27-LAU-2025-NUTS-2024.xlsx", LAU,
                      "Eurostat, LAU 2025 - NUTS 2024 (publicada en la página de LAU de Eurostat)", LIC_EUROSTAT,
                      "Todas las LAU de la UE con DEGURBA, CITY ID y FUA ID; hoja ES")
    fua_x = descargar(FAM, "FUA-LAU-2021.xlsx", FUA, "Eurostat, FUA - LAU 2021 (validada), EU-27 + CH, IS, NO",
                      LIC_EUROSTAT, "Composición de las áreas urbanas funcionales EU-OCDE")

    # 1. Categoría urbana y GAU (MIVAU)
    cat = pd.read_excel(cat_x, sheet_name="LISTADO", dtype=str)
    cat.columns = ["codigo_ine", "municipio", "codigo_provincia", "provincia", "codigo_urbano",
                   "denominacion_urbana", "codigo_gau", "interaccion_funcional"]
    gau = pd.read_excel(gau_x, sheet_name="LISTADO", header=0)
    nombre_area, miembros = None, []
    for v in gau.iloc[:, 0]:
        if isinstance(v, str) and v.strip().upper().startswith("ÁREA URBANA"):
            nombre_area = v.strip()
        elif isinstance(v, str) and nombre_area:
            miembros.append((nombre_area, norm(v)))
    m = pd.DataFrame(miembros, columns=["nombre_gau", "n"])
    cat["n"] = cat.municipio.map(norm)
    g1 = cat[cat.codigo_urbano == "1"].merge(m, on="n", how="left")
    nombres = (g1.dropna(subset=["nombre_gau"]).groupby("codigo_gau").nombre_gau
               .agg(lambda s: s.value_counts().index[0]))
    cat["nombre_gau"] = cat.codigo_gau.map(nombres).where(cat.codigo_urbano == "1", "")
    cat["tipo"] = cat.codigo_urbano.astype(int).map(CAT)
    sin = cat[(cat.codigo_urbano == "1") & (cat.nombre_gau.isna() | (cat.nombre_gau == ""))]
    print("GAU:", cat[cat.codigo_urbano == "1"].codigo_gau.nunique(), "municipios en GAU:", (cat.codigo_urbano == "1").sum(),
          "sin nombre de GAU:", len(sin))
    out = cat.drop(columns="n")[["codigo_ine", "municipio", "codigo_provincia", "codigo_urbano", "tipo",
                                "codigo_gau", "nombre_gau", "interaccion_funcional"]]
    d1 = RAIZ / FAM / "areas_urbanas_municipio_2026.csv"
    out.to_csv(d1, index=False, lineterminator="\n")
    registrar(FAM, d1, AU.format("listado_municipios_categoria_urbana_2026.xlsx"), ED_AU, LIC_ESP,
              "Derivado: código INE -> categoría urbana, código y nombre de la GAU (nombre tomado de listado_2026.xlsx), AUF")

    # 2. LAU - FUA (Eurostat)
    lau = pd.read_excel(lau_x, sheet_name="ES", dtype=str)
    lau.columns = [c.strip() for c in lau.columns]
    lau = lau.rename(columns={"LAU CODE": "codigo_ine", "LAU NAME NATIONAL": "lau_nombre", "NUTS3": "nuts3",
                              "POPULATION": "poblacion", "TOTAL AREA (m2)": "superficie_m2", "DEGURBA": "degurba",
                              "CITY ID": "city_id_2025", "CITY NAME": "city_nombre_2025", "FUA ID": "fua_id_2025",
                              "FUA_NAME": "fua_nombre_2025", "PERIOD": "periodo_lau"})
    lau["codigo_ine"] = lau.codigo_ine.str.zfill(5)
    fua = pd.read_excel(fua_x, dtype=str)
    fua = fua[fua.CC == "ES"].copy()
    fua["codigo_ine"] = fua["LAU CODE"].str.replace("ES_", "", regex=False).str.zfill(5)
    fua = fua.rename(columns={"FUA CODE": "fua_id_2021", "FUA NAME": "fua_nombre_2021"})[
        ["codigo_ine", "fua_id_2021", "fua_nombre_2021"]]
    lf = lau[["codigo_ine", "lau_nombre", "nuts3", "periodo_lau", "poblacion", "superficie_m2", "degurba",
              "city_id_2025", "city_nombre_2025", "fua_id_2025", "fua_nombre_2025"]].merge(fua, on="codigo_ine", how="left")
    d2 = RAIZ / FAM / "lau_fua_ES.csv"
    lf.to_csv(d2, index=False, lineterminator="\n")
    registrar(FAM, d2, LAU + " ; " + FUA, "Eurostat LAU 2025 (FUA vigente) y FUA-LAU 2021", LIC_EUROSTAT,
              "Derivado: LAU de España (código INE) -> ciudad y FUA EU-OCDE de la tabla LAU 2025 y de la tabla FUA-LAU 2021")
    print("LAU ES:", len(lf), "con FUA 2025:", (lf.fua_id_2025.fillna("") != "").sum(),
          "FUA distintas 2025:", lf.fua_id_2025.replace("", pd.NA).nunique(),
          "con FUA 2021:", lf.fua_id_2021.notna().sum())
    print(out.tipo.value_counts())


if __name__ == "__main__":
    main()
