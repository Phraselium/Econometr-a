"""V19.2 · Suelo y demanda por áreas urbanas (ampliación a posteriori, capa C4; orden del autor del 2026-12-05: «Hazlo todo»).

Pregunta: ¿hay suelo donde se concentra la demanda? La provincia no es el mercado: se trabaja por áreas urbanas, que cruzan
límites provinciales, y se compara en cada una la demanda (población, empleo y hogares nuevos) con la oferta (viviendas
nuevas del Catastro) y con el suelo disponible (solares del Catastro; viviendas previstas en el Sistema de Información Urbana
y restricciones de Red Natura 2000 y zonas inundables cuando estén en data/raw/v19).

Áreas: el Atlas Estadístico de las Áreas Urbanas del MIVAU (data/raw/v19/areas_urbanas/) si está en el repositorio; si no,
una APROXIMACIÓN PROPIA declarada: núcleos = municipios con 100.000 habitantes o más en 2025; cada municipio se asigna al
núcleo más cercano a menos de 25 km (distancia entre centroides). Se rotula en cada cifra cuál de las dos se ha usado.

Sellado: municipios de provincias selladas en v6 fuera salvo las abiertas por el autor (Madrid; docs/v19/aperturas_v6.json),
con holdout.excluir_sellados_v6_salvo_abiertas; municipios de bloques sellados de V15 y V16 fuera (sellado.mascara_v15_v16);
cada serie hasta su tope de sellado de V18. Un área con municipios excluidos se publica con la marca «incompleta».

Lee: data/base/geo/municipios.parquet; data/raw/v16/tension_social/padron_cifras_oficiales (INE, padrón); data/raw/v11/
ss_afiliacion_municipio (Seguridad Social, afiliados por municipio, cota inferior); data/raw/catastro_urbana_municipios.csv.gz
y data/raw/v4/catastro_solares_municipios.csv.gz (Catastro); data/raw/v5/ine_b1_t54562_proy_hogares.csv (INE);
data/raw/mivau_valor_tasado_municipios.csv (MIVAU); opcionales en data/raw/v19/. Escribe output/v19/p5_*.csv, añade las cifras
V19-P5-* a output/v19/hechos.json y una sección a output/v19/informe.md. Sin red; determinista.
"""
from __future__ import annotations

import json
import re
import unicodedata
import sys
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src"))
sys.path.insert(0, str(RAIZ / "src" / "v19"))
import holdout  # noqa: E402
from v18 import sellado  # noqa: E402
import umbral_concentracion as U  # noqa: E402

OUT = RAIZ / "output" / "v19"
V19RAW = RAIZ / "data" / "raw" / "v19"
UMBRAL_NUCLEO, RADIO_KM = 100_000, 25.0
A0, A1 = 2015, 2025                       # padrón y Catastro: 1-1-2015 a 1-1-2025 (tope obra_nueva_neta_catastro = 2025)
AM = 2020                                  # K35 (2.ª revisión, F): subperiodo 2020-2025, sin las altas del Catastro de 2014-2017
E0, E1 = "2015-12", "2024-12"             # afiliación: diciembre (antes de 2021 solo hay diciembre); tope anual 2025
FUERA = "Fuera de las grandes áreas urbanas"
DENSIDAD = {"baja": 0.75, "alta": 1.5}   # escenarios de capacidad neta: ejecución parcial del suelo previsto y densificación (K21)
HOG_POR_HAB = None                        # se calcula: tamaño medio del hogar nacional (INE 54562, 1-1-2026)


def municipios() -> pd.DataFrame:
    import shapely
    m = pd.read_parquet(RAIZ / "data/base/geo/municipios.parquet", columns=["cod_municipio", "nombre_municipio", "geometry"])
    g = shapely.from_wkb(m.geometry.values)
    c = shapely.centroid(g)
    m = pd.DataFrame({"cod_mun": m.cod_municipio.astype(str).str.zfill(5), "nombre": m.nombre_municipio,
                      "lon": shapely.get_x(c), "lat": shapely.get_y(c)})
    m["cod_prov"] = m.cod_mun.str[:2]
    m["excluido"] = ~m.index.isin(holdout.excluir_sellados_v6_salvo_abiertas(m, "cod_mun", "municipio").index) | \
        sellado.mascara_v15_v16_descriptiva(m.cod_mun, "municipio")
    return m


