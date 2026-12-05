"""V19 · Ampliación a posteriori: cuándo dejaría de ser construir la solución y concentración territorial del empleo y la demanda.

Preguntas del autor (2026-12-05):
  P1. ¿A partir de cuándo construir dejaría de ser la solución?
  P2. ¿Hay un problema de concentración del empleo (y de la demanda) en pocas zonas?
  P3. ¿Cuándo terminaría ese desequilibrio?

Todo es a posteriori, contable o descriptivo, capa C4: no estima efectos, no promueve capas y no usa lenguaje causal. Lee:
  - output/v5_1/T3/tablas/necesidad_provincial.csv (atraso A, reposición R, cartera K por provincia; publicado en v5.1);
  - output/v17/d3/deficit_provincial_concentracion.csv (déficit y altas 2021-2025 por provincia; publicado en V17);
  - data/raw/v5/ine_b1_t54562_proy_hogares.csv (INE, Proyección de Hogares 2026-2041, tabla 54562);
  - data/raw/ine_v2_epa_prov.csv (INE, EPA, ocupados por provincia, 2002T1-2026T2);
  - data/raw/mivau_valor_tasado_nacional_ccaa_prov.csv (MIVAU, valor tasado de la vivienda libre, €/m²).
Guarda de fuga v6 (check_v17, control 5): toda tabla provincial pasa por holdout.excluir_sellados_v6(); las 11 provincias
selladas (entre ellas Madrid) no se leen por debajo del nivel nacional. Los totales nacionales sí se usan.

Salidas: output/v19/ (CSV, hechos.json con ids V19-*, informe.md, resultado.json). Determinista; sin red; SEED=20261010.
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src"))
import holdout  # noqa: E402

OUT = RAIZ / "output" / "v19"
SEED = 20261010
HORIZONTE = 2041
ESCENARIOS = {"ritmo_actual": 1.0, "x1_5": 1.5, "x2": 2.0, "x2_5": 2.5, "x3": 3.0}
# Coste de reposición sin suelo (juicio experto, calibración; docs/v19/decisiones.md K3). Coste de ejecución de edificio
# plurifamiliar: APCE Cataluña 2025, 1.645 €/m² (techo del rango, zona cara); suelo del rango 1.100 €/m² (juicio experto:
# en torno a dos tercios del de Cataluña en provincias con salarios de la construcción más bajos). Se añaden honorarios,
# licencias y tributos (15 %) y margen del promotor (15 %), como en Glaeser y Gyourko (2018).
COSTE_EJECUCION = {"bajo": 1100.0, "central": 1375.0, "alto": 1645.0}
RECARGO = 1.15 * 1.15
UMBRAL_GG = 1.25   # Glaeser y Gyourko (2018): precio > 1,25 x coste mínimo de producción = oferta restringida
HECHOS: list[dict] = []


def kn(s: str) -> str:
    """Clave de nombre territorial (misma regla que src/v5/b1_run.py)."""
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = s.split("/")[0].split(",")[0]
    s = re.sub(r"\(.*?\)", "", s)
    return re.sub(r"[^a-z]", "", s)


def hecho(id_, indicador, valor, minimo, maximo, unidad, periodo, cobertura, fuentes, lectura, tipo_rango, ficha, nota=""):
    f = lambda x: None if x is None or (isinstance(x, float) and np.isnan(x)) else round(float(x), 4)
    if minimo is None or maximo is None:
        tipo_rango = "sin rango"
    HECHOS.append({"id": f"V19-{id_}", "indicador": indicador, "valor": f(valor), "min": f(minimo), "max": f(maximo), "unidad": unidad,
                   "periodo": periodo, "cobertura": cobertura, "fuentes": fuentes, "capa": "C4", "lectura_v17": lectura,
                   "fecha_dato": "2026-07-01", "ficha": f"output/v19/informe.md#{ficha}", "tipo_rango": tipo_rango,
                   "nota": "a posteriori (V19)" + (f"; {nota}" if nota else "")})


# =============================================================================== lecturas
def provincias() -> pd.DataFrame:
    """Necesidad v5.1 y déficit V17 por provincia, sin las selladas v6."""
    n = pd.read_csv(RAIZ / "output/v5_1/T3/tablas/necesidad_provincial.csv", dtype={"cod_prov": str})
    d = pd.read_csv(RAIZ / "output/v17/d3/deficit_provincial_concentracion.csv", dtype={"cod_prov": str})
    d = d[["cod_prov", "delta_hogares", "altas_libres", "altas_protegidas", "deficit_bajas0"]]
    p = n.merge(d, on="cod_prov", how="left")
    p = holdout.excluir_sellados_v6(p, "cod_prov", "provincia").copy()
    p["k"] = p.provincia.map(kn)
    p["produccion_anual"] = (p.altas_libres + p.altas_protegidas) / 5.0   # altas 2021-2025 (V17), media anual
    return p


def proyeccion_hogares(p: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    h = pd.read_csv(RAIZ / "data/raw/v5/ine_b1_t54562_proy_hogares.csv")
    h = h[h.nombre.str.endswith(". Total. ")].copy()
    h["k"] = h.nombre.str.replace(". Total. ", "", regex=False).map(kn)
    nac = h[h.k == "totalnacional"].drop_duplicates("anyo").set_index("anyo").valor.sort_index()
    h = h[h.k.isin(set(p.k))].drop_duplicates(["k", "anyo"])
    m = h.pivot(index="k", columns="anyo", values="valor")
    m = m.merge(p[["k", "cod_prov"]], left_index=True, right_on="k").set_index("cod_prov").drop(columns="k")
    m = holdout.excluir_sellados_v6(m.reset_index(), "cod_prov", "provincia").set_index("cod_prov")
    assert len(m) == len(p), "cruce de la proyección de hogares incompleto"
    return m, nac


def epa_anual() -> tuple[pd.DataFrame, pd.Series]:
    e = pd.read_csv(RAIZ / "data/raw/ine_v2_epa_prov.csv", dtype={"codigo": str})
    e = e[e.medida == "EPA_ocupados"].copy()
    e["anio"] = e.periodo.str[:4].astype(int)
    nac = e[e.nivel == "nacional"].groupby("anio").valor.agg(["mean", "count"])
    nac = nac[nac["count"] == 4]["mean"]
    pr = holdout.excluir_sellados_v6(e[e.nivel == "provincia"], "codigo", "provincia")
    g = pr.groupby(["codigo", "anio"]).valor.agg(["mean", "count"]).reset_index()
    g = g[g["count"] == 4].pivot(index="codigo", columns="anio", values="mean")
    return g, nac


ALIAS_PROV = {"lacoruna": "coruna", "cantabria": "cantabria", "cordaba": "cordoba", "valladodid": "valladolid", "alicante": "alicante",
              "castellon": "castellon", "araba": "araba", "valencia": "valencia"}


def valor_tasado_municipal(p: pd.DataFrame) -> pd.DataFrame:
    """Valor tasado 2025 (media de los cuatro trimestres) de los municipios de más de 25.000 habitantes de provincias no selladas."""
    m = pd.read_csv(RAIZ / "data/raw/mivau_valor_tasado_municipios.csv")
    m = m[m.periodo.str.startswith("2025")].copy()
    m["k"] = m.provincia.map(kn).replace(ALIAS_PROV)
    m = m.merge(p[["k", "cod_prov"]], on="k")
    m = holdout.excluir_sellados_v6(m, "cod_prov", "provincia")
    g = m.groupby(["cod_prov", "territorio"]).valor.agg(["mean", "count"]).reset_index()
    g = g[g["count"] == 4].rename(columns={"mean": "valor_tasado_2025", "territorio": "municipio"}).drop(columns="count")
    for s_, c in COSTE_EJECUCION.items():
        g[f"q_{s_}"] = g.valor_tasado_2025 / (c * RECARGO)
    return g


def valor_tasado(p: pd.DataFrame) -> tuple[pd.Series, float]:
    v = pd.read_csv(RAIZ / "data/raw/mivau_valor_tasado_nacional_ccaa_prov.csv")
    v = v[v.periodo.str.startswith("2025")]
    nac = v[v.nivel == "nacional"].valor.mean()
    v = v[v.nivel.isin(["provincia", "ccaa"])].copy()   # las comunidades uniprovinciales (Cantabria) solo figuran como CCAA
    v["k"] = v.territorio.map(kn)
    v = v.merge(p[["k", "cod_prov"]], on="k")
    v = v[(v.nivel == "provincia") | ~v.cod_prov.isin(v.loc[v.nivel == "provincia", "cod_prov"])]
    v = holdout.excluir_sellados_v6(v, "cod_prov", "provincia")
    g = v.groupby("cod_prov").valor.agg(["mean", "count"])
    return g[g["count"] == 4]["mean"], nac


# =============================================================================== P1 · calendario del cierre
def calendario(G0: float, dH: pd.Series, reposicion_anual: float, produccion: float) -> tuple[int | None, pd.Series]:
    """Brecha de stock G_t = G_{t-1} + ΔH_t + R − Q. Devuelve el primer año con G_t ≤ 0 (None si no se cierra en el horizonte)."""
    g, tray = G0, {}
    for anio, dh in dH.items():
        g = g + dh + reposicion_anual - produccion
        tray[anio] = g
        if g <= 0:
            return anio, pd.Series(tray)
    return None, pd.Series(tray)


def incrementos(m: pd.DataFrame | pd.Series) -> pd.DataFrame | pd.Series:
    """ΔH del año t = hogares a 1-1-(t+1) menos a 1-1-t, para t = 2026..2040 (15 años hasta 2041)."""
    x = m.diff(axis=1) if isinstance(m, pd.DataFrame) else m.diff()
    x = x.iloc[:, 1:] if isinstance(m, pd.DataFrame) else x.iloc[1:]
    if isinstance(x, pd.DataFrame):
        x.columns = [c - 1 for c in x.columns]
    else:
        x.index = [i - 1 for i in x.index]
    return x


def p1(p: pd.DataFrame, proy: pd.DataFrame, nac_h: pd.Series, vt: pd.Series, vt_nac: float) -> dict:
    dH = incrementos(proy)
    dHn = incrementos(nac_h)
    # Nacional (52 provincias; totales nacionales): atraso A y reposición R de v5.1, producción 2024-2025 de V17 (83.700)
    nn = pd.read_csv(RAIZ / "output/v5_1/T3/tablas/necesidad_nacional.csv")
    filas_nac = []
    esc = pd.read_csv(RAIZ / "output/v17/d3/escenarios_produccion_5_10_anios.csv")
    q_actual = float(esc.produccion_actual_2024_2025.iloc[0])
    A = {s: float(nn.loc[nn.componente == "A", s].iloc[0]) for s in ("min", "central", "max")}
    R = float(nn.loc[nn.componente == "R", "central"].iloc[0]) / 10.0
    for nombre, mult in ESCENARIOS.items():
        for s in ("min", "central", "max"):
            anio, tray = calendario(A[s], dHn, R, q_actual * mult)
            filas_nac.append({"escenario": nombre, "produccion_anual": q_actual * mult, "atraso": s, "atraso_inicial": A[s],
                              "anio_cierre": anio, "brecha_2041": float(tray.iloc[-1]) if anio is None else 0.0})
    M = float(nn.loc[nn.componente == "M", "central"].iloc[0])   # vacías movilizables en zonas con presión (v5.1, central)
    for nombre, mult in ESCENARIOS.items():
        anio, tray = calendario(A["central"] - M, dHn, R, q_actual * mult)
        filas_nac.append({"escenario": nombre, "produccion_anual": q_actual * mult, "atraso": "central_menos_vacias", "atraso_inicial": A["central"] - M,
                          "anio_cierre": anio, "brecha_2041": float(tray.iloc[-1]) if anio is None else 0.0})
    nac = pd.DataFrame(filas_nac)
    nac.to_csv(OUT / "p1_calendario_nacional.csv", index=False)
    # Producción que cerraría el atraso central a 2031, 2036 y 2041 (constante)
    prod_cierre = {}
    for meta in (2030, 2035, 2040):
        anios = [a for a in dHn.index if a <= meta]
        prod_cierre[meta + 1] = (A["central"] + dHn.loc[anios].sum() + R * len(anios)) / len(anios)
    # Hogares nuevos por quinquenio (INE)
    quinq = {f"{a}-{a + 4}": float(dHn.loc[a:a + 4].sum()) for a in (2026, 2031, 2036)}
    anio_flujo_bajo_actual = next((a for a, v in dHn.items() if v + R < q_actual), None)
    # Provincias
    filas = []
    for r in p.itertuples():
        dh = dH.loc[r.cod_prov]
        base = {"cod_prov": r.cod_prov, "provincia": r.provincia, "atraso_central": r.A_central, "deficit_2021_2025": r.deficit_bajas0,
                "produccion_anual_2021_2025": r.produccion_anual, "hogares_nuevos_2026_2030": dh.loc[2026:2030].sum(),
                "hogares_nuevos_2036_2040": dh.loc[2036:2040].sum(), "reposicion_anual": r.R_central / 10.0}
        for nombre, mult in ESCENARIOS.items():
            anio, tray = calendario(r.A_central, dh, r.R_central / 10.0, r.produccion_anual * mult)
            base[f"cierre_{nombre}"] = anio if anio is not None else (np.nan if tray.iloc[-1] > 0 else 2026)
            if r.A_central <= 0:
                base[f"cierre_{nombre}"] = 2025
        base["flujo_cubierto_hoy"] = r.produccion_anual >= dh.loc[2026:2030].mean() + r.R_central / 10.0
        base["valor_tasado_2025"] = vt.get(r.cod_prov, np.nan)
        filas.append(base)
    t = pd.DataFrame(filas)
    for s, c in COSTE_EJECUCION.items():
        t[f"q_{s}"] = t.valor_tasado_2025 / (c * RECARGO)
    t["situacion"] = np.select([t.q_central.isna(), t.q_bajo < 1.0, t.q_alto < 1.0, t.q_central >= UMBRAL_GG],
                               ["sin dato de valor tasado", "por debajo del coste con cualquier supuesto",
                                "en la franja del coste", "más de 1,25 veces el coste central"], "entre el coste y 1,25 veces el coste")
    t.to_csv(OUT / "p1_umbral_provincial.csv", index=False)
    return {"nac": nac, "prod_cierre": prod_cierre, "quinq": quinq, "R": R, "q_actual": q_actual, "A": A, "dHn": dHn,
            "anio_flujo_bajo_actual": anio_flujo_bajo_actual, "prov": t, "vt_nac": vt_nac}


# =============================================================================== P2 · concentración del empleo y la demanda
def p2(p: pd.DataFrame, epa: pd.DataFrame, epa_nac: pd.Series, proy: pd.DataFrame) -> dict:
    anios = [a for a in epa.columns if a >= 2002]
    sh = epa[anios].div(epa_nac[anios], axis=1) * 100    # cuota sobre el empleo nacional (52 provincias)
    top5 = epa[2014].nlargest(5).index                     # las cinco provincias no selladas con más empleo en 2014
    nombres = p.set_index("cod_prov").provincia
    cuota_top5 = sh.loc[top5].sum()
    # Crecimiento del empleo por periodo y su concentración
    def cuota_crec(a0, a1):
        d = epa[a1] - epa[a0]
        dn = epa_nac[a1] - epa_nac[a0]
        return d, dn
    periodos = {"2002-2007": (2002, 2007), "2014-2019": (2014, 2019), "2019-2025": (2019, 2025), "2014-2025": (2014, 2025)}
    filas = []
    for nombre, (a0, a1) in periodos.items():
        d, dn = cuota_crec(a0, a1)
        filas.append({"periodo": nombre, "crec_nacional_miles": dn, "crec_41_miles": d.sum(), "crec_top5_miles": d.loc[top5].sum(),
                      "cuota_top5_del_crec_nacional": 100 * d.loc[top5].sum() / dn, "cuota_top5_del_empleo_inicial": sh.loc[top5, a0].sum()})
    conc = pd.DataFrame(filas)
    conc.to_csv(OUT / "p2_concentracion_crecimiento_empleo.csv", index=False)
    # Desajuste territorial entre el empleo nuevo y la vivienda nueva (índice de disimilitud de Duncan, 41 provincias)
    p2t = p.set_index("cod_prov")
    d_emp = (epa[2025] - epa[2021]).clip(lower=0)
    prod = p2t.altas_libres + p2t.altas_protegidas
    hog = p2t.delta_hogares.clip(lower=0)
    comun = d_emp.index.intersection(prod.index)
    sdis = lambda a, b: 50 * (a.loc[comun] / a.loc[comun].sum() - b.loc[comun] / b.loc[comun].sum()).abs().sum()
    disim = {"empleo_vs_vivienda": sdis(d_emp, prod), "hogares_vs_vivienda": sdis(hog, prod), "empleo_vs_hogares": sdis(d_emp, hog)}
    # Empleos creados por vivienda terminada 2021-2025, por provincia
    ratio = ((epa[2025] - epa[2021]) * 1000 / prod).rename("empleos_por_vivienda_2021_2025")
    # Convergencia beta: crecimiento anual del empleo 2014-2025 sobre el tamaño inicial (log), MCO con errores HC3
    g = (np.log(epa[2025]) - np.log(epa[2014])) / 11 * 100
    X = sm.add_constant(np.log(epa[2014]))
    ols = sm.OLS(g, X).fit(cov_type="HC3")
    b, ci = ols.params.iloc[1], ols.conf_int().iloc[1].tolist()
    # Mismo contraste en 2002-2007 (comparación)
    g0 = (np.log(epa[2007]) - np.log(epa[2002])) / 5 * 100
    ols0 = sm.OLS(g0, sm.add_constant(np.log(epa[2002]))).fit(cov_type="HC3")
    # Sigma: dispersión del log del empleo (41 provincias)
    sigma = np.log(epa[anios]).std()
    # Tendencia de la cuota top-5, 2014-2025: pendiente en puntos por año
    yrs = np.arange(2014, 2026)
    pend = np.polyfit(yrs, cuota_top5.loc[2014:2025].values, 1)[0]
    # Demanda proyectada: cuota de los hogares nuevos 2026-2041 en las provincias que concentran el déficit (top-5 del déficit)
    dH = incrementos(proy)
    top5_def = p.nlargest(5, "deficit_bajas0").cod_prov.tolist()
    cuota_def = {per: 100 * dH.loc[top5_def, a0:a1].sum().sum() / dH.loc[:, a0:a1].clip(lower=0).sum().sum()
                 for per, (a0, a1) in {"2026-2030": (2026, 2030), "2031-2035": (2031, 2035), "2036-2040": (2036, 2040)}.items()}
    cuota_def_actual = 100 * p.set_index("cod_prov").loc[top5_def, "delta_hogares"].sum() / p.delta_hogares.clip(lower=0).sum()
    tab = pd.DataFrame({"provincia": nombres, "ocupados_2014": epa[2014], "ocupados_2025": epa[2025],
                        "crec_anual_2014_2025_pct": g, "cuota_empleo_2025_pct": sh[2025]}).join(ratio)
    tab.to_csv(OUT / "p2_empleo_provincial.csv", index_label="codigo")
    pd.DataFrame({"cuota_top5_pct": cuota_top5, "sigma_log_empleo": sigma}).to_csv(OUT / "p2_serie_concentracion.csv")
    return {"top5": [nombres[c] for c in top5], "cuota_top5": cuota_top5, "conc": conc, "disim": disim, "beta": b, "beta_ci": ci,
            "beta_p": ols.pvalues.iloc[1], "beta0": ols0.params.iloc[1], "beta0_ci": ols0.conf_int().iloc[1].tolist(), "sigma": sigma,
            "pend_top5": pend, "cuota_def": cuota_def, "cuota_def_actual": cuota_def_actual,
            "top5_def": [nombres[c] for c in top5_def], "ratio": ratio, "n": len(epa)}


# =============================================================================== hechos e informe
def construir_hechos(r1: dict, r2: dict) -> None:
    fu_p = ["INE Proyección de Hogares 2026-2041 (tabla 54562)", "v5.1 T3 (atraso y reposición)", "V17 D3 (producción 2024-2025)"]
    nac = r1["nac"]
    for esc in ESCENARIOS:
        x = nac[nac.escenario == esc].set_index("atraso")
        hecho(f"P1-BRECHA-2041-{esc.upper().replace('_', '-')}", f"Brecha de vivienda que quedaría a 1-1-2041 (España) produciendo {ESCENARIOS[esc]:g} veces lo actual (0 = cerrada antes)",
              x.loc["central", "brecha_2041"], x.loc["min", "brecha_2041"], x.loc["max", "brecha_2041"], "viviendas", "2026-2041", "España (52 provincias)", fu_p,
              "juicio experto (calibración)", "rango", "p1", f"producción constante {fmt(x.loc['central', 'produccion_anual'])} viviendas/año; min-max: atraso mínimo y máximo de v5.1")
    x = nac[nac.escenario == "x3"].set_index("atraso")
    hecho("P1-CIERRE-X3", "Año en que se cerraría la brecha de vivienda (España) produciendo tres veces lo actual", x.loc["central", "anio_cierre"],
          x.loc["min", "anio_cierre"], x.loc["max", "anio_cierre"], "año natural", "2026-2041", "España (52 provincias)", fu_p, "juicio experto (calibración)", "rango", "p1",
          "min-max: atraso mínimo y máximo de v5.1")
    for esc in ("x2_5", "x3"):
        y = nac[(nac.escenario == esc) & (nac.atraso == "central_menos_vacias")].iloc[0]
        hecho(f"P1-CIERRE-{esc.upper().replace('_', '-')}-VACIAS", f"Año de cierre produciendo {ESCENARIOS[esc]:g} veces lo actual si además se movilizan las vacías en zonas con presión (v5.1, central)",
              y.anio_cierre, None, None, "año natural", "2026-2041", "España (52 provincias)", fu_p + ["v5.1 T3 (vacías movilizables M)"], "juicio experto (calibración)", "sin rango", "p1")
    hecho("P1-ANIO-FLUJO-BAJO-ACTUAL", "Primer año en que los hogares nuevos proyectados más la reposición quedan por debajo de la producción actual (España)",
          r1["anio_flujo_bajo_actual"], None, None, "año natural", "2026-2041", "España", fu_p, "juicio experto (calibración)", "sin rango", "p1")
    hecho("P1-HOGARES-2026-2030", "Hogares nuevos proyectados por el INE, 2026-2030", r1["quinq"]["2026-2030"], None, None, "hogares", "2026-2030", "España",
          ["INE Proyección de Hogares 2026-2041 (tabla 54562)"], "OF", "sin rango", "p1")
    hecho("P1-HOGARES-2036-2040", "Hogares nuevos proyectados por el INE, 2036-2040", r1["quinq"]["2036-2040"], None, None, "hogares", "2036-2040", "España",
          ["INE Proyección de Hogares 2026-2041 (tabla 54562)"], "OF", "sin rango", "p1")
    for meta, q in r1["prod_cierre"].items():
        hecho(f"P1-PROD-CIERRE-{meta}", f"Producción anual constante que cerraría la brecha central a 1 de enero de {meta}", q, None, None, "viviendas/año",
              f"2026-{meta - 1}", "España", fu_p, "juicio experto (calibración)", "sin rango", "p1")
    t = r1["prov"]
    n = len(t)
    hecho("P1-PROV-FLUJO-NO-CUBIERTO", "Provincias no selladas cuya producción 2021-2025 no cubre ni los hogares nuevos de 2026-2030 más la reposición",
          int((~t.flujo_cubierto_hoy).sum()), None, None, "provincias", "2026-2030", f"{n} provincias no selladas", fu_p, "cota", "sin rango", "p1")
    hecho("P1-PROV-SIN-CIERRE-ACTUAL", "Provincias no selladas con atraso que no lo cierran antes de 2041 al ritmo de producción actual",
          int(t.cierre_ritmo_actual.isna().sum()), None, None, "provincias", "2026-2041", f"{n} provincias no selladas", fu_p, "juicio experto (calibración)", "sin rango", "p1")
    hecho("P1-PROV-SIN-CIERRE-X2", "Provincias no selladas que no cierran el atraso antes de 2041 produciendo el doble",
          int(t.cierre_x2.isna().sum()), None, None, "provincias", "2026-2041", f"{n} provincias no selladas", fu_p, "juicio experto (calibración)", "sin rango", "p1")
    fu_q = ["MIVAU valor tasado de la vivienda libre 2025", "APCE (2026), costes de construcción 2025 (Cataluña)", "Glaeser y Gyourko (2018)"]
    hecho("P1-PROV-Q-BAJO-COSTE", "Provincias no selladas con valor tasado 2025 por debajo del coste de reposición sin suelo (coste central)",
          int((t.q_central < 1).sum()), int((t.q_bajo < 1).sum()), int((t.q_alto < 1).sum()), "provincias", "2025", f"{t.q_central.notna().sum()} provincias no selladas con dato",
          fu_q, "juicio experto (calibración)", "rango", "p1", "min: coste bajo (1.100 €/m²); max: coste alto (1.645 €/m²)")
    hecho("P1-PROV-Q-SOBRE-GG", "Provincias no selladas con valor tasado 2025 por encima de 1,25 veces el coste de reposición sin suelo (coste central)",
          int((t.q_central >= UMBRAL_GG).sum()), int((t.q_alto >= UMBRAL_GG).sum()), int((t.q_bajo >= UMBRAL_GG).sum()), "provincias", "2025",
          f"{t.q_central.notna().sum()} provincias no selladas con dato", fu_q, "juicio experto (calibración)", "rango", "p1",
          "min: coste alto; max: coste bajo")
    mu = r1["mun"]
    hecho("P1-MUN-Q-SOBRE-COSTE", "Municipios de más de 25.000 habitantes (provincias no selladas) con valor tasado 2025 por encima del coste de reposición sin suelo (coste central)",
          int((mu.q_central >= 1).sum()), int((mu.q_alto >= 1).sum()), int((mu.q_bajo >= 1).sum()), "municipios", "2025",
          f"{len(mu)} municipios de más de 25.000 habitantes con dato en provincias no selladas", ["MIVAU valor tasado, municipios de más de 25.000 habitantes"] + fu_q[1:],
          "juicio experto (calibración)", "rango", "p1", "min: coste alto; max: coste bajo")
    hecho("P1-Q-NACIONAL", "Valor tasado nacional 2025 sobre el coste de reposición sin suelo", r1["vt_nac"] / (COSTE_EJECUCION["central"] * RECARGO),
          r1["vt_nac"] / (COSTE_EJECUCION["alto"] * RECARGO), r1["vt_nac"] / (COSTE_EJECUCION["bajo"] * RECARGO), "cociente", "2025", "España", fu_q,
          "juicio experto (calibración)", "rango", "p1")
    fu_e = ["INE EPA, ocupados por provincia (medias anuales)"]
    conc = r2["conc"].set_index("periodo")
    for per in ("2002-2007", "2014-2019", "2019-2025"):
        hecho(f"P2-CUOTA-TOP5-CREC-{per}", f"Cuota del aumento del empleo nacional que corresponde a las cinco provincias no selladas con más empleo, {per}",
              conc.loc[per, "cuota_top5_del_crec_nacional"], None, None, "%", per, "España; cinco provincias no selladas", fu_e, "hecho", "sin rango", "p2",
              f"cuota de esas provincias en el empleo al inicio: {conc.loc[per, 'cuota_top5_del_empleo_inicial']:.1f} %".replace(".", ","))
    ct = r2["cuota_top5"]
    hecho("P2-CUOTA-TOP5-EMPLEO", "Cuota del empleo nacional de las cinco provincias no selladas con más empleo", ct.loc[2025], ct.loc[2014], ct.loc[2007],
          "%", "2025 (min = 2014; max = 2007)", "España; cinco provincias no selladas", fu_e, "hecho", "referencias", "p2")
    hecho("P2-BETA-2014-2025", "Pendiente del crecimiento anual del empleo provincial sobre el log del empleo inicial, 2014-2025 (positiva = las grandes crecen más)",
          r2["beta"], r2["beta_ci"][0], r2["beta_ci"][1], "pp de crecimiento anual por log", "2014-2025", f"{r2['n']} provincias no selladas", fu_e,
          "asociación", "rango", "p2", "MCO, errores HC3, IC95")
    hecho("P2-BETA-2002-2007", "La misma pendiente en 2002-2007", r2["beta0"], r2["beta0_ci"][0], r2["beta0_ci"][1], "pp de crecimiento anual por log",
          "2002-2007", f"{r2['n']} provincias no selladas", fu_e, "asociación", "rango", "p2", "MCO, errores HC3, IC95")
    d = r2["disim"]
    hecho("P2-DISIMILITUD-EMPLEO-VIVIENDA", "Índice de disimilitud entre el reparto provincial del empleo nuevo y el de la vivienda nueva, 2021-2025",
          d["empleo_vs_vivienda"], None, None, "% (parte que habría que reubicar)", "2021-2025", f"{r2['n']} provincias no selladas",
          fu_e + ["V17 D3 (altas 2021-2025)"], "hecho", "sin rango", "p2")
    hecho("P2-DISIMILITUD-HOGARES-VIVIENDA", "Índice de disimilitud entre el reparto provincial de los hogares nuevos y el de la vivienda nueva, 2021-2025",
          d["hogares_vs_vivienda"], None, None, "% (parte que habría que reubicar)", "2021-2025", f"{r2['n']} provincias no selladas",
          ["V17 D3 (hogares y altas 2021-2025)"], "hecho", "sin rango", "p2")
    cd = r2["cuota_def"]
    hecho("P2-CUOTA-HOGARES-TOP5-DEFICIT", "Cuota de los hogares nuevos proyectados en las cinco provincias no selladas con más déficit",
          cd["2026-2030"], cd["2036-2040"], r2["cuota_def_actual"], "%", "2026-2030 (min = 2036-2040; max = observado 2021-2025)",
          "41 provincias no selladas", ["INE Proyección de Hogares 2026-2041 (tabla 54562)", "V17 D3"], "juicio experto (calibración)", "referencias", "p2")


def anio(x) -> str:
    return "después de 2041" if x is None or pd.isna(x) else str(int(x))


def fmt(x, d=0):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "—"
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def informe(r1: dict, r2: dict) -> None:
    L = ["# V19 · Cuándo deja de ser construir la solución y concentración territorial (a posteriori, C4)", "",
         "Análisis a posteriori, contable y descriptivo, hecho después de ver los datos del proyecto. Capa C4. No estima efectos ni usa lenguaje causal. "
         "Las 11 provincias selladas en v6 (entre ellas Madrid) no se leen por debajo del nivel nacional (holdout.excluir_sellados_v6).", "",
         '<a id="p1"></a>', "## P1. ¿Cuándo dejaría de ser construir la solución?", "",
         "**Criterio de cantidad.** La brecha de stock se cierra cuando la producción acumulada iguala el atraso inicial (déficit 2021-2025 y emancipación "
         "retrasada; v5.1) más los hogares nuevos que proyecta el INE y la reposición. Desde ese año basta con construir al ritmo de la formación de "
         "hogares; producir más ya no reduce la brecha, añade viviendas vacías.", "",
         "| Escenario (producción constante) | Viviendas/año | Año de cierre (atraso central) | Con atraso mínimo | Con atraso máximo | Atraso central menos vacías movilizables |",
         "|---|---|---|---|---|---|"]
    nac = r1["nac"]
    for esc, mult in ESCENARIOS.items():
        x = nac[nac.escenario == esc].set_index("atraso")
        a = lambda s: anio(x.loc[s, "anio_cierre"])
        L.append(f"| {fmt(mult, 1)} veces la actual | {fmt(x.loc['central', 'produccion_anual'])} | {a('central')} | {a('min')} | {a('max')} | {a('central_menos_vacias')} |")
    L += ["", f"Hogares nuevos proyectados por el INE: {fmt(r1['quinq']['2026-2030'])} en 2026-2030, {fmt(r1['quinq']['2031-2035'])} en 2031-2035 "
          f"y {fmt(r1['quinq']['2036-2040'])} en 2036-2040. Reposición anual (v5.1, central): {fmt(r1['R'])}. Producción actual (2024-2025): {fmt(r1['q_actual'])}.",
          "Producción anual constante que cierra la brecha central: " + "; ".join(f"a 1-1-{m}, {fmt(q)}" for m, q in r1["prod_cierre"].items()) + ".",
          "", "**Criterio de precio.** Construir solo ayuda donde el precio supera el coste de producir (Glaeser y Gyourko, 2018). Donde el precio está por "
          "debajo del coste de reposición sin suelo, no es rentable construir y la dificultad de acceso no procede de la escasez física. Coste: ejecución "
          "1.100-1.645 €/m² (central 1.375; techo: APCE Cataluña 2025), más 15 % de honorarios, licencias y tributos y 15 % de margen. Es una calibración "
          "(juicio experto): el valor tasado es de vivienda libre nueva y usada, y la obra nueva se tasa más alta.", "",
          "| Provincia | Atraso central | Producción/año 2021-2025 | Hogares nuevos 2026-2030 | Cierre al ritmo actual | Cierre x2 | Valor tasado 2025 (€/m²) | Precio/coste (central) | Situación |",
          "|---|---|---|---|---|---|---|---|---|"]
    t = r1["prov"].sort_values("atraso_central", ascending=False)
    for r in t.itertuples():
        c = lambda v: "ya cerrado" if v == 2025 else anio(v)
        L.append(f"| {r.provincia} | {fmt(r.atraso_central)} | {fmt(r.produccion_anual_2021_2025)} | {fmt(r.hogares_nuevos_2026_2030)} | {c(r.cierre_ritmo_actual)} | "
                 f"{c(r.cierre_x2)} | {fmt(r.valor_tasado_2025)} | {fmt(r.q_central, 2)} | {r.situacion} |")
    mu = r1["mun"]
    L += ["", f"Municipios de más de 25.000 habitantes de provincias no selladas con dato: {len(mu)}. Con valor tasado 2025 por encima del coste central: "
          f"{int((mu.q_central >= 1).sum())} (de {int((mu.q_alto >= 1).sum())} con el coste alto a {int((mu.q_bajo >= 1).sum())} con el bajo); por encima de 1,25 veces: "
          f"{int((mu.q_central >= UMBRAL_GG).sum())}. Detalle en p1_umbral_municipal.csv.",
          f"Año desde el que los hogares nuevos más la reposición quedan por debajo de la producción actual (España): {anio(r1['anio_flujo_bajo_actual'])}."]
    L += ["", '<a id="p2"></a>', "## P2. ¿Hay concentración del empleo y de la demanda?", "",
          f"Cinco provincias no selladas con más empleo en 2014: {', '.join(r2['top5'])}. Madrid está sellada y no entra en estas cuentas.", "",
          "| Periodo | Aumento del empleo nacional (miles) | De ello, en las cinco (miles) | Cuota del aumento (%) | Cuota en el empleo al inicio (%) |", "|---|---|---|---|---|"]
    for r in r2["conc"].itertuples():
        L.append(f"| {r.periodo} | {fmt(r.crec_nacional_miles, 1)} | {fmt(r.crec_top5_miles, 1)} | {fmt(r.cuota_top5_del_crec_nacional, 1)} | {fmt(r.cuota_top5_del_empleo_inicial, 1)} |")
    ct = r2["cuota_top5"]
    L += ["", f"Cuota de esas cinco en el empleo nacional: {fmt(ct.loc[2007], 1)} % en 2007, {fmt(ct.loc[2014], 1)} % en 2014 y {fmt(ct.loc[2025], 1)} % en 2025 "
          f"(tendencia 2014-2025: {fmt(r2['pend_top5'], 3)} puntos por año).",
          f"Convergencia beta (crecimiento anual del empleo sobre el log del empleo inicial, MCO con HC3): 2014-2025, {fmt(r2['beta'], 3)} "
          f"(IC95 {fmt(r2['beta_ci'][0], 3)} a {fmt(r2['beta_ci'][1], 3)}; p = {fmt(r2['beta_p'], 3)}); 2002-2007, {fmt(r2['beta0'], 3)} "
          f"(IC95 {fmt(r2['beta0_ci'][0], 3)} a {fmt(r2['beta0_ci'][1], 3)}). Una pendiente positiva indica que las provincias con más empleo crecen más (divergencia). Es una asociación.",
          f"Índice de disimilitud 2021-2025 (parte del total que habría que reubicar para igualar los repartos): empleo nuevo frente a vivienda nueva, "
          f"{fmt(r2['disim']['empleo_vs_vivienda'], 1)} %; hogares nuevos frente a vivienda nueva, {fmt(r2['disim']['hogares_vs_vivienda'], 1)} %; "
          f"empleo nuevo frente a hogares nuevos, {fmt(r2['disim']['empleo_vs_hogares'], 1)} %.", "",
          '<a id="p3"></a>', "## P3. ¿Cuándo terminaría el desequilibrio?", "",
          f"Cinco provincias no selladas con más déficit 2021-2025: {', '.join(r2['top5_def'])}. Su cuota en los hogares nuevos fue del "
          f"{fmt(r2['cuota_def_actual'], 1)} % en 2021-2025; el INE la proyecta en " +
          ", ".join(f"{fmt(v, 1)} % en {k}" for k, v in r2["cuota_def"].items()) + ". La proyección del INE prolonga las tendencias migratorias recientes: "
          "no es una predicción de lo que ocurrirá si cambian el empleo, los precios o las políticas.", "",
          "Lectura: el desequilibrio de cantidad no termina solo. Termina cuando la producción supera la formación de hogares donde se forman; "
          "el calendario de la tabla de P1 lo fecha en cada escenario. La concentración del empleo no muestra en estos datos una tendencia propia a corregirse.", "",
          "## Límites", "",
          "- Madrid y las otras diez provincias selladas no se leen; las cifras provinciales cubren 41 provincias. Los totales nacionales sí las incluyen.",
          "- La proyección del INE no reacciona a los precios ni a la vivienda disponible; el calendario es contable y supone producción constante.",
          "- El coste de reposición es una calibración con una fuente sectorial (APCE) y un supuesto para el resto; el valor tasado mezcla obra nueva y usada.",
          "- Nada de este informe es una estimación de un efecto. Capa C4."]
    (OUT / "informe.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main() -> int:
    np.random.seed(SEED)
    OUT.mkdir(parents=True, exist_ok=True)
    p = provincias()
    proy, nac_h = proyeccion_hogares(p)
    epa, epa_nac = epa_anual()
    vt, vt_nac = valor_tasado(p)
    r1 = p1(p, proy, nac_h, vt, vt_nac)
    r1["mun"] = valor_tasado_municipal(p)
    r1["mun"].to_csv(OUT / "p1_umbral_municipal.csv", index=False)
    r2 = p2(p, epa, epa_nac, proy)
    construir_hechos(r1, r2)
    (OUT / "hechos.json").write_text(json.dumps(HECHOS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    informe(r1, r2)
    res = {"rama": "V19", "pregunta": "¿Cuándo deja de ser construir la solución? ¿Hay concentración del empleo y la demanda y cuándo terminaría?",
           "capa": "C4", "datos": ["INE 54562", "INE EPA provincial", "MIVAU valor tasado", "v5.1 T3", "V17 D3"], "N": len(p),
           "metodo": "calendario contable de la brecha de stock; cociente precio/coste (Glaeser-Gyourko); cuotas, disimilitud y convergencia beta",
           "estimacion": {"beta_2014_2025": r2["beta"]}, "ic95": r2["beta_ci"], "p_ajustado": None, "nivel_evidencia": "DESCRIPTIVO (a posteriori)",
           "diagnosticos": {"provincias_selladas_excluidas": sorted(holdout.provincias_selladas_v6())}, "fuera_muestra": None,
           "notas": "a posteriori; capa C4; sin lenguaje causal"}
    (OUT / "resultado.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float) + "\n", encoding="utf-8")
    print(f"V19: {len(HECHOS)} cifras -> {OUT.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
