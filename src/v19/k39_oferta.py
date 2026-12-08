"""V19 K39 (orden del autor del 2026-12-06, «Analiza los 6 puntos»): capacidad de oferta, sin estimación.

Descriptivo (C4) a partir de las descargas oficiales de data/raw/v19/k39_20261206 (manifiestos con URL, edición y sha256):
  1. mano de obra de la construcción: edad, nacionalidad y vacantes (INE, EPA y ETCL);
  3. antigüedad del parque (Censo 2021) y reposición potencial con supuestos de vida útil declarados;
  4. tiempo de desplazamiento al trabajo o estudio en los municipios de más de 50.000 habitantes de las grandes áreas (ECEPOV 2021);
  5. segunda residencia de los hogares residentes (ECEPOV 2021) y escala del Plan Estatal de Vivienda 2026-2030 frente al coste de construir.
Escribe output/v19/p10_*.csv, añade V19-P10-* a output/v19/hechos.json y una sección P10 a output/v19/informe.md. Sin red; determinista.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src"))
sys.path.insert(0, str(RAIZ / "src" / "v19"))
import holdout  # noqa: E402
import umbral_concentracion as U  # noqa: E402

ALCANCE_TERRITORIAL = "nacional y municipios con holdout.excluir_sellados_v6_salvo_abiertas (todas las provincias v6 abiertas por el autor)"

K = RAIZ / "data" / "raw" / "v19" / "k39_20261206"
OUT = RAIZ / "output" / "v19"
AN = "2025"                     # último año completo (EPA y ETCL)
A0 = "2008"                     # primer año de la EPA con CNAE-09

FU_EPA_E = ["INE, Encuesta de Población Activa: ocupados por grupo de edad y rama de actividad (tabla 65124)"]
FU_EPA_N = ["INE, Encuesta de Población Activa: ocupados por nacionalidad y sector económico (tabla 65127)"]
FU_ETCL = ["INE, Encuesta Trimestral de Coste Laboral: vacantes por secciones de actividad (tabla 6048)"]
FU_CENSO = ["INE, Censo de Población y Viviendas 2021: viviendas por año de construcción del edificio (tabla 59516)"]
FU_ECEPOV_T = ["INE, Encuesta de Características Esenciales de la Población y las Viviendas 2021: tiempo diario de desplazamiento (tablas 55351 y 55379)"]
FU_ECEPOV_S = ["INE, ECEPOV 2021: hogares con segunda residencia, lugar y días de uso (tablas 56590, 56607 y 56611)"]
FU_PEV = ["Real Decreto del Plan Estatal de Vivienda 2026-2030 (Consejo de Ministros de 21-04-2026; reparto de 28-04-2026): 7.000 millones de euros, al menos un 40 % para construcción y adquisición"]

EDAD_MEDIA = {"De 16 a 19 años": 17.5, "De 20 a 24 años": 22, "De 25 a 29 años": 27, "De 30 a 39 años": 34.5, "De 40 a 49 años": 44.5,
              "De 50 a 59 años": 54.5, "De 60 a 64 años": 62, "De 65 a 69 años": 67, "70 y más años": 72}
MENOS30 = ["De 16 a 19 años", "De 20 a 24 años", "De 25 a 29 años"]
MAS50 = ["De 50 a 59 años", "De 60 a 64 años", "De 65 a 69 años", "70 y más años"]
PEV_TOTAL, PEV_CONSTR = 7_000e6, 0.40      # euros y cuota mínima de construcción y adquisición (texto del plan)
SUP_M2 = 90.0                              # supuesto: m² construidos por vivienda (declarado; sensibilidad 70-110)
VIDA = (80, 100)                           # supuestos de vida útil del edificio, años
AREAS = ["Área de Madrid", "Área de Barcelona", "Área de Valencia", "Área de Sevilla", "Área de Málaga", "Área de Bilbao",
         "Área de Zaragoza", "Área de Murcia", "Área de Central De Asturias"]


def rd(rel: str) -> pd.DataFrame:
    d = pd.read_csv(K / rel, sep=";", dtype=str, encoding="utf-8-sig")
    d["Total"] = pd.to_numeric(d["Total"].str.replace(".", "", regex=False).str.replace(",", ".", regex=False), errors="coerce")
    return d


# ------------------------------------------------------------------------------------------------ 1. mano de obra
def mano_obra() -> pd.DataFrame:
    d = rd("epa_construccion/ine_t65124.csv")
    rama = d.columns[1]
    d = d[(d.Sexo == "Ambos sexos") & d[rama].str.match(r"^(F |Total$)")].assign(anio=lambda x: x.Periodo.str[:4], r=lambda x: x[rama].str[:1])
    n = d.groupby("anio").Periodo.nunique()
    d = d[d.anio.isin(n.index[n == 4])]
    a = d.groupby(["r", "Edad", "anio"]).Total.mean().unstack("anio")
    filas = []
    for r, et in (("F", "Construcción"), ("T", "Todas las ramas")):
        x = a.loc[r]
        for y in x.columns:
            tot = x.loc["Total", y]
            filas.append({"rama": et, "anio": int(y), "ocupados_miles": tot, "pct_menos_30": 100 * x.loc[MENOS30, y].sum() / tot,
                          "pct_50_y_mas": 100 * x.loc[MAS50, y].sum() / tot,
                          "edad_media_aprox": sum(x.loc[k, y] * v for k, v in EDAD_MEDIA.items()) / sum(x.loc[k, y] for k in EDAD_MEDIA)})
    t = pd.DataFrame(filas)
    nac = rd("epa_construccion/ine_t65127.csv")
    nac = nac[nac.Sexo == "Ambos sexos"].assign(anio=lambda x: x.Periodo.str[:4])
    nac = nac[nac.anio.isin(n.index[n == 4])]
    b = nac.groupby(["Sector económico", "Nacionalidad", "anio"]).Total.mean().unstack("anio")
    for s, et in (("Construcción", "Construcción"), ("Total", "Todas las ramas")):
        for y in b.columns:
            m = (t.rama == et) & (t.anio == int(y))
            t.loc[m, "pct_extranjera"] = 100 * b.loc[(s, "Extranjera: Total"), y] / b.loc[(s, "Total"), y]
            t.loc[m, "pct_doble"] = 100 * b.loc[(s, "Doble nacionalidad"), y] / b.loc[(s, "Total"), y]
            t.loc[m, "extranjera_miles"] = b.loc[(s, "Extranjera: Total"), y]
            t.loc[m, "doble_miles"] = b.loc[(s, "Doble nacionalidad"), y]
    v = rd("vacantes_coste/ine_t6048.csv")
    v = v.assign(s=v.iloc[:, 0].str[:2], anio=v.Periodo.str[:4])
    nv = v.groupby("anio").Periodo.nunique()
    v = v[v.anio.isin(nv.index[nv == 4])]
    vf = v[v.s == "F "].groupby("anio").Total.mean()
    vt = v[v.s == "B_"].groupby("anio").Total.mean()
    for y in vf.index:
        m = (t.rama == "Construcción") & (t.anio == int(y))
        t.loc[m, "vacantes"] = vf[y]
        t.loc[m, "pct_vacantes_total"] = 100 * vf[y] / vt[y]
    t.round(4).to_csv(OUT / "p10_mano_obra.csv", index=False)

    c = t[t.rama == "Construcción"].set_index("anio")
    g = t[t.rama == "Todas las ramas"].set_index("anio")
    a0, a1 = int(A0), int(AN)
    U.hecho("P10-CONSTR-EDAD-MEDIA", f"Edad media aproximada de los ocupados de la construcción, {AN} (min: {A0})", c.loc[a1, "edad_media_aprox"],
            c.loc[a0, "edad_media_aprox"], g.loc[a1, "edad_media_aprox"], "años", f"{A0}-{AN}", "España", FU_EPA_E, "hecho", "referencias", "p10",
            f"marcas de clase de los grupos de edad; min: {A0}; max: todas las ramas en {AN}")
    U.hecho("P10-CONSTR-MENOS-30", f"Ocupados de la construcción con menos de 30 años, % ({AN}; min: {A0})", c.loc[a1, "pct_menos_30"], c.loc[a0, "pct_menos_30"],
            g.loc[a1, "pct_menos_30"], "% de los ocupados del sector", f"{A0}-{AN}", "España", FU_EPA_E, "hecho", "referencias", "p10",
            f"min: construcción en {A0}; max: todas las ramas en {AN}")
    U.hecho("P10-CONSTR-50-Y-MAS", f"Ocupados de la construcción con 50 años o más, % ({AN}; min: {A0})", c.loc[a1, "pct_50_y_mas"], c.loc[a0, "pct_50_y_mas"],
            g.loc[a1, "pct_50_y_mas"], "% de los ocupados del sector", f"{A0}-{AN}", "España", FU_EPA_E, "hecho", "referencias", "p10",
            f"min: construcción en {A0}; max: todas las ramas en {AN}")
    U.hecho("P10-CONSTR-EXTRANJERA", f"Ocupados de la construcción con nacionalidad extranjera, % ({AN}; min: 2015; max: todas las ramas)", c.loc[a1, "pct_extranjera"],
            c.loc[2015, "pct_extranjera"], g.loc[a1, "pct_extranjera"], "% de los ocupados del sector", f"2015-{AN}", "España", FU_EPA_N, "hecho", "referencias", "p10",
            "sin contar la doble nacionalidad")
    d_tot = c.loc[a1, "ocupados_miles"] - c.loc[2015, "ocupados_miles"]
    d_ext = c.loc[a1, "extranjera_miles"] - c.loc[2015, "extranjera_miles"]
    d_dob = c.loc[a1, "doble_miles"] - c.loc[2015, "doble_miles"]
    U.hecho("P10-CONSTR-AUMENTO-EXTRANJERA", f"Parte del aumento de ocupados de la construcción 2015-{AN} con nacionalidad extranjera", 100 * d_ext / d_tot,
            100 * d_ext / d_tot, 100 * (d_ext + d_dob) / d_tot, "% del aumento", f"2015-{AN}", "España", FU_EPA_N, "hecho", "referencias", "p10",
            f"aumento {d_tot:.0f} miles; extranjera {d_ext:.0f}; doble nacionalidad {d_dob:.0f}; max: con la doble nacionalidad")
    U.hecho("P10-CONSTR-VACANTES", f"Vacantes en la construcción, media trimestral {AN} (min: 2016; max: máximo anual)", c.loc[a1, "vacantes"], c.loc[2016, "vacantes"],
            c.vacantes.max(), "puestos vacantes", f"2016-{AN}", "España", FU_ETCL, "hecho", "referencias", "p10",
            f"max en {int(c.vacantes.idxmax())}; {c.loc[a1, 'pct_vacantes_total']:.1f} % de las vacantes de la economía")
    return t


# ------------------------------------------------------------------------------------------------ 3. antigüedad y reposición
def antiguedad() -> dict:
    d = rd("censo_antiguedad/ine_tpx59516.csv")
    d.columns = ["tipo", "anio", "Total"]
    tot = d[d.tipo == "Total"].set_index("anio").Total
    pri = d[d.tipo == "Vivienda principal"].set_index("anio").Total
    t = pd.DataFrame({"total": tot, "principal": pri})
    t.to_csv(OUT / "p10_parque_antiguedad.csv")
    conocido = tot["Total"] - tot["No consta"]
    pre60 = tot[["Antes de 1900", "De 1900 a 1920", "De 1921 a 1940", "De 1941 a 1950", "De 1951 a 1960"]].sum()
    d6180 = tot[["De 1961 a 1970", "De 1971 a 1980"]].sum()
    pre60_p = pri[["Antes de 1900", "De 1900 a 1920", "De 1921 a 1940", "De 1941 a 1950", "De 1951 a 1960"]].sum()
    U.hecho("P10-PARQUE-ANTES-1961", "Viviendas familiares en edificios construidos antes de 1961 (Censo 2021)", pre60, pre60_p, None, "viviendas", "2021", "España",
            FU_CENSO, "hecho", "sin rango", "p10", f"{100 * pre60 / conocido:.1f} % de las de año conocido; min: solo principales ({pre60_p:.0f})")
    U.hecho("P10-PARQUE-1961-1980", "Viviendas familiares en edificios construidos en 1961-1980 (Censo 2021)", d6180, None, None, "viviendas", "2021", "España",
            FU_CENSO, "hecho", "sin rango", "p10", f"{100 * d6180 / conocido:.1f} % de las de año conocido")
    # Reposición potencial: viviendas que cumplen la vida útil en 2026-2040 (reparto uniforme dentro de cada tramo del Censo)
    tramos = {"De 1900 a 1920": (1900, 1920), "De 1921 a 1940": (1921, 1940), "De 1941 a 1950": (1941, 1950), "De 1951 a 1960": (1951, 1960),
              "De 1961 a 1970": (1961, 1970)}

    def cumplen(vida: int, serie: pd.Series) -> float:
        lo, hi = 2026 - vida, 2040 - vida
        s = 0.0
        for k, (a, b) in tramos.items():
            sol = max(0, min(b, hi) - max(a, lo) + 1)
            s += serie[k] * sol / (b - a + 1)
        return s / 15
    r = {v: cumplen(v, tot) for v in VIDA}
    rp = {v: cumplen(v, pri) for v in VIDA}
    U.hecho("P10-REPOSICION-POTENCIAL", f"Viviendas al año que cumplen {VIDA[0]}-{VIDA[1]} años de vida en 2026-2040 (todas las familiares)", (r[VIDA[0]] + r[VIDA[1]]) / 2,
            min(r.values()), max(r.values()), "viviendas/año", "2026-2040", "España", FU_CENSO, "calibracion", "rango", "p10",
            f"supuesto de vida útil de {VIDA[0]} y {VIDA[1]} años; reparto uniforme dentro de cada tramo del Censo; no es una previsión de derribos")
    U.hecho("P10-REPOSICION-POTENCIAL-PRINCIPALES", f"Viviendas principales al año que cumplen {VIDA[0]}-{VIDA[1]} años de vida en 2026-2040", (rp[VIDA[0]] + rp[VIDA[1]]) / 2,
            min(rp.values()), max(rp.values()), "viviendas/año", "2026-2040", "España", FU_CENSO, "calibracion", "rango", "p10",
            "mismos supuestos; solo viviendas principales")
    return {"pre60": pre60, "conocido": conocido, "r": r, "total": tot["Total"]}


# ------------------------------------------------------------------------------------------------ 4. desplazamientos
def desplazamientos() -> pd.DataFrame:
    m = pd.read_csv(OUT / "p5_municipios_area.csv", dtype={"cod_mun": str, "cod_prov": str})
    m = holdout.excluir_sellados_v6_salvo_abiertas(m, "cod_mun", "municipio")
    d = rd("censo_desplazamientos/ine_tpx55379.csv")
    d = d[(d.Edad == "Total") & (d.Sexo == "Ambos Sexos")]
    w = d.pivot_table(index="Municipios", columns="Tiempo diario", values="Total", aggfunc="sum")
    w["p40"] = 100 * w[["Entre 40 y 59 minutos", "Entre 60 y 89 minutos", "90 minutos o más"]].sum(axis=1) / w["Total"]
    j = w.join(m.set_index("nombre")[["area", "cod_mun"]], how="inner")
    j = j[j.area.isin(AREAS)].reset_index().rename(columns={"index": "municipio", "Municipios": "municipio"})
    cap = {"Área de Madrid": "Madrid", "Área de Barcelona": "Barcelona", "Área de Valencia": "València", "Área de Sevilla": "Sevilla", "Área de Málaga": "Málaga",
           "Área de Bilbao": "Bilbao", "Área de Zaragoza": "Zaragoza", "Área de Murcia": "Murcia", "Área de Central De Asturias": "Oviedo"}
    j["central"] = j.apply(lambda r: r.municipio == cap[r.area], axis=1)
    j[["area", "municipio", "cod_mun", "central", "Total", "p40"]].round(2).to_csv(OUT / "p10_desplazamientos_areas.csv", index=False)
    n = rd("censo_desplazamientos/ine_tpx55351.csv")
    n = n[(n.Nacionalidad == "Total") & (n.Edad == "Total") & (n["Tipo de hogar"] == "Total") & (n.Sexo == "Ambos Sexos")].set_index("Tiempo diario").Total
    p40_nac = 100 * n[["Entre 40 y 59 minutos", "Entre 60 y 89 minutos", "90 minutos o más"]].sum() / n["Total"]
    res = []
    for a in AREAS:
        s = j[j.area == a]
        c, p = s[s.central], s[~s.central]
        res.append({"area": a, "central_p40": c.p40.iloc[0] if len(c) else None,
                    "periferia_p40": (p.p40 * p.Total).sum() / p.Total.sum() if len(p) else None, "n_periferia": len(p)})
    r = pd.DataFrame(res)
    r.round(2).to_csv(OUT / "p10_desplazamientos_resumen.csv", index=False)
    mad = r.set_index("area").loc["Área de Madrid"]
    bcn = r.set_index("area").loc["Área de Barcelona"]
    fu = FU_ECEPOV_T
    U.hecho("P10-DESPL-40MIN-ESPANA", "Personas que dedican 40 minutos o más al día a ir al trabajo o al estudio, España", p40_nac, None, None, "% de quienes se desplazan",
            "2021", "España", fu, "hecho", "sin rango", "p10")
    U.hecho("P10-DESPL-40MIN-MADRID", "Personas que dedican 40 minutos o más al día a desplazarse, municipio de Madrid (min y max: municipios de más de 50.000 habitantes del área)",
            mad.central_p40, j[j.area == "Área de Madrid"].p40.min(), j[j.area == "Área de Madrid"].p40.max(), "% de quienes se desplazan", "2021",
            "Área urbana de Madrid", fu, "hecho", "referencias", "p10", f"periferia (más de 50.000 habitantes, ponderada): {mad.periferia_p40:.1f} %")
    U.hecho("P10-DESPL-40MIN-BARCELONA", "Personas que dedican 40 minutos o más al día a desplazarse, municipio de Barcelona (min y max: municipios de más de 50.000 habitantes del área)",
            bcn.central_p40, j[j.area == "Área de Barcelona"].p40.min(), j[j.area == "Área de Barcelona"].p40.max(), "% de quienes se desplazan", "2021",
            "Área urbana de Barcelona", fu, "hecho", "referencias", "p10", f"periferia (más de 50.000 habitantes, ponderada): {bcn.periferia_p40:.1f} %")
    gt = w.loc[["Guadalajara", "Toledo"]]
    U.hecho("P10-DESPL-40MIN-GUADALAJARA-TOLEDO", "Personas que dedican 40 minutos o más al día a desplazarse, municipios de Guadalajara y Toledo (min y max: cada uno)",
            (gt.p40 * gt.Total).sum() / gt.Total.sum(), gt.p40.min(), gt.p40.max(), "% de quienes se desplazan", "2021", "Guadalajara y Toledo (municipios)", fu,
            "hecho", "referencias", "p10", "ponderado por personas que se desplazan")
    otras = r[~r.area.isin(["Área de Madrid", "Área de Barcelona"])]
    U.hecho("P10-DESPL-40MIN-OTRAS-AREAS", "Personas que dedican 40 minutos o más al día a desplazarse, municipio central de otras siete grandes áreas (mediana; min y max)",
            otras.central_p40.median(), otras.central_p40.min(), otras.central_p40.max(), "% de quienes se desplazan", "2021",
            "Valencia, Sevilla, Málaga, Bilbao, Zaragoza, Murcia y Oviedo", fu, "hecho", "referencias", "p10")
    return r


# ------------------------------------------------------------------------------------------------ 5. segunda residencia y coste
def segunda_y_coste(parque_total: float) -> None:
    s = rd("segunda_residencia/ine_tpx56590.csv")
    s = s[(s["Tamaño del municipio"] == "Total") & (s["Tipo de hogar"] == "Total")].set_index("Disponen de segunda residencia").Total
    lug = rd("segunda_residencia/ine_tpx56607.csv")
    lug = lug[(lug.iloc[:, 0] == "Total Nacional") & (lug["Tipo de hogar"] == "Total")].set_index("Lugar de la segunda residencia").Total
    dias = rd("segunda_residencia/ine_tpx56611.csv")
    dias = dias[(dias.iloc[:, 0] == "Total Nacional") & (dias["Tipo de hogar"] == "Total")].set_index(dias.columns[2]).Total
    c = pd.read_csv(K / "censo_antiguedad" / "ine_tpx59516.csv", sep=";", dtype=str, encoding="utf-8-sig")
    c.columns = ["tipo", "anio", "Total"]
    no_pr = float(c[(c.tipo == "Vivienda no principal") & (c.anio == "Total")].Total.str.replace(".", "", regex=False).iloc[0])
    U.hecho("P10-SEGUNDA-RESIDENCIA-HOGARES", "Hogares residentes con segunda residencia (ECEPOV 2021)", s["Sí"], None, None, "hogares", "2021", "España", FU_ECEPOV_S,
            "hecho", "sin rango", "p10", f"{100 * s['Sí'] / s['Total']:.1f} % de los hogares; {100 * s['Sí'] / no_pr:.1f} % de las {no_pr:.0f} viviendas no principales del Censo 2021 (cota: un hogar puede tener más de una)")
    U.hecho("P10-SEGUNDA-RESIDENCIA-OTRA-CCAA", "Segundas residencias de hogares residentes situadas en otra comunidad autónoma, %", 100 * lug["En otra CCAA"] / lug["Total"],
            None, None, "% de los hogares con segunda residencia", "2021", "España", FU_ECEPOV_S, "hecho", "sin rango", "p10",
            f"en el extranjero: {100 * lug['En el extranjero'] / lug['Total']:.1f} %; en la misma provincia: {100 * (lug['En el mismo municipio que la primera residencia'] + lug['En otro municipio de la misma provincia']) / lug['Total']:.1f} %")
    U.hecho("P10-SEGUNDA-RESIDENCIA-60DIAS", "Hogares con segunda residencia que la usan 60 días o más al año, %", 100 * dias["60 o más días"] / dias["Total"], None, None,
            "% de los hogares con segunda residencia", "2021", "España", FU_ECEPOV_S, "hecho", "sin rango", "p10")
    U.hecho("P10-SEGUNDA-RESIDENCIA-SOBRE-NO-PRINCIPALES", "Segundas residencias de hogares residentes sobre las viviendas no principales del Censo 2021", 100 * s["Sí"] / no_pr,
            None, None, "%", "2021", "España", FU_ECEPOV_S + ["INE, Censo 2021 (tabla 59516)"], "hecho", "sin rango", "p10",
            "cota inferior: la encuesta cuenta hogares, no viviendas")
    # Escala del plan estatal: cuántas viviendas pagaría su parte de construcción si financiara el coste completo de construir (sin suelo)
    m2, m2_lo, m2_hi = (U.COSTE_EJECUCION[k] for k in ("central", "bajo", "alto"))   # el mismo coste de construcción que la página de precio y coste
    fondo = PEV_TOTAL * PEV_CONSTR / 5
    viv = fondo / (m2 * SUP_M2)
    U.hecho("P10-PEV-VIVIENDAS-ANIO", f"Viviendas al año que pagaría la parte de construcción y adquisición del Plan Estatal 2026-2030 si cubriera el coste completo de construir ({SUP_M2:.0f} m², sin suelo)",
            viv, fondo / (m2_hi * SUP_M2), fondo / (m2_lo * SUP_M2), "viviendas/año", "2026-2030", "España", FU_PEV + ["Coste de construcción por contrata de la regla precio-coste (UVE, IVE y APCE; juicio experto)"],
            "calibracion", "rango", "p10",
            f"{fondo / 1e6:.0f} millones de euros al año (40 % de 7.000 en 5 años, mínimo del plan); coste {m2:.0f} €/m² ({m2_lo:.0f}-{m2_hi:.0f}); con suelo o con ayudas parciales cambia el número; escala, no previsión")
    U.hecho("P10-PEV-COSTE-VIVIENDA", f"Coste de construcción de una vivienda de {SUP_M2:.0f} m² construidos, sin suelo", m2 * SUP_M2, m2_lo * SUP_M2, m2_hi * SUP_M2, "euros",
            "2024", "España", ["Coste de construcción por contrata de la regla precio-coste (UVE, IVE y APCE; juicio experto)"], "calibracion", "rango", "p10", "supuesto de superficie declarado")
    del parque_total


def suelo_palma() -> None:
    """Revisión del v15 (n.º 14): Palma, el caso extremo del suelo, con su id (antes se leía de p5_areas.csv en el informe)."""
    g = pd.read_csv(OUT / "p5_areas.csv").set_index("area").loc["Área de Palma De Mallorca"]
    fu = ["MIVAU, Sistema de Información Urbana (suelo en desarrollo)", "INE, proyección de hogares", "Catastro (solares)"]
    U.hecho("P10-SIU-PENDIENTES-PALMA", "Viviendas previstas pendientes en el suelo en desarrollo (SIU) por hogar nuevo proyectado 2026-2040, Área de Palma de Mallorca",
            g.siu_pendientes_sobre_hogares, None, None, "cociente", "SIU 2026; 2026-2040", "Área de Palma de Mallorca", fu, "juicio experto (calibración)", "sin rango", "p10",
            "Mismo cálculo que V19-P5-SIU-PENDIENTES-*; sin el atraso acumulado")
    U.hecho("P10-SIU-MAS-SOLARES-PALMA", "Viviendas pendientes en el SIU más solares del Catastro (una vivienda por solar) por hogar nuevo proyectado 2026-2040, Área de Palma de Mallorca",
            g.siu_pendientes_sobre_hogares + g.solares_por_hogar_nuevo, None, None, "cociente", "SIU 2026; Catastro; 2026-2040", "Área de Palma de Mallorca", fu,
            "juicio experto (calibración)", "sin rango", "p10", "Mismo cálculo que V19-P5-SIU-MAS-SOLARES-*")


def main() -> int:
    U.HECHOS.clear()
    t = mano_obra()
    a = antiguedad()
    r = desplazamientos()
    segunda_y_coste(a["total"])
    suelo_palma()
    nuevos = list(U.HECHOS)
    h = [x for x in json.loads((OUT / "hechos.json").read_text(encoding="utf-8")) if not x["id"].startswith("V19-P10-")]
    (OUT / "hechos.json").write_text(json.dumps(h + nuevos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    v = {x["id"]: x for x in nuevos}
    L = ["", '<a id="p10"></a>', "## P10. Capacidad de oferta: mano de obra, antigüedad del parque, desplazamientos y segunda residencia", "",
         "Descriptivo (C4), sin estimación, desde data/raw/v19/k39_20261206 (descargas oficiales del 2026-12-06, con manifiesto). "
         "Las reposiciones potenciales y la escala del plan estatal son calibraciones con supuestos declarados, no previsiones.", ""]
    L += [f"- {x['indicador']}: {U.fmt(x['valor'], 1)} {x['unidad']}" + (f" ({U.fmt(x['min'], 1)}-{U.fmt(x['max'], 1)})" if x["min"] is not None else "") for x in nuevos]
    L += ["", "Detalle: p10_mano_obra.csv, p10_parque_antiguedad.csv, p10_desplazamientos_areas.csv, p10_desplazamientos_resumen.csv."]
    inf = (OUT / "informe.md").read_text(encoding="utf-8")
    cuerpo, lim = (inf.split("\n## Límites", 1) + [""])[:2]
    cuerpo = cuerpo.split('\n<a id="p10"></a>')[0].rstrip("\n")
    (OUT / "informe.md").write_text(cuerpo + "\n".join(L) + "\n\n## Límites" + (lim if lim else "\n"), encoding="utf-8")
    print(f"V19 P10: {len(nuevos)} cifras; {len(t)} filas de mano de obra; {len(r)} áreas; vacantes {v['V19-P10-CONSTR-VACANTES']['valor']:.0f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