def padron() -> pd.DataFrame:
    p = pd.read_csv(RAIZ / "data/raw/v16/tension_social/padron_cifras_oficiales/ine_cifras_oficiales_padron_municipio_29005.csv.gz",
                    sep=";", dtype=str)
    p = p[(p.Sexo == "Total") & p.Periodo.isin([str(A0), str(AM), str(A1)])].copy()
    p["cod_mun"] = p.Municipios.str[:5]
    p["v"] = pd.to_numeric(p.Total.str.replace(".", "", regex=False), errors="coerce")
    return p.pivot_table(index="cod_mun", columns="Periodo", values="v").rename(columns={str(A0): "pob_0", str(AM): "pob_m", str(A1): "pob_1"})


def afiliacion() -> pd.DataFrame:
    a = pd.read_csv(RAIZ / "data/raw/v11/ss_afiliacion_municipio/afiliacion_municipio_mensual.csv.gz", dtype={"cod_municipio": str})
    a = a[a.mes.isin([E0, E1])]
    g = a.groupby(["cod_municipio", "mes"]).afiliados_suma_numerica.sum().unstack()
    g.index = g.index.str.zfill(5)
    return g.rename(columns={E0: "emp_0", E1: "emp_1"})


def catastro() -> pd.DataFrame:
    c = pd.read_csv(RAIZ / "data/raw/catastro_urbana_municipios.csv.gz", dtype={"codigo": str})
    c = c[c.serie.str.startswith("catastro_uu_res_") & c.periodo.isin([A0, AM, A1])]
    v = c.pivot_table(index="codigo", columns="periodo", values="valor").rename(columns={A0: "viv_0", AM: "viv_m", A1: "viv_1"})
    v.index = v.index.str.zfill(5)
    s = pd.read_csv(RAIZ / "data/raw/v4/catastro_solares_municipios.csv.gz", dtype={"cod_mun": str})
    tope = int(sellado.tope("catastro_solares", "municipio", "A"))
    s = s[s.anio == tope].set_index(s.cod_mun.str.zfill(5)[s.anio == tope])[["uu_solar"]].rename(columns={"uu_solar": "solares"})
    return v.join(s, how="outer")


def hogares_nuevos(m: pd.DataFrame) -> pd.Series:
    """Hogares nuevos 2026-2040 por municipio: los de su provincia (INE 54562) repartidos por su peso en la población provincial
    de 2025. Aproximación declarada: el INE no proyecta por municipio."""
    h = pd.read_csv(RAIZ / "data/raw/v5/ine_b1_t54562_proy_hogares.csv")
    h = h[h.nombre.str.endswith(". Total. ")].copy()
    h["k"] = h.nombre.str.replace(". Total. ", "", regex=False).map(U.kn)
    prov = pd.read_csv(RAIZ / "output/v5_1/T3/tablas/necesidad_provincial.csv", dtype={"cod_prov": str})[["cod_prov", "provincia"]]
    prov["k"] = prov.provincia.map(U.kn)
    h = h.merge(prov, on="k").drop_duplicates(["cod_prov", "anyo"]).pivot(index="cod_prov", columns="anyo", values="valor")
    dh = h[2041] - h[2026]
    peso = m.pob_1 / m.groupby("cod_prov").pob_1.transform("sum")
    return (m.cod_prov.map(dh) * peso).rename("hog_nuevos_2026_2040")


def areas_oficiales() -> tuple[pd.Series | None, str]:
    """Grandes áreas urbanas (GAU) del Atlas Digital de las Áreas Urbanas del MIVAU (edición 2026), descargado en V19.2 (K17)."""
    f = V19RAW / "areas_urbanas" / "areas_urbanas_municipio_2026.csv"
    if not f.exists():
        return None, ""
    t = pd.read_csv(f, dtype=str)
    t = t[t.tipo.str.startswith("Gran Área Urbana")]
    nombre = t.nombre_gau.str.replace("ÁREA URBANA DE ", "", regex=False).str.replace("ÁREA URBANA ", "", regex=False).str.title()
    return pd.Series(("Área de " + nombre).values, index=t.codigo_ine.str.zfill(5).values), \
        "MIVAU, Atlas Digital de las Áreas Urbanas 2026 (grandes áreas urbanas, GAU)"


def _dist_km(lat0, lon0, lat1, lon1):
    lat0, lon0, lat1, lon1 = map(np.radians, (lat0, lon0, lat1, lon1))
    return 2 * 6371 * np.arcsin(np.sqrt(np.sin((lat1 - lat0) / 2) ** 2 + np.cos(lat0) * np.cos(lat1) * np.sin((lon1 - lon0) / 2) ** 2))


def areas_aproximadas(m: pd.DataFrame) -> pd.Series:
    """Núcleos de UMBRAL_NUCLEO habitantes o más; los núcleos a menos de RADIO_KM entre sí forman una sola área (enlace simple), que
    toma el nombre del núcleo más poblado; cada municipio va al área de su núcleo más cercano si está a menos de RADIO_KM."""
    nuc = m[m.pob_1 >= UMBRAL_NUCLEO].sort_values("pob_1", ascending=False)
    la, lo = nuc.lat.values, nuc.lon.values
    dn = _dist_km(la[:, None], lo[:, None], la[None, :], lo[None, :])
    padre = list(range(len(nuc)))
    def raiz(i):
        while padre[i] != i:
            padre[i] = padre[padre[i]]
            i = padre[i]
        return i
    for i in range(len(nuc)):
        for j in range(i + 1, len(nuc)):
            if dn[i, j] <= RADIO_KM:
                ri, rj = raiz(i), raiz(j)
                padre[max(ri, rj)] = min(ri, rj)   # el índice menor es el núcleo más poblado
    nombre_area = np.array(["Área de " + nuc.nombre.values[raiz(i)] for i in range(len(nuc))])
    d = _dist_km(m.lat.values[:, None], m.lon.values[:, None], la[None, :], lo[None, :])
    j = d.argmin(axis=1)
    cerca = d[np.arange(len(m)), j] <= RADIO_KM
    return pd.Series(np.where(cerca, nombre_area[j], FUERA), index=m.index)


def valor_tasado_mun(anio: int) -> pd.Series:
    """Valor tasado medio de un año (cuatro trimestres) de los municipios de más de 25.000 habitantes, por código INE."""
    t = pd.read_csv(OUT / "p1_umbral_municipal.csv", dtype={"cod_mun": str})[["cod_mun", "municipio"]]
    v = pd.read_csv(RAIZ / "data/raw/mivau_valor_tasado_municipios.csv")
    v = v[v.periodo.str.startswith(str(anio))].groupby("territorio").valor.agg(["mean", "count"])
    v = v[v["count"] == 4]["mean"]
    return t.set_index("cod_mun").municipio.map(v).rename(f"vt_{anio}").dropna()


def opcional(familia: str, columnas: dict[str, str], fichero: str) -> pd.DataFrame | None:
    """Fichero de data/raw/v19/<familia>/ con codigo_ine, si está (descargas V19.2, K17); renombra columnas."""
    f = V19RAW / familia / fichero
    if not f.exists():
        return None
    t = pd.read_csv(f, dtype={"codigo_ine": str})
    return t.assign(codigo_ine=t.codigo_ine.str.zfill(5)).set_index("codigo_ine")[list(columnas)].rename(columns=columnas)


def main() -> int:
    m = municipios().set_index("cod_mun", drop=False)
    m = m.join(padron()).join(afiliacion()).join(catastro())
    m["hog_nuevos_2026_2040"] = hogares_nuevos(m)
    oficial, fuente_area = areas_oficiales()
    if oficial is not None:
        m["area"] = m.index.map(oficial).fillna(FUERA)
    else:
        m["area"] = areas_aproximadas(m)
        fuente_area = (f"aproximación propia: núcleos de {U.fmt(UMBRAL_NUCLEO)} habitantes o más, unidos si distan menos de {RADIO_KM:g} km, "
                       f"y municipios a menos de {RADIO_KM:g} km de un núcleo")
    siu = opcional("siu", {"munnumviv": "viviendas_previstas", "munnvivpnd": "viviendas_pendientes"}, "siu_municipio.csv")
    res = opcional("restricciones", {"pct_natura2000": "pct_natura2000", "pct_inundable_t100": "pct_inundable_t100", "pct_flujo_preferente": "pct_flujo_preferente", "sup_km2": "sup_km2"},
                   "restricciones_municipio.csv")
    if siu is not None:
        m = m.join(siu)
        m["en_siu"] = m.viviendas_pendientes.notna()
    if res is not None:
        m = m.join(res)
    m["nucleo_excluido"] = m.excluido & (m.pob_1 >= UMBRAL_NUCLEO)
    sumas = ["pob_0", "pob_m", "pob_1", "emp_0", "emp_1", "viv_0", "viv_m", "viv_1", "solares", "hog_nuevos_2026_2040"] + \
        (["viviendas_previstas", "viviendas_pendientes"] if siu is not None else [])
    usable = m[~m.excluido]
    a = usable.groupby("area")[sumas].sum(min_count=1)
    a["municipios"] = usable.groupby("area").size()
    a["pct_pob_excluida"] = 100 * m[m.excluido].groupby("area").pob_1.sum().reindex(a.index).fillna(0) / m.groupby("area").pob_1.sum().reindex(a.index)
    foral = usable.cod_prov.isin(["01", "20", "31", "48"])   # el Catastro de territorio común no cubre País Vasco ni Navarra
    for c in ("viv_0", "viv_m", "viv_1", "solares"):
        a[c] = usable[~foral].groupby("area")[c].sum(min_count=1).reindex(a.index)
    pct_foral = usable[foral].groupby("area").pob_1.sum().reindex(a.index).fillna(0) / usable.groupby("area").pob_1.sum().reindex(a.index)
    a.loc[pct_foral > 0.5, ["viv_0", "viv_m", "viv_1", "solares"]] = np.nan   # áreas mayoritariamente forales: sin dato de Catastro
    a["incompleta"] = a.index.isin(m[m.excluido].area.unique())
    a = a[~a.index.isin(m[m.nucleo_excluido].area.unique()) | (a.index == FUERA)]   # área con un núcleo sellado: fuera entera
    a["d_pob"] = a.pob_1 - a.pob_0
    a["d_emp"] = a.emp_1 - a.emp_0
    a["d_viv"] = a.viv_1 - a.viv_0
    a["d_pob_m"] = a.pob_1 - a.pob_m
    a["d_viv_m"] = a.viv_1 - a.viv_m
    a["viv_por_100_hab_nuevos"] = 100 * a.d_viv / a.d_pob.where(a.d_pob > 0)
    a["emp_por_viv_nueva"] = a.d_emp / a.d_viv.where(a.d_viv > 0)
    a["solares_por_hogar_nuevo"] = a.solares / a.hog_nuevos_2026_2040.where(a.hog_nuevos_2026_2040 > 0)
    if siu is not None:
        a["pct_pob_en_siu"] = 100 * usable[usable.en_siu].groupby("area").pob_1.sum().reindex(a.index).fillna(0) / a.pob_1
        a["siu_pendientes_sobre_hogares"] = a.viviendas_pendientes / a.hog_nuevos_2026_2040.where(a.hog_nuevos_2026_2040 > 0)
        a.loc[a.pct_pob_en_siu < 80, "siu_pendientes_sobre_hogares"] = np.nan   # cobertura del SIU insuficiente en el área
    if res is not None:
        w = usable.dropna(subset=["pct_natura2000", "sup_km2"])
        a["pct_natura2000"] = w.groupby("area").apply(lambda x: np.average(x.pct_natura2000, weights=x.sup_km2), include_groups=False)
        for col in ("pct_inundable_t100", "pct_flujo_preferente"):   # SNCZI (descarga manual del autor, V19.2); 0 = sin tramo estudiado
            w2 = usable.dropna(subset=[col, "sup_km2"])
            if len(w2):
                a[col] = w2.groupby("area").apply(lambda x, c=col: np.average(x[c], weights=x.sup_km2), include_groups=False)
    # precio: valor tasado de los municipios de más de 25.000 habitantes, media ponderada por población
    vt = pd.read_csv(OUT / "p1_umbral_municipal.csv", dtype={"cod_mun": str}).set_index("cod_mun")
    j = usable.join(vt[["valor_tasado", "q_central"]], how="inner")
    a["valor_tasado_ponderado"] = j.groupby("area").apply(lambda x: np.average(x.valor_tasado, weights=x.pob_1), include_groups=False)
    a["pct_pob_con_precio"] = 100 * j.groupby("area").pob_1.sum().reindex(a.index).fillna(0) / a.pob_1
    a.loc[a.pct_pob_con_precio < 40, "valor_tasado_ponderado"] = np.nan   # sin precio si los municipios con dato no llegan al 40 % de la población
    a["q_central"] = a.valor_tasado_ponderado / (U.COSTE_EJECUCION["central"] * U.RECARGO)
    # respuesta de la oferta, descriptiva: variación del log de las viviendas frente a la del valor tasado, 2015-2024 (no es una elasticidad)
    vt0 = valor_tasado_mun(2015)
    jj = usable.join(vt[["valor_tasado"]], how="inner").join(vt0, how="inner")
    p0 = jj.groupby("area").apply(lambda x: np.average(x.vt_2015, weights=x.pob_1), include_groups=False)
    p1 = jj.groupby("area").apply(lambda x: np.average(x.valor_tasado, weights=x.pob_1), include_groups=False)
    a["dlog_precio_2015_2024"] = np.log(p1 / p0).reindex(a.index).where(a.pct_pob_con_precio >= 40)
    a["dlog_viv_2015_2025"] = np.log(a.viv_1 / a.viv_0)
    a["viv_sobre_precio"] = a.dlog_viv_2015_2025 / a.dlog_precio_2015_2024.where(a.dlog_precio_2015_2024 > 0.05)
    a = a.sort_values("pob_1", ascending=False)
    a.to_csv(OUT / "p5_areas.csv", index_label="area")
    m[["cod_mun", "nombre", "cod_prov", "area", "excluido"] + sumas].to_csv(OUT / "p5_municipios_area.csv", index=False)

    # ---- cifras
    ana = a.sum(numeric_only=True)   # territorio analizado (sin municipios excluidos); viviendas y solares, solo territorio común
    grandes = a[a.index != FUERA].head(6)
    resto = a[~a.index.isin(grandes.index)]
    cuota = lambda col: 100 * grandes[col].sum() / ana[col]
    com = lambda t: t[t.d_viv.notna()]
    viv_g = 100 * com(grandes).d_viv.sum() / com(grandes).d_pob.sum()
    viv_r = 100 * com(resto).d_viv.sum() / com(resto).d_pob.sum()
    fu = ["INE padrón (cifras oficiales)", "Seguridad Social, afiliados por municipio", "Catastro, estadística de bienes urbanos", fuente_area]
    excl = 100 * m[m.excluido].pob_1.sum() / m.pob_1.sum()
    nota = (f"áreas: {fuente_area}; seis mayores por población: {', '.join(grandes.index)}; cuotas sobre el territorio analizado: todas las provincias "
            f"y municipios tras las aperturas del 5 y el 6-12-2026 (población excluida: {excl:.0f} % de la de 2025)".replace(".", ",", 1)
            .replace(",", ",", 0))
    U.HECHOS.clear()
    U.hecho("P5-CUOTA-POB-6AREAS", f"Cuota de las seis mayores áreas urbanas analizadas en el aumento de la población del territorio analizado, {A0}-{A1}",
            cuota("d_pob"), None, None, "%", f"{A0}-{A1}", "España; seis áreas urbanas", fu, "hecho", "sin rango", "p5", nota)
    U.hecho("P5-CUOTA-EMP-6AREAS", f"Cuota de las seis mayores áreas urbanas analizadas en el aumento de los afiliados del territorio analizado, diciembre de {E0[:4]} a diciembre de {E1[:4]}",
            cuota("d_emp"), None, None, "%", f"{E0[:4]}-{E1[:4]}", "España; seis áreas urbanas", fu, "hecho", "sin rango", "p5",
            nota + "; afiliados por municipio de la cuenta de cotización, cota inferior (celdas de menos de cinco sin dato)")
    U.hecho("P5-CUOTA-VIV-6AREAS", f"Cuota de las seis mayores áreas urbanas analizadas en el aumento de las viviendas del Catastro del territorio analizado (territorio común), {A0}-{A1}",
            cuota("d_viv"), None, None, "%", f"{A0}-{A1}", "España (territorio común); seis áreas urbanas", fu, "hecho", "sin rango", "p5", nota)
    U.hecho("P5-VIV-POR-100-HAB-6AREAS", f"Viviendas nuevas (Catastro) por cada 100 habitantes nuevos en las seis mayores áreas urbanas, {A0}-{A1}",
            viv_g, None, None, "viviendas por 100 habitantes", f"{A0}-{A1}", "seis áreas urbanas", fu, "hecho", "sin rango", "p5",
            nota + f"; en el resto del territorio analizado: {viv_r:.0f}".replace(".", ","))
    U.hecho("P5-VIV-POR-100-HAB-RESTO", f"Viviendas nuevas (Catastro) por cada 100 habitantes nuevos fuera de las seis mayores áreas urbanas, {A0}-{A1}",
            viv_r, None, None, "viviendas por 100 habitantes", f"{A0}-{A1}", "resto del territorio analizado", fu, "hecho", "sin rango", "p5", nota)
    # K35 (2.ª revisión, F): las mismas comparaciones en 2020-2025
    viv_gm = 100 * com(grandes).d_viv_m.sum() / com(grandes).d_pob_m.sum()
    viv_rm = 100 * com(resto).d_viv_m.sum() / com(resto).d_pob_m.sum()
    U.hecho(f"P5-CUOTA-POB-6AREAS-{AM}-{A1}", f"Cuota de las seis mayores áreas urbanas en el aumento de la población, {AM}-{A1}", cuota("d_pob_m"), None, None, "%", f"{AM}-{A1}",
            "España; seis áreas urbanas", fu, "hecho", "sin rango", "p5", nota)
    U.hecho(f"P5-CUOTA-VIV-6AREAS-{AM}-{A1}", f"Cuota de las seis mayores áreas urbanas en el aumento de las viviendas del Catastro (territorio común), {AM}-{A1}", cuota("d_viv_m"), None, None, "%",
            f"{AM}-{A1}", "España (territorio común); seis áreas urbanas", fu, "hecho", "sin rango", "p5", nota)
    U.hecho(f"P5-VIV-POR-100-HAB-6AREAS-{AM}-{A1}", f"Viviendas nuevas (Catastro) por cada 100 habitantes nuevos en las seis mayores áreas urbanas, {AM}-{A1}", viv_gm, None, None,
            "viviendas por 100 habitantes", f"{AM}-{A1}", "seis áreas urbanas", fu, "hecho", "sin rango", "p5", nota)
    U.hecho(f"P5-VIV-POR-100-HAB-RESTO-{AM}-{A1}", f"Viviendas nuevas (Catastro) por cada 100 habitantes nuevos fuera de las seis mayores áreas urbanas, {AM}-{A1}", viv_rm, None, None,
            "viviendas por 100 habitantes", f"{AM}-{A1}", "resto del territorio analizado", fu, "hecho", "sin rango", "p5", nota)
    U.hecho("P5-CUOTA-SOLARES-6AREAS", f"Cuota de las seis mayores áreas urbanas analizadas en los solares del Catastro ({int(sellado.tope('catastro_solares', 'municipio', 'A'))})",
            100 * grandes.solares.sum() / a.solares.sum(), None, None, "%", str(sellado.tope("catastro_solares", "municipio", "A")), "territorio común analizado", fu, "hecho", "sin rango", "p5",
            nota + "; un solar es una parcela, no una capacidad en viviendas")
    U.hecho("P5-CUOTA-HOGARES-6AREAS", "Cuota de las seis mayores áreas urbanas analizadas en los hogares nuevos proyectados 2026-2040 (reparto municipal propio)",
            100 * grandes.hog_nuevos_2026_2040.sum() / a.hog_nuevos_2026_2040.clip(lower=0).sum(), None, None, "%", "2026-2040", "territorio analizado", fu + ["INE 54562"],
            "juicio experto (calibración)", "sin rango", "p5", nota + "; hogares de la provincia repartidos por población municipal de 2025")
    if siu is not None:
        fu_s = fu + ["MIVAU, Sistema de Información Urbana (datos de 26-11-2026)"]
        g = a[(a.index != FUERA) & a.siu_pendientes_sobre_hogares.notna()]
        g6 = grandes[grandes.siu_pendientes_sobre_hogares.notna()]
        U.hecho("P5-SIU-PENDIENTES-6AREAS", "Viviendas previstas pendientes de materializar en el suelo en desarrollo (SIU) por hogar nuevo proyectado 2026-2040, "
                "seis mayores áreas urbanas con cobertura del SIU de al menos el 80 % de su población",
                g6.viviendas_pendientes.sum() / g6.hog_nuevos_2026_2040.sum(), DENSIDAD["baja"] * g6.viviendas_pendientes.sum() / g6.hog_nuevos_2026_2040.sum(),
                DENSIDAD["alta"] * g6.viviendas_pendientes.sum() / g6.hog_nuevos_2026_2040.sum(), "cociente", "SIU 2026; 2026-2040",
                f"{len(g6)} de las seis mayores áreas: {', '.join(g6.index)}", fu_s, "juicio experto (calibración)", "rango", "p5",
                nota + f"; min: solo se ejecuta el {100 * DENSIDAD['baja']:.0f} % de lo previsto; max: densidad un {100 * (DENSIDAD['alta'] - 1):.0f} % mayor; sin el atraso acumulado")
        # K33: cociente de cada una de las seis áreas (el agregado esconde que Sevilla y Málaga tienen suelo de sobra y las demás no)
        for nom_, r_ in g.head(10).iterrows():
            U.hecho("P5-SIU-PENDIENTES-" + re.sub(r"[^A-Z]", "", unicodedata.normalize("NFKD", nom_.replace("Área de ", "")).encode("ascii", "ignore").decode().upper()),
                    f"Viviendas previstas pendientes en el suelo en desarrollo (SIU) por hogar nuevo proyectado 2026-2040, {nom_}",
                    r_.viviendas_pendientes / r_.hog_nuevos_2026_2040, None, None, "cociente", "SIU 2026; 2026-2040", nom_, fu_s, "juicio experto (calibración)", "sin rango", "p5",
                    "sin el atraso acumulado")
        U.hecho("P5-SIU-AREAS-BAJO-1", "Grandes áreas urbanas cuyas viviendas pendientes en el suelo en desarrollo (SIU) no llegan a los hogares nuevos proyectados 2026-2040",
                int((g.siu_pendientes_sobre_hogares < 1).sum()), int((g.siu_pendientes_sobre_hogares * DENSIDAD["alta"] < 1).sum()),
                int((g.siu_pendientes_sobre_hogares * DENSIDAD["baja"] < 1).sum()), "áreas", "SIU 2026; 2026-2040", f"{len(g)} grandes áreas con cobertura del SIU de al menos el 80 %",
                fu_s, "juicio experto (calibración)", "rango", "p5", nota + "; el SIU no cuenta el suelo urbano consolidado (solares y rehabilitación); "
                f"min: densidad un {100 * (DENSIDAD['alta'] - 1):.0f} % mayor que la planeada; max: solo se ejecuta el {100 * DENSIDAD['baja']:.0f} % de lo previsto; "
                "los hogares nuevos no incluyen el atraso acumulado")
        # K36 (equipo rojo, V): contando además los solares del Catastro a una vivienda por solar (cota baja de su capacidad)
        gs = (g.viviendas_pendientes + g.solares.fillna(0)) / g.hog_nuevos_2026_2040
        U.hecho("P5-SIU-AREAS-BAJO-1-CON-SOLARES", "Grandes áreas urbanas cuyas viviendas pendientes en el SIU más un solar = una vivienda no llegan a los hogares nuevos 2026-2040",
                int((gs < 1).sum()), None, None, "áreas", "SIU 2026; Catastro; 2026-2040", f"{len(g)} grandes áreas", fu_s, "juicio experto (calibración)", "sin rango", "p5",
                "K36: un solar es una parcela; contarlo como una vivienda es una cota baja; Bilbao y las áreas forales sin solares del Catastro común")
        for nom_ in g.index[:3]:
            U.hecho("P5-SIU-MAS-SOLARES-" + re.sub(r"[^A-Z]", "", unicodedata.normalize("NFKD", nom_.replace("Área de ", "")).encode("ascii", "ignore").decode().upper()),
                    f"Viviendas pendientes en el SIU más solares del Catastro (una vivienda por solar) por hogar nuevo proyectado 2026-2040, {nom_}", float(gs.loc[nom_]), None, None,
                    "cociente", "SIU 2026; Catastro; 2026-2040", nom_, fu_s, "juicio experto (calibración)", "sin rango", "p5", "K36")
        U.hecho("P5-SIU-PENDIENTES-ESPANA", "Viviendas previstas pendientes de materializar en el suelo en desarrollo del SIU, municipios analizados",
                usable.viviendas_pendientes.sum(), None, None, "viviendas", "SIU 2026", f"{int(usable.en_siu.sum())} municipios analizados con dato en el SIU",
                fu_s[-1:], "hecho", "sin rango", "p5", "cobertura parcial del SIU; todas las provincias")
    if res is not None:
        U.hecho("P5-NATURA-6AREAS", "Parte de la superficie de las seis mayores áreas urbanas dentro de la Red Natura 2000",
                np.average(grandes.pct_natura2000.dropna(), weights=None) if grandes.pct_natura2000.notna().any() else None, None, None, "%", "2024",
                "seis áreas urbanas (media simple de áreas, cada una ponderada por superficie)", fu + ["MITECO, Red Natura 2000 (diciembre de 2024); IGN, límites municipales"],
                "hecho", "sin rango", "p5", nota)
    if res is not None and "pct_inundable_t100" in a and grandes.pct_inundable_t100.notna().any():
        U.hecho("P5-INUNDABLE-6AREAS", "Parte de la superficie de las seis mayores áreas urbanas en zona inundable con periodo de retorno de 100 años (SNCZI)",
                grandes.pct_inundable_t100.mean(), None, None, "%", "SNCZI (capas vigentes en 2026)",
                "seis áreas urbanas (media simple de áreas, cada una ponderada por superficie)", fu + ["MITECO, Sistema Nacional de Cartografía de Zonas Inundables (SNCZI)"],
                "hecho", "sin rango", "p5", nota + f"; zona de flujo preferente: {grandes.pct_flujo_preferente.mean():.1f} %".replace(".", ",")
                + "; 0 en un municipio significa que no tiene tramos estudiados en el SNCZI, no que no tenga riesgo: es una cota inferior")
    nuevos = list(U.HECHOS)
    _v = {h["id"]: h["valor"] for h in nuevos}
    siu6, nat6, inu6 = _v.get("V19-P5-SIU-PENDIENTES-6AREAS"), _v.get("V19-P5-NATURA-6AREAS"), _v.get("V19-P5-INUNDABLE-6AREAS")
    h = [x for x in json.loads((OUT / "hechos.json").read_text(encoding="utf-8")) if not x["id"].startswith("V19-P5-")]
    (OUT / "hechos.json").write_text(json.dumps(h + nuevos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # ---- informe
    L = ["", '<a id="p5"></a>', "## P5. Suelo y demanda por áreas urbanas", "",
         f"Áreas: {fuente_area}. Madrid está abierta por orden del autor (V19.2); las otras diez provincias selladas en v6 y los municipios de "
         "bloques sellados de V15 y V16 no se leen; un área con un núcleo sellado queda fuera entera, y la tabla da la parte de la población de cada área que queda "
         "excluida. Viviendas y solares: solo territorio común (el Catastro no cubre País Vasco ni Navarra).", "",
         "| Área | Municipios | % población excluida | Población 2025 | Δ población 2015-2025 | Δ afiliados 2015-2024 | Δ viviendas 2015-2025 | Viviendas por 100 hab. nuevos | Solares 2026 | Hogares nuevos 2026-2040 | Precio/coste mínimo | Incompleta |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for n, r in a.head(25).iterrows():
        L.append(f"| {n} | {int(r.municipios)} | {U.fmt(r.pct_pob_excluida)} | {U.fmt(r.pob_1)} | {U.fmt(r.d_pob)} | {U.fmt(r.d_emp)} | {U.fmt(r.d_viv)} | {U.fmt(r.viv_por_100_hab_nuevos)} | "
                 f"{U.fmt(r.solares)} | {U.fmt(r.hog_nuevos_2026_2040)} | {U.fmt(r.q_central, 2)} | {'sí' if r.incompleta else 'no'} |")
    L += ["", f"Seis mayores áreas: {U.fmt(cuota('d_pob'), 1)} % del aumento de la población, {U.fmt(cuota('d_emp'), 1)} % del de los afiliados y "
          f"{U.fmt(cuota('d_viv'), 1)} % del de las viviendas. Viviendas nuevas por cada 100 habitantes nuevos: {U.fmt(viv_g)} en esas áreas y {U.fmt(viv_r)} en el resto.",
          "Lectura: la demanda se concentra en las grandes áreas en mayor proporción que la vivienda nueva. Es una descripción, no un efecto. Fuera de las grandes "
          "áreas pesan las segundas residencias y los municipios que pierden población, que inflan las viviendas por habitante nuevo.",
          "Respuesta de la oferta (descriptiva): variación del log de las viviendas 2015-2025 sobre la del valor tasado 2015-2024, columna viv_sobre_precio de p5_areas.csv; "
          "no es una elasticidad, porque precio y cantidad se mueven a la vez.",
          "Capacidad del suelo en desarrollo (SIU, MIVAU): viviendas previstas pendientes de materializar por hogar nuevo proyectado 2026-2040 en las seis "
          f"mayores áreas con cobertura: {U.fmt(siu6, 2)} (con ejecución del {100 * DENSIDAD['baja']:.0f} %: {U.fmt(siu6 * DENSIDAD['baja'], 2)}; con densidad un "
          f"{100 * (DENSIDAD['alta'] - 1):.0f} % mayor: {U.fmt(siu6 * DENSIDAD['alta'], 2)}). Por debajo de 1, el suelo en desarrollo no basta ni para los hogares "
          "nuevos, sin contar el atraso; el suelo urbano consolidado (solares, rehabilitación, cambios de uso) queda fuera del SIU.",
          f"Red Natura 2000: {U.fmt(nat6, 1)} % de la superficie de las seis mayores áreas (media de áreas). Zona inundable a 100 años (SNCZI): "
          f"{U.fmt(inu6, 1)} % (cota inferior: el SNCZI solo cubre los tramos estudiados). Las dos capas se solapan en parte y no se restan del SIU, "
          "que no da la localización de cada sector.",
          "Detalle: p5_areas.csv y p5_municipios_area.csv."]
    inf = (OUT / "informe.md").read_text(encoding="utf-8")
    inf = inf.split('\n<a id="p5"></a>')[0].rstrip("\n").split("\n## Límites")[0]
    lim = (OUT / "informe.md").read_text(encoding="utf-8").split("\n## Límites", 1)
    (OUT / "informe.md").write_text(inf + "\n".join(L) + "\n\n## Límites" + (lim[1] if len(lim) > 1 else "\n"), encoding="utf-8")
    print(f"V19 P5: {len(a)} áreas ({fuente_area}); {len(nuevos)} cifras")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
