"""V19 · Ampliación a posteriori: cuándo dejaría de ser construir la solución, concentración territorial del empleo y la demanda
y límite del suelo.

Preguntas del autor (2026-12-05):
  P1. ¿A partir de cuándo construir dejaría de ser la solución?
  P2. ¿Hay un problema de concentración del empleo (y de la demanda) en pocas zonas?
  P3. ¿Cuándo terminaría ese desequilibrio?
  P4. ¿Hay un límite en el que se agota el suelo? (segunda orden del autor, mismo día)

Revisión V19.1 (2026-12-05, tras el panel crítico de docs/v19/critica/; docs/v19/decisiones.md K7-K14):
  - topes de sellado de V18 (EPA y valor tasado hasta 2024; municipios de los bloques de V15 y V16 fuera, cruzados por código INE);
  - coste mínimo de producción de Glaeser y Gyourko (suelo y margen incluidos) y sus bandas 0,75 / 1,25;
  - rampa de producción y rejilla de incertidumbre (hogares, reposición, atraso);
  - «convergencia beta» pasa a contraste de Gibrat (crecimiento según el tamaño), con varias ventanas y versión ponderada;
  - P4: solares del Catastro y precio del suelo frente al valor tasado.

Todo es a posteriori, contable o descriptivo, capa C4: no estima efectos, no promueve capas y no usa lenguaje causal. Lee:
  - output/v5_1/T3/tablas/necesidad_provincial.csv y necesidad_nacional.csv (atraso A, reposición R, vacías M; v5.1);
  - output/v17/d3/deficit_provincial_concentracion.csv y escenarios_produccion_5_10_anios.csv (V17);
  - data/raw/v5/ine_b1_t54562_proy_hogares.csv (INE, Proyección de Hogares 2026-2041, tabla 54562);
  - data/raw/ine_v2_epa_prov.csv (INE, EPA, ocupados por provincia);
  - data/raw/mivau_valor_tasado_nacional_ccaa_prov.csv y mivau_valor_tasado_municipios.csv (MIVAU, valor tasado de la vivienda libre);
  - data/raw/v4/catastro_solares_municipios.csv.gz (Catastro, solares por municipio) y data/raw/mivau_v2_suelo.csv (MIVAU, suelo urbano);
  - data/raw/ine_diccionario_municipios_2026.xlsx (códigos INE de municipio).
Guarda de fuga v6 (check_v17, control 5): toda tabla provincial pasa por holdout.excluir_sellados_v6(); las 11 provincias
selladas (entre ellas Madrid) no se leen por debajo del nivel nacional. Los totales nacionales sí se usan. Topes de V15/V16: cada
serie se corta en sellado.tope() (docs/v18/sellado_v18.json) y los municipios pasan por sellado.mascara_v15_v16().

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
from v18 import sellado  # noqa: E402

OUT = RAIZ / "output" / "v19"
SEED = 20261010
HORIZONTE = 2041
ESCENARIOS = {"ritmo_actual": 1.0, "x1_5": 1.5, "x2": 2.0, "x2_5": 2.5, "x3": 3.0}
_PR = pd.read_csv(RAIZ / "data/raw/mivau_v2_protegida.csv")
_PR = _PR[_PR.serie == "prot_definitiva_anual_nacional"].set_index("periodo").valor
PROTEGIDAS_2024_2025 = float(_PR.loc[["2024", "2025"]].mean())   # K34: calificaciones definitivas de vivienda protegida (MIVAU, tabla 31306000)
PROTEGIDAS_2021_2025 = float(_PR.loc[[str(y) for y in range(2021, 2026)]].sum())   # K35: 56.323, lo que separa el déficit «sin» del «con» protegida en v5.1
_EH = pd.read_csv(RAIZ / "data/raw/ine_hogares_60131.csv")
_EH = _EH[_EH.nombre == "Total Nacional. Total. Hogares en viviendas familiares. Número."].set_index("periodo").valor
HUECO_HOGARES = float(_EH.loc["2026T1"] - _EH.loc["2025T4"])   # K34: hogares formados entre 1-10-2025 y 1-1-2026 (ECP)
NIVELES_ABS = (150_000, 200_000, 250_000, 300_000)
# Topes de sellado (K7): último año que se lee de cada serie (docs/v18/sellado_v18.json).
ANIO_EPA = int(sellado.tope("ocupados_epa", "provincia", "A"))          # 2024
ANIO_PRECIO = int(sellado.tope("valor_tasado", "provincia", "A"))       # 2024; municipios y nacional, el mismo año por coherencia
ANIO_SUELO = min(int(sellado.tope("mivau_v2_suelo", "provincia", "A")), ANIO_PRECIO)
ANIO_SOLARES = int(sellado.tope("catastro_solares", "municipio", "A"))  # 2026
VENTANA_SUELO = ((2014, 2016), (ANIO_SUELO - 2, ANIO_SUELO))           # medias de tres años: el precio del suelo es ruidoso
# Coste mínimo de producción (K8; Glaeser y Gyourko, 2018, NBER w23833): (construcción + suelo) x 1,17, con el suelo en el 20 % de
# la suma (construcción / 0,8). Construcción por contrata del edificio plurifamiliar, €/m² construido (juicio experto, calibración):
# 1.100 (UVE e IVE para municipios grandes y la Comunitat Valenciana, 2025), 1.645 (APCE, Cataluña, 2025; base no declarada) y el
# punto medio. Sensibilidad: costes blandos (proyecto, licencias, tributos, financiación), +15 %.
COSTE_EJECUCION = {"bajo": 1100.0, "central": 1375.0, "alto": 1645.0}
SUELO_GG = 1 / (1 - 0.20)
MARGEN_GG = 1.17
RECARGO = SUELO_GG * MARGEN_GG
BLANDOS = 1.15
BANDA_BAJA, UMBRAL_GG = 0.75, 1.25
# Rampa (K9): 2026-2027, lo ya visado o en obra (producción actual); 2028-2031, subida lineal hasta el objetivo.
RAMPA_INICIO, RAMPA_FIN = 2027, 2031
# Rejilla de incertidumbre (K11): hogares nuevos del INE x 0,8-1,2 (supuesto migratorio), reposición x 1-5, atraso mínimo a máximo.
F_HOGARES, F_REPOSICION = (0.8, 1.0, 1.2), (1.0, 3.0, 5.0)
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


def r4(x):
    """Redondeo a decenas de millar: la brecha no se conoce a la unidad (K11)."""
    return None if x is None else float(round(x, -4))


# =============================================================================== lecturas
def provincias() -> pd.DataFrame:
    """Necesidad v5.1 y déficit V17 por provincia, sin las selladas v6 salvo las abiertas por el autor (Madrid, V19.2)."""
    n = pd.read_csv(RAIZ / "output/v5_1/T3/tablas/necesidad_provincial.csv", dtype={"cod_prov": str})
    d = pd.read_csv(RAIZ / "output/v17/d3/deficit_provincial_concentracion.csv", dtype={"cod_prov": str})
    d = d[["cod_prov", "delta_hogares", "altas_libres", "altas_protegidas", "deficit_bajas0"]]
    abiertas = holdout.provincias_abiertas_v6()
    if abiertas:   # V19.2: las provincias abiertas por el autor no tienen detalle en V17; se toma de v5 A4 (publicado antes del sellado v6)
        a4 = pd.read_csv(RAIZ / "output/v5/A4/tablas/A4_deficit_provincial_ECP_MIVAU.csv", dtype={"cod_prov": str})
        a4 = a4[(a4.periodo == "2021-2025") & a4.cod_prov.isin(abiertas)][d.columns]
        d = pd.concat([d[~d.cod_prov.isin(abiertas)], a4])
    p = n.merge(d, on="cod_prov", how="left")
    p = holdout.excluir_sellados_v6_salvo_abiertas(p, "cod_prov", "provincia").copy()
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
    m = holdout.excluir_sellados_v6_salvo_abiertas(m.reset_index(), "cod_prov", "provincia").set_index("cod_prov")
    assert len(m) == len(p), "cruce de la proyección de hogares incompleto"
    return m, nac


def epa_anual() -> tuple[pd.DataFrame, pd.Series]:
    """Ocupados (media de cuatro trimestres) hasta ANIO_EPA, tope de sellado de V18."""
    e = pd.read_csv(RAIZ / "data/raw/ine_v2_epa_prov.csv", dtype={"codigo": str})
    e = e[e.medida == "EPA_ocupados"].copy()
    e["anio"] = e.periodo.str[:4].astype(int)
    e = e[e.anio <= ANIO_EPA]
    nac = e[e.nivel == "nacional"].groupby("anio").valor.agg(["mean", "count"])
    nac = nac[nac["count"] == 4]["mean"]
    pr = holdout.excluir_sellados_v6_salvo_abiertas(e[e.nivel == "provincia"], "codigo", "provincia")
    g = pr.groupby(["codigo", "anio"]).valor.agg(["mean", "count"]).reset_index()
    g = g[g["count"] == 4].pivot(index="codigo", columns="anio", values="mean")
    return g, nac


ALIAS_PROV = {"lacoruna": "coruna", "cantabria": "cantabria", "cordaba": "cordoba", "valladodid": "valladolid", "alicante": "alicante",
              "castellon": "castellon", "araba": "araba", "valencia": "valencia"}


def codigos_municipio() -> pd.DataFrame:
    d = pd.read_excel(RAIZ / "data/raw/ine_diccionario_municipios_2026.xlsx", header=1, dtype=str)
    d["cod_prov"] = d.CPRO.str.zfill(2)
    d["cod_mun"] = d.cod_prov + d.CMUN.str.zfill(3)
    d["km"] = d.NOMBRE.map(kn)
    return d[["cod_prov", "cod_mun", "km"]].drop_duplicates(["cod_prov", "km"])


def clasificar(q: pd.Series) -> pd.Series:
    return pd.Series(np.select([q.isna(), q < BANDA_BAJA, q <= UMBRAL_GG, q <= 2.0],
                               ["sin dato", "claramente por debajo del coste (< 0,75)", "en torno al coste (0,75-1,25)",
                                "por encima del coste (1,25-2)"], "muy por encima del coste (> 2)"), index=q.index)


def valor_tasado_municipal(p: pd.DataFrame) -> pd.DataFrame:
    """Valor tasado de ANIO_PRECIO de los municipios de más de 25.000 habitantes, cruzados por código INE, sin provincias selladas v6
    ni municipios de bloques sellados de V15 o V16."""
    m = pd.read_csv(RAIZ / "data/raw/mivau_valor_tasado_municipios.csv")
    m = m[m.periodo.str.startswith(str(ANIO_PRECIO))].copy()
    m["k"] = m.provincia.map(kn).replace(ALIAS_PROV)
    m = m.merge(p[["k", "cod_prov"]], on="k")
    m["km"] = m.territorio.map(kn)
    m = m.merge(codigos_municipio(), on=["cod_prov", "km"], how="left")
    sin_codigo = int(m.drop_duplicates("territorio").cod_mun.isna().sum())
    m = holdout.excluir_sellados_v6_salvo_abiertas(m[m.cod_mun.notna()], "cod_prov", "provincia")
    antes = m.cod_mun.nunique()
    m = m[~sellado.mascara_v15_v16_descriptiva(m.cod_mun, "municipio")]
    g = m.groupby(["cod_prov", "cod_mun", "territorio"]).valor.agg(["mean", "count"]).reset_index()
    g = g[g["count"] == 4].rename(columns={"mean": "valor_tasado", "territorio": "municipio"}).drop(columns="count")
    for s_, c in COSTE_EJECUCION.items():
        g[f"q_{s_}"] = g.valor_tasado / (c * RECARGO)
    g["situacion"] = clasificar(g.q_central)
    g.attrs.update(sin_codigo=sin_codigo, fuera_v15_v16=int(antes - m.cod_mun.nunique()))
    return g


def valor_tasado(p: pd.DataFrame, anios: tuple[int, ...] = (ANIO_PRECIO,)) -> tuple[pd.Series, float]:
    v = pd.read_csv(RAIZ / "data/raw/mivau_valor_tasado_nacional_ccaa_prov.csv")
    v = v[v.periodo.str[:4].astype(int).isin(anios)]
    nac = v[v.nivel == "nacional"].valor.mean()
    v = v[v.nivel.isin(["provincia", "ccaa"])].copy()   # las comunidades uniprovinciales (Cantabria) solo figuran como CCAA
    v["k"] = v.territorio.map(kn)
    v = v.merge(p[["k", "cod_prov"]], on="k")
    v = v[(v.nivel == "provincia") | ~v.cod_prov.isin(v.loc[v.nivel == "provincia", "cod_prov"])]
    v = holdout.excluir_sellados_v6_salvo_abiertas(v, "cod_prov", "provincia")
    g = v.groupby("cod_prov").valor.agg(["mean", "count"])
    return g[g["count"] == 4 * len(anios)]["mean"], nac


# =============================================================================== P1 · calendario del cierre
def calendario(G0: float, dH: pd.Series, reposicion_anual: float, produccion) -> tuple[int | None, pd.Series]:
    """Brecha de stock G_t = G_{t-1} + ΔH_t + R − Q_t. `produccion` es un número (constante) o una serie por año.
    Devuelve el año a cuyo 1 de enero la brecha está cerrada (K35, una sola convención: el flujo del año t deja el stock a 1-1-(t+1));
    None si no está cerrada a 1-1-2041."""
    g, tray = G0, {}
    for anio, dh in dH.items():
        q = produccion.loc[anio] if isinstance(produccion, pd.Series) else produccion
        g = g + dh + reposicion_anual - q
        tray[anio] = g
        if g <= 0:
            return anio + 1, pd.Series(tray)
    return None, pd.Series(tray)


def rampa(base: float, objetivo: float, anios) -> pd.Series:
    """Producción por año: la actual hasta RAMPA_INICIO; subida lineal hasta el objetivo en RAMPA_FIN; después, constante."""
    f = lambda a: 0.0 if a <= RAMPA_INICIO else min(1.0, (a - RAMPA_INICIO) / (RAMPA_FIN - RAMPA_INICIO))
    return pd.Series({a: base + (objetivo - base) * f(a) for a in anios})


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
    nn = pd.read_csv(RAIZ / "output/v5_1/T3/tablas/necesidad_nacional.csv")
    esc = pd.read_csv(RAIZ / "output/v17/d3/escenarios_produccion_5_10_anios.csv")
    q_libres = float(esc.produccion_actual_2024_2025.iloc[0])
    q_actual = q_libres + PROTEGIDAS_2024_2025   # K34: libres + protegidas, la misma oferta que descuenta el atraso de v5.1
    # K34: el atraso de v5.1 mide los hogares hasta 2025T4 (1-10-2025) y la proyección del INE empieza el 1-1-2026; se suma el trimestre intermedio (ECP)
    A = {s: float(nn.loc[nn.componente == "A", s].iloc[0]) + HUECO_HOGARES for s in ("min", "central", "max")}
    # K35 (2.ª revisión, B): v5.1 toma el déficit «con protegida» en el mínimo, la media de «con» y «sin» en el central y «sin» en el máximo.
    # Como Q ya cuenta las protegidas como oferta, el atraso coherente las descuenta enteras en los tres: central − P/2, máximo − P.
    A["central"] -= PROTEGIDAS_2021_2025 / 2
    A["max"] -= PROTEGIDAS_2021_2025
    R = float(nn.loc[nn.componente == "R", "central"].iloc[0]) / 10.0
    M = float(nn.loc[nn.componente == "M", "central"].iloc[0])   # vacías movilizables en zonas con presión (v5.1, central)
    filas_nac = []
    for nombre, mult in ESCENARIOS.items():
        for s in ("min", "central", "max"):
            for forma in ("constante", "rampa"):
                prod = q_actual * mult if forma == "constante" else rampa(q_actual, q_actual * mult, dHn.index)
                anio, tray = calendario(A[s], dHn, R, prod)
                filas_nac.append({"escenario": nombre, "forma": forma, "produccion_objetivo": q_actual * mult, "atraso": s,
                                  "atraso_inicial": A[s], "anio_cierre": anio, "brecha_2041": float(tray.iloc[-1]) if anio is None else 0.0})
        for forma in ("constante", "rampa"):
            prod = q_actual * mult if forma == "constante" else rampa(q_actual, q_actual * mult, dHn.index)
            anio, tray = calendario(A["central"] - M, dHn, R, prod)
            filas_nac.append({"escenario": nombre, "forma": forma, "produccion_objetivo": q_actual * mult, "atraso": "central_menos_vacias",
                              "atraso_inicial": A["central"] - M, "anio_cierre": anio, "brecha_2041": float(tray.iloc[-1]) if anio is None else 0.0})
    nac = pd.DataFrame(filas_nac)
    nac.to_csv(OUT / "p1_calendario_nacional.csv", index=False)
    # Trayectorias completas de la brecha central (para gráficos; sin parar al cerrar; negativa = superávit contable)
    tr = {}
    for nombre, forma in (("ritmo_actual", "constante"), ("x2", "constante"), ("x3", "constante"), ("x3", "rampa")):
        prod = q_actual * ESCENARIOS[nombre] if forma == "constante" else rampa(q_actual, q_actual * ESCENARIOS[nombre], dHn.index)
        g, serie = A["central"], {2026: A["central"]}
        for anio, dh in dHn.items():
            g = g + dh + R - (prod.loc[anio] if isinstance(prod, pd.Series) else prod)
            serie[anio + 1] = g
        tr[f"{nombre}_{forma}"] = serie
    pd.DataFrame(tr).rename_axis("a_1_de_enero").to_csv(OUT / "p1_trayectorias.csv")
    # Niveles absolutos (K10): la base de producción discrepa entre fuentes (83.700 V17; unas 92.000 BdE 2025; 100.980 OVS 2024)
    absol = []
    for nivel in NIVELES_ABS:
        for forma in ("constante", "rampa"):
            prod = float(nivel) if forma == "constante" else rampa(q_actual, nivel, dHn.index)
            anio, tray = calendario(A["central"], dHn, R, prod)
            absol.append({"produccion_objetivo": nivel, "forma": forma, "anio_cierre": anio, "brecha_2041": float(tray.iloc[-1]) if anio is None else 0.0})
    absol = pd.DataFrame(absol)
    absol.to_csv(OUT / "p1_calendario_niveles.csv", index=False)
    # Rejilla de incertidumbre (K11) para el triple, constante y en rampa
    rej = []
    for fh in F_HOGARES:
        for fr in F_REPOSICION:
            for s in ("min", "central", "max"):
                for forma in ("constante", "rampa"):
                    prod = q_actual * 3 if forma == "constante" else rampa(q_actual, q_actual * 3, dHn.index)
                    anio, _ = calendario(A[s], dHn * fh, R * fr, prod)
                    rej.append({"f_hogares": fh, "f_reposicion": fr, "atraso": s, "forma": forma, "anio_cierre": anio})
    rej = pd.DataFrame(rej)
    rej.to_csv(OUT / "p1_rejilla_incertidumbre.csv", index=False)
    # K35 (2.ª revisión, D): sensibilidad del recuento a cómo se construye la rejilla (triple gradual)
    alt = {}
    for nombre_r, frs, ats in (("principal", F_REPOSICION, ("min", "central", "max")), ("reposicion_0_1_2", (0.0, 1.0, 2.0), ("min", "central", "max")),
                               ("reposicion_1_2_3", (1.0, 2.0, 3.0), ("min", "central", "max")), ("solo_atraso_central", F_REPOSICION, ("central",))):
        res = [calendario(A[s_], dHn * fh, R * fr, rampa(q_actual, q_actual * 3, dHn.index))[0] for fh in F_HOGARES for fr in frs for s_ in ats]
        alt[nombre_r] = (sum(r_ is None for r_ in res), len(res))
    pd.DataFrame([{"rejilla": k, "sin_cierre": v[0], "combinaciones": v[1], "pct": 100 * v[0] / v[1]} for k, v in alt.items()]).to_csv(
        OUT / "p1_rejilla_sensibilidad.csv", index=False)
    # Producción constante que cerraría el atraso central a 2031, 2036 y 2041
    prod_cierre = {}
    for meta in (2030, 2035, 2040):
        anios = [a for a in dHn.index if a <= meta]
        prod_cierre[meta + 1] = (A["central"] + dHn.loc[anios].sum() + R * len(anios)) / len(anios)
    # K36 (equipo rojo, P y Q): supuestos fuera de la rejilla y vacías movilizadas en diez años, para el triple gradual
    pq = pd.read_csv(RAIZ / "data/raw/mivau_parque.csv")
    pq = pq[pq.nivel == "nacional"].sort_values("periodo")
    parque = float(pq.valor.iloc[-1])

    def rampa_desde(base, objetivo, anios, ini, fin):
        f = lambda a: 0.0 if a <= ini else min(1.0, (a - ini) / (fin - ini))
        return pd.Series({a: base + (objetivo - base) * f(a) for a in anios})
    x3r = rampa(q_actual, q_actual * 3, dHn.index)
    fuera = {"rampa_retrasada_2": calendario(A["central"], dHn, R, rampa_desde(q_actual, q_actual * 3, dHn.index, RAMPA_INICIO + 2, RAMPA_FIN + 2)),
             "no_principal_10": calendario(A["central"], dHn, R, x3r * 0.9),
             "reposicion_015": calendario(A["central"], dHn, 0.0015 * parque, x3r)}
    fuera = {k: (v[0], 0.0 if v[0] is not None else float(v[1].iloc[-1])) for k, v in fuera.items()}
    vac10 = pd.Series({a: (M / 10 if a <= 2035 else 0.0) for a in dHn.index})
    vacias10 = {"constante": calendario(A["central"], dHn, R, q_actual * 3 + vac10)[0], "rampa": calendario(A["central"], dHn, R, x3r + vac10)[0]}
    # K35 (2.ª revisión, A): objetivo de la rampa (nivel desde RAMPA_FIN) que cierra la brecha central a 1 de enero de 2036 y de 2041
    prod_cierre_rampa = {}
    for meta in (2035, 2040):
        anios = [a for a in dHn.index if a <= meta]
        lo, hi = q_actual, q_actual * 10
        for _ in range(80):
            mid = (lo + hi) / 2
            g = A["central"] + dHn.loc[anios].sum() + R * len(anios) - rampa(q_actual, mid, anios).sum()
            lo, hi = (lo, mid) if g <= 0 else (mid, hi)
        prod_cierre_rampa[meta + 1] = hi
    quinq = {f"{a}-{a + 4}": float(dHn.loc[a:a + 4].sum()) for a in (2026, 2031, 2036)}
    margen_flujo = float(q_actual - (dHn.iloc[-1] + R))   # margen del último año: indeterminado si es pequeño (K11)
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
        base["valor_tasado"] = vt.get(r.cod_prov, np.nan)
        filas.append(base)
    t = pd.DataFrame(filas)
    for s, c in COSTE_EJECUCION.items():
        t[f"q_{s}"] = t.valor_tasado / (c * RECARGO)
    t["q_central_con_blandos"] = t.q_central / BLANDOS
    t["q_sin_suelo_v19_0"] = t.valor_tasado / (COSTE_EJECUCION["central"] * 1.15 * 1.15)   # definición de la versión anterior
    t["situacion"] = clasificar(t.q_central)
    t.to_csv(OUT / "p1_umbral_provincial.csv", index=False)
    con = t[t.q_central.notna() & (t.atraso_central > 0)]
    cuota_atraso_bajo = 100 * con.loc[con.q_central < BANDA_BAJA, "atraso_central"].sum() / con.atraso_central.sum()
    cuota_atraso_sobre = 100 * con.loc[con.q_central > UMBRAL_GG, "atraso_central"].sum() / con.atraso_central.sum()
    return {"nac": nac, "absol": absol, "rej": rej, "alt": alt, "fuera": fuera, "vacias10": vacias10, "parque": parque, "R_central": R, "prod_cierre": prod_cierre, "prod_cierre_rampa": prod_cierre_rampa, "quinq": quinq, "R": R, "q_actual": q_actual, "A": A,
            "dHn": dHn, "margen_flujo": margen_flujo, "prov": t, "vt_nac": vt_nac, "cuota_atraso_bajo": cuota_atraso_bajo,
            "cuota_atraso_sobre": cuota_atraso_sobre}


# =============================================================================== P6 · robustez: obra nueva y escenarios migratorios (V19.2)
RAW19 = RAIZ / "data" / "raw" / "v19"
F_ESC_INE = RAW19 / "escenarios_poblacion" / "ine_prop_2026_2075_total_escenarios_hasta_2050.csv"
F_EUROPOP = RAW19 / "escenarios_poblacion" / "europop2023_ES_total_variantes_2022_2050.csv"
F_OBRA_NUEVA = RAW19 / "obra_nueva" / "valor_tasado_largo.csv"
ESC_MIGR = ("Central", "Saldo migratorio nulo", "Saldo migratorio bajo", "Saldo migratorio alto",
            "Fecundidad y saldo migratorio bajos", "Fecundidad y saldo migratorio altos")


def valor_tasado_obra_nueva(p: pd.DataFrame) -> pd.Series:
    """Valor tasado de la vivienda libre de hasta 5 años (MIVAU; el corte publicado es 5 años, no 2), media de los cuatro trimestres."""
    v = pd.read_csv(F_OBRA_NUEVA, dtype={"codigo_ine": str})
    v = v[(v.serie == "vt_libre_hasta_5_anios") & (v.periodo.str[:4].astype(int) == ANIO_PRECIO)
          & v.nivel.isin(["provincia", "ccaa_uniprovincial"])].copy()
    v["cod_prov"] = v.codigo_ine.str.zfill(2)
    v = v[v.cod_prov.isin(set(p.cod_prov))]
    v = holdout.excluir_sellados_v6_salvo_abiertas(v, "cod_prov", "provincia")
    g = v.drop_duplicates(["cod_prov", "periodo"]).groupby("cod_prov").valor.agg(["mean", "count"])
    return g[g["count"] == 4]["mean"]


def p6(r1: dict, nac_h: pd.Series) -> dict:
    t = r1["prov"]
    vn = r1["vt_nueva"]
    t["valor_tasado_hasta_5_anios"] = t.cod_prov.map(vn)
    t["q_central_obra_nueva"] = t.valor_tasado_hasta_5_anios / (COSTE_EJECUCION["central"] * RECARGO)
    t["situacion_obra_nueva"] = clasificar(t.q_central_obra_nueva)
    t.to_csv(OUT / "p1_umbral_provincial.csv", index=False)
    # Escenarios migratorios: H_s(t) = H_c(t) · P_s(t) / P_c(t), con la población de cada escenario del INE (2026-2075)
    e = pd.read_csv(F_ESC_INE)
    pop = e.pivot(index="anio", columns="escenario", values="poblacion")
    anios = [a for a in nac_h.index if a in pop.index]
    A, R, q = r1["A"], r1["R"], r1["q_actual"]
    filas = []
    fuentes = [("INE 2026-2075", s, pop[s] / pop["Central"]) for s in ESC_MIGR]
    if F_EUROPOP.exists():   # contraste: EUROPOP2023 (Eurostat), variantes migratorias relativas a la base
        eu = pd.read_csv(F_EUROPOP).pivot(index="anio", columns="variante", values="poblacion")
        fuentes += [("EUROPOP2023", v, eu[v] / eu["BSL"]) for v in ("BSL", "NMIGR", "LMIGR", "HMIGR")]
    for fuente, s, ratio in fuentes:
        hs = nac_h.loc[anios] * ratio.reindex(anios)
        dh = incrementos(hs)
        for forma in ("constante", "rampa"):
            prod = q * 3 if forma == "constante" else rampa(q, q * 3, dh.index)
            anio, tray = calendario(A["central"], dh, R, prod)
            anio_act, tray_act = calendario(A["central"], dh, R, q)
            filas.append({"fuente": fuente, "escenario": s, "forma": forma, "hogares_nuevos_2026_2040": float(dh.sum()),
                          "anio_cierre_x3": anio, "brecha_2041_x3": float(tray.iloc[-1]) if anio is None else 0.0,
                          "brecha_2041_ritmo_actual": float(tray_act.iloc[-1]) if anio_act is None else 0.0,
                          "prod_cierre_2041": (A["central"] + dh.sum() + R * len(dh)) / len(dh)})
    mig = pd.DataFrame(filas)
    mig.to_csv(OUT / "p6_escenarios_migratorios.csv", index=False)
    return {"mig": mig, "prov": t}


# =============================================================================== P2 · concentración del empleo y la demanda
def gibrat(epa: pd.DataFrame, a0: int, a1: int, ponderada: bool = False):
    """Crecimiento anual del empleo (%) sobre el log del empleo inicial: contraste de Gibrat (K12). Pendiente > 0: las grandes crecen más."""
    g = (np.log(epa[a1]) - np.log(epa[a0])) / (a1 - a0) * 100
    X = sm.add_constant(np.log(epa[a0]))
    m = (sm.WLS(g, X, weights=epa[a0]) if ponderada else sm.OLS(g, X)).fit(cov_type="HC3")
    return float(m.params.iloc[1]), [float(x) for x in m.conf_int().iloc[1]], float(m.pvalues.iloc[1])


def p2(p: pd.DataFrame, epa: pd.DataFrame, epa_nac: pd.Series, proy: pd.DataFrame) -> dict:
    anios = [a for a in epa.columns if a >= 2002]
    sh = epa[anios].div(epa_nac[anios], axis=1) * 100    # cuota sobre el empleo nacional (52 provincias)
    nombres = p.set_index("cod_prov").provincia
    orden = epa[2014].sort_values(ascending=False).index   # provincias analizadas por empleo en 2014
    top5 = orden[:5]
    cuota_top5 = sh.loc[top5].sum()
    E = ANIO_EPA
    periodos = {"2002-2007": (2002, 2007), "2014-2019": (2014, 2019), f"2019-{E}": (2019, E), f"2014-{E}": (2014, E)}
    filas = []
    for nombre, (a0, a1) in periodos.items():
        d = epa[a1] - epa[a0]
        dn = epa_nac[a1] - epa_nac[a0]
        fila = {"periodo": nombre, "crec_nacional_miles": dn, "crec_41_miles": d.sum(), "crec_top5_miles": d.loc[top5].sum(),
                "cuota_top5_del_crec_nacional": 100 * d.loc[top5].sum() / dn, "cuota_top5_del_empleo_inicial": sh.loc[top5, a0].sum()}
        for n in (3, 10):   # sensibilidad al número de provincias (K12)
            fila[f"cuota_top{n}_del_crec_nacional"] = 100 * d.loc[orden[:n]].sum() / dn
        filas.append(fila)
    conc = pd.DataFrame(filas)
    conc.to_csv(OUT / "p2_concentracion_crecimiento_empleo.csv", index=False)
    # Disimilitud de Duncan entre repartos provinciales (41 provincias): empleo nuevo 2021-ANIO_EPA y altas 2021-2025
    p2t = p.set_index("cod_prov")
    d_emp = (epa[E] - epa[2021]).clip(lower=0)
    prod = p2t.altas_libres + p2t.altas_protegidas
    hog = p2t.delta_hogares.clip(lower=0)
    comun = d_emp.index.intersection(prod.index)
    sdis = lambda a, b: 50 * (a.loc[comun] / a.loc[comun].sum() - b.loc[comun] / b.loc[comun].sum()).abs().sum()
    disim = {"empleo_vs_vivienda": sdis(d_emp, prod), "hogares_vs_vivienda": sdis(hog, prod), "empleo_vs_hogares": sdis(d_emp, hog)}
    ratio = ((epa[E] - epa[2021]) * 1000 / prod).rename(f"empleos_por_vivienda_2021_{E}")
    # Contraste de Gibrat en varias ventanas (K12)
    ventanas = {"2002-2007": (2002, 2007), "2007-2019": (2007, 2019), "2014-2019": (2014, 2019), f"2014-{E}": (2014, E), f"2002-{E}": (2002, E)}
    gb = []
    for nombre, (a0, a1) in ventanas.items():
        for pond in (False, True):
            b, ci, pv = gibrat(epa, a0, a1, pond)
            gb.append({"ventana": nombre, "ponderada": pond, "pendiente": b, "ic95_inf": ci[0], "ic95_sup": ci[1], "p": pv})
    gb = pd.DataFrame(gb)
    gb.to_csv(OUT / "p2_gibrat_ventanas.csv", index=False)
    sigma = np.log(epa[anios]).std()
    yrs = np.arange(2014, E + 1)
    pend = np.polyfit(yrs, cuota_top5.loc[2014:E].values, 1)[0]
    dH = incrementos(proy)
    top5_def = p.nlargest(5, "deficit_bajas0").cod_prov.tolist()
    cuota_def = {per: 100 * dH.loc[top5_def, a0:a1].sum().sum() / dH.loc[:, a0:a1].clip(lower=0).sum().sum()
                 for per, (a0, a1) in {"2026-2030": (2026, 2030), "2031-2035": (2031, 2035), "2036-2040": (2036, 2040)}.items()}
    cuota_def_actual = 100 * p.set_index("cod_prov").loc[top5_def, "delta_hogares"].sum() / p.delta_hogares.clip(lower=0).sum()
    tab = pd.DataFrame({"provincia": nombres, "ocupados_2014": epa[2014], f"ocupados_{E}": epa[E],
                        f"crec_anual_2014_{E}_pct": (np.log(epa[E]) - np.log(epa[2014])) / (E - 2014) * 100,
                        f"cuota_empleo_{E}_pct": sh[E]}).join(ratio)
    tab.to_csv(OUT / "p2_empleo_provincial.csv", index_label="codigo")
    pd.DataFrame({"cuota_top5_pct": cuota_top5, "sigma_log_empleo": sigma}).to_csv(OUT / "p2_serie_concentracion.csv")
    return {"top5": [nombres[c] for c in top5], "cuota_top5": cuota_top5, "conc": conc, "disim": disim, "gibrat": gb, "sigma": sigma,
            "pend_top5": pend, "cuota_def": cuota_def, "cuota_def_actual": cuota_def_actual,
            "top5_def": [nombres[c] for c in top5_def], "ratio": ratio, "n": len(epa)}


# =============================================================================== P4 · ¿se agota el suelo?
def p4(p: pd.DataFrame, proy: pd.DataFrame) -> dict:
    """Solares del Catastro (suelo finalista vacante, en número de solares) y precio del suelo urbano frente al valor tasado."""
    c = pd.read_csv(RAIZ / "data/raw/v4/catastro_solares_municipios.csv.gz", dtype={"cod_mun": str})
    c["anio"] = c.anio.astype(str)
    c["cod_mun"] = c.cod_mun.str.zfill(5)
    c = c[c.anio <= sellado.tope("catastro_solares", "municipio", "A")]   # tope de V18
    c = holdout.excluir_sellados_v6_salvo_abiertas(c, "cod_mun", "municipio")   # v6 (todas abiertas desde K33)
    c = c[~sellado.mascara_v15_v16_descriptiva(c.cod_mun, "municipio")]   # V15/V16 (abiertos para lo descriptivo, K34)
    c["cod_prov"] = c.cod_mun.str[:2]
    sol = c.groupby(["cod_prov", "anio"]).uu_solar.sum().unstack()
    a0, a1 = "2012", str(ANIO_SOLARES)
    comun = sol.index[sol[a0].notna() & sol[a1].notna()]
    var_nac = 100 * (sol.loc[comun, a1].sum() / sol.loc[comun, a0].sum() - 1)
    dH = incrementos(proy)
    hog = dH.loc[:, 2026:2040].clip(lower=0).sum(axis=1)
    t = pd.DataFrame({"solares_2012": sol[a0], f"solares_{a1}": sol[a1]}).join(hog.rename("hogares_nuevos_2026_2040"), how="inner")
    t["solares_por_mil_hogares_nuevos"] = 1000 * t[f"solares_{a1}"] / t.hogares_nuevos_2026_2040
    t["var_solares_pct"] = 100 * (t[f"solares_{a1}"] / t.solares_2012 - 1)
    # Precio del suelo urbano (MIVAU, todos los municipios) frente al valor tasado, medias de tres años
    s = pd.read_csv(RAIZ / "data/raw/mivau_v2_suelo.csv")
    s = s[(s.nivel == "provincia") & s.serie.str.startswith("suelo_pm2_provincia_")].copy()
    s["a"] = s.periodo.str[:4].astype(int)
    s["k"] = s.territorio.map(kn).replace({"guipuzcoa": "gipuzkoa", "vizcaya": "bizkaia", "alava": "araba"})
    s = s.merge(p[["k", "cod_prov"]], on="k")
    s = holdout.excluir_sellados_v6_salvo_abiertas(s, "cod_prov", "provincia")
    (i0, f0), (i1, f1) = VENTANA_SUELO
    su0 = s[s.a.between(i0, f0)].groupby("cod_prov").valor.mean()
    su1 = s[s.a.between(i1, f1)].groupby("cod_prov").valor.mean()
    vt0, _ = valor_tasado(p, tuple(range(i0, f0 + 1)))
    vt1, _ = valor_tasado(p, tuple(range(i1, f1 + 1)))
    t = t.join(pd.DataFrame({"var_suelo_pct": 100 * (su1 / su0 - 1), "var_valor_tasado_pct": 100 * (vt1 / vt0 - 1)}), how="left")
    t["suelo_sube_mas"] = t.var_suelo_pct > t.var_valor_tasado_pct
    t = t.join(p.set_index("cod_prov").provincia)
    t.to_csv(OUT / "p4_suelo_provincial.csv", index_label="cod_prov")
    con = t.dropna(subset=["var_suelo_pct", "var_valor_tasado_pct"])
    return {"tabla": t, "var_solares_nac": var_nac, "n_solares": len(comun), "a1": a1, "solares_total": float(sol.loc[comun, a1].sum()),
            "solares_por_mil_mediana": float(t.solares_por_mil_hogares_nuevos.median()),
            "solares_por_mil_q": [float(t.solares_por_mil_hogares_nuevos.quantile(q)) for q in (0.1, 0.9)],
            "n_suelo_sube_mas": int(con.suelo_sube_mas.sum()), "n_suelo": len(con)}


# =============================================================================== hechos e informe
def construir_hechos(r1: dict, r2: dict, r4_: dict) -> None:
    fu_p = ["INE Proyección de Hogares 2026-2041 (tabla 54562)", "v5.1 T3 (atraso y reposición)", "V17 D3 (producción 2024-2025)"]
    nac = r1["nac"]
    cons = nac[nac.forma == "constante"]
    hecho("P1-PROD-ACTUAL", "Producción de partida de los escenarios: viviendas terminadas libres (fin de obra) y protegidas (calificaciones definitivas), media 2024-2025",
          r1["q_actual"], r1["q_actual"] - PROTEGIDAS_2024_2025, None, "viviendas/año", "2024-2025", "España", ["MIVAU, fin de obra (tabla 32101000)", "MIVAU, vivienda protegida (tabla 31306000)"],
          "hecho", "sin rango", "p1", "K34: min = solo libres (V17-D3-PROD-ACTUAL)")
    hecho("P1-HUECO-HOGARES", "Hogares formados entre el 1-10-2025 (fin del atraso de v5.1) y el 1-1-2026 (inicio de la proyección del INE), sumados al atraso inicial",
          HUECO_HOGARES, None, None, "hogares", "2025T4-2026T1", "España", ["INE, ECP (hogares, tabla 60131)"], "hecho", "sin rango", "p1", "K34")
    for esc in ("ritmo_actual", "x2", "x2_5"):
        x = cons[cons.escenario == esc].set_index("atraso")
        hecho(f"P1-BRECHA-2041-{esc.upper().replace('_', '-')}", f"Brecha de vivienda que quedaría a 1-1-2041 (España) produciendo {ESCENARIOS[esc]:g} veces lo actual desde 2026 (0 = cerrada antes)",
              r4(x.loc["central", "brecha_2041"]), r4(x.loc["min", "brecha_2041"]), r4(x.loc["max", "brecha_2041"]), "viviendas", "2026-2041", "España (52 provincias)", fu_p,
              "juicio experto (calibración)", "rango", "p1", f"producción constante {fmt(x.loc['central', 'produccion_objetivo'])} viviendas/año; min-max: atraso mínimo y máximo de v5.1; redondeada a decenas de millar")
    rej = r1["rej"]
    x = cons[cons.escenario == "x3"].set_index("atraso")
    g = rej[rej.forma == "constante"].anio_cierre
    hecho("P1-CIERRE-X3", "Año a cuyo 1 de enero estaría cerrada la brecha de vivienda (España) produciendo tres veces lo actual desde 2026", x.loc["central", "anio_cierre"],
          x.loc["min", "anio_cierre"], x.loc["max", "anio_cierre"], "año (a 1 de enero)", "2026-2041", "España (52 provincias)", fu_p,
          "juicio experto (calibración)", "rango", "p1", f"min-max: atraso mínimo y máximo de v5.1; en la rejilla de incertidumbre ({len(g)} combinaciones), "
          f"cierre desde {int(g.min())} y {int(g.isna().sum())} sin cierre antes de 2041")
    rp = nac[(nac.forma == "rampa") & (nac.escenario == "x3")].set_index("atraso")
    gr = rej[rej.forma == "rampa"].anio_cierre
    hecho("P1-CIERRE-X3-RAMPA", f"Año a cuyo 1 de enero estaría cerrada la brecha de vivienda (España) con el triple gradual (la actual hasta {RAMPA_INICIO}, subida lineal hasta {RAMPA_FIN})",
          rp.loc["central", "anio_cierre"], rp.loc["min", "anio_cierre"], rp.loc["max", "anio_cierre"], "año (a 1 de enero)", "2026-2041", "España (52 provincias)", fu_p,
          "juicio experto (calibración)", "rango", "p1", f"K34; min-max: atraso mínimo y máximo de v5.1 (vacío si no cierra); en la rejilla ({len(gr)} combinaciones), {int(gr.isna().sum())} sin cierre antes de 2041")
    hecho("P1-BRECHA-2041-X3-RAMPA", f"Brecha de vivienda que quedaría a 1-1-2041 (España) si la producción sube al triple con una rampa (la actual hasta {RAMPA_INICIO}, subida lineal hasta {RAMPA_FIN}; 0 = cerrada antes)",
          r4(rp.loc["central", "brecha_2041"]), r4(rp.loc["min", "brecha_2041"]), r4(rp.loc["max", "brecha_2041"]), "viviendas", "2026-2041", "España (52 provincias)", fu_p,
          "juicio experto (calibración)", "rango", "p1", "min-max: atraso mínimo y máximo de v5.1; redondeada a decenas de millar")
    for forma, sufijo, texto in (("constante", "", "desde 2026"), ("rampa", "-RAMPA", "con la rampa")):
        g = rej[rej.forma == forma].anio_cierre
        hecho(f"P1-CIERRE-X3{sufijo}-NO-CIERRA", f"Combinaciones de la rejilla de incertidumbre en las que el triple {texto} no cierra la brecha antes de 2041",
              100 * g.isna().sum() / len(g), None, None, "%", "2026-2041", "España (52 provincias)", fu_p, "juicio experto (calibración)", "sin rango", "p1",
              f"{len(g)} combinaciones: hogares del INE x 0,8-1,2; reposición x 1-5; atraso mínimo, central y máximo")
    fz = r1["fuera"]
    for k_, txt in (("rampa_retrasada_2", "si la subida empieza y termina dos años más tarde"), ("no_principal_10", "si un 10 % de lo nuevo va a uso no principal"),
                    ("reposicion_015", f"con una reposición del 0,15 % del parque al año (la central es el {100 * r1['R_central'] / r1['parque']:.3f} %)".replace(".", ","))):
        hecho(f"P1-X3-RAMPA-FUERA-{k_.upper().replace('_', '-')}", f"Brecha a 1-1-2041 con el triple gradual {txt}", r4(fz[k_][1]), None, None, "viviendas", "2026-2041", "España", fu_p,
              "juicio experto (calibración)", "sin rango", "p1", f"K36: supuesto fuera de la rejilla; año de cierre: {fz[k_][0] or 'después de 2041'}")
    for forma, sufijo in (("constante", ""), ("rampa", "-RAMPA")):
        y_ = r1["vacias10"][forma]
        hecho(f"P1-CIERRE-X3{sufijo}-VACIAS-10A", f"Año a cuyo 1 de enero estaría cerrada la brecha con el triple {'desde 2026' if forma == 'constante' else 'gradual'} y las vacías movilizables repartidas en diez años (2026-2035)",
              y_ if y_ is not None else np.nan, None, None, "año (a 1 de enero)", "2026-2041", "España", fu_p + ["v5.1 T3 (vacías movilizables M)"], "juicio experto (calibración)", "sin rango", "p1", "K36")
    pal = {k: 100 * v[0] / v[1] for k, v in r1["alt"].items()}
    hecho("P1-CIERRE-X3-RAMPA-NO-CIERRA-RANGO", "Parte de las combinaciones sin cierre a 1-1-2041 con el triple gradual, según cómo se construye la rejilla",
          pal["principal"], min(pal.values()), max(pal.values()), "%", "2026-2041", "España", fu_p, "juicio experto (calibración)", "rango", "p1",
          "K35: recuento sin ponderar, no una probabilidad; " + "; ".join(f"{k}: {v[0]} de {v[1]}" for k, v in r1["alt"].items()))
    for esc in ("x2_5", "x3"):
        y = cons[(cons.escenario == esc) & (cons.atraso == "central_menos_vacias")].iloc[0]
        hecho(f"P1-CIERRE-{esc.upper().replace('_', '-')}-VACIAS", f"Año de cierre produciendo {ESCENARIOS[esc]:g} veces lo actual desde 2026 si además se movilizan las vacías en zonas con presión (v5.1, central)",
              y.anio_cierre, None, None, "año (a 1 de enero)", "2026-2041", "España (52 provincias)", fu_p + ["v5.1 T3 (vacías movilizables M)"], "juicio experto (calibración)", "sin rango", "p1")
    hecho("P1-HOGARES-2026-2030", "Hogares nuevos proyectados por el INE, 2026-2030", r1["quinq"]["2026-2030"], None, None, "hogares", "2026-2030", "España",
          ["INE Proyección de Hogares 2026-2041 (tabla 54562)"], "OF", "sin rango", "p1")
    hecho("P1-HOGARES-2036-2040", "Hogares nuevos proyectados por el INE, 2036-2040", r1["quinq"]["2036-2040"], None, None, "hogares", "2036-2040", "España",
          ["INE Proyección de Hogares 2026-2041 (tabla 54562)"], "OF", "sin rango", "p1")
    for meta, q in r1["prod_cierre"].items():
        hecho(f"P1-PROD-CIERRE-{meta}", f"Producción anual constante que cerraría la brecha central a 1 de enero de {meta}", q, None, None, "viviendas/año",
              f"2026-{meta - 1}", "España", fu_p, "juicio experto (calibración)", "sin rango", "p1")
    for meta, q in r1["prod_cierre_rampa"].items():
        hecho(f"P1-PROD-CIERRE-{meta}-RAMPA", f"Producción anual desde {RAMPA_FIN} que cerraría la brecha central a 1 de enero de {meta} con la rampa (la actual hasta {RAMPA_INICIO}, subida lineal hasta {RAMPA_FIN})",
              q, None, None, "viviendas/año", f"{RAMPA_FIN}-{meta - 1}", "España", fu_p, "juicio experto (calibración)", "sin rango", "p1",
              f"K35; múltiplo de la producción actual: {q / r1['q_actual']:.2f}".replace(".", ","))
    # K35 (2.ª revisión, H): ocupados adicionales en construcción para la producción que cierra la brecha a 10 años, con la base libres + protegidas.
    # Mismo método que V17-AUD-OT-EMPLEO-INCREMENTO-RANGO-10A (src/v17/f3_oferta_titularidad.py, empleo): Δ = (necesaria − actual) × L × (1 − industrialización),
    # L = ocupados de la rama F por vivienda terminada × cuota supuesta en edificación residencial nueva (2007: 45-65 %; 2015-2019 y 2025: 15-30 %).
    cap = pd.read_csv(RAIZ / "output/v17/d3/capacidad_construccion_boom_actual.csv").set_index("anio")
    prot = _PR.copy()
    prot.index = prot.index.astype(int)
    T = cap.terminadas + prot.reindex(cap.index).fillna(0)
    F = cap.ocupados_construccion_miles * 1000
    refs = {"2007": (F[2007] / T[2007], (0.45, 0.65)), "2015-2019": (F.loc[2015:2019].mean() / T.loc[2015:2019].mean(), (0.15, 0.30)),
            "2025": (F[2025] / T[2025], (0.15, 0.30))}
    Ls = [f * c_ for f, cs in refs.values() for c_ in cs]
    nec10, q0 = r1["prod_cierre"][2036], r1["q_actual"]
    cen = [(nec10 - q0) * L_ / 1000 for L_ in Ls]
    todo = [(nec10 - q0) * L_ * (1 - g_) / 1000 for L_ in Ls for g_ in (0.0, 0.2, 0.4)]
    nec41 = r1["prod_cierre"][2041]
    cen41 = [(nec41 - q0) * L_ / 1000 for L_ in Ls]
    todo41 = [(nec41 - q0) * L_ * (1 - g_) / 1000 for L_ in Ls for g_ in (0.0, 0.2, 0.4)]
    hecho("P1-EMPLEO-INCREMENTO-2041", "Cálculo con supuestos: ocupados adicionales en construcción para producir de media lo que cierra la brecha central en 2041",
          float(np.median(cen41)), float(min(todo41)), float(max(todo41)), "miles de ocupados", "2026-2040", "España", fu_p + ["INE, EPA (rama F)"], "juicio experto (calibración)", "rango", "p1",
          "K36: mismo método que V19-P1-EMPLEO-INCREMENTO-10A con V19-P1-PROD-CIERRE-2041")
    hecho("P1-EMPLEO-INCREMENTO-10A", "Cálculo con supuestos: ocupados adicionales en construcción para producir lo que cierra la brecha central en 10 años (2026-2035)",
          float(np.median(cen)), float(min(todo)), float(max(todo)), "miles de ocupados", "2026-2035", "España", fu_p + ["INE, EPA (rama F)"],
          "juicio experto (calibración)", "rango", "p1",
          "K35: método de V17-AUD-OT-EMPLEO-INCREMENTO-RANGO-10A con la necesidad V19-P1-PROD-CIERRE-2036 y la producción libres + protegidas; "
          "valor = mediana sin industrialización; rango con tres referencias de productividad, cuota residencial supuesta (sin fuente verificada) e industrialización 0-40 %")
    hecho("P1-NECESIDAD-ACUM-2041", "Viviendas que habría que terminar en 2026-2040 para cerrar la brecha central a 1-1-2041", r4(r1["prod_cierre"][2041] * 15), None, None,
          "viviendas", "2026-2040", "España", fu_p, "juicio experto (calibración)", "sin rango", "p4")
    t = r1["prov"]
    n = len(t)
    hecho("P1-PROV-FLUJO-NO-CUBIERTO", "Provincias no selladas cuya producción 2021-2025 no cubre ni los hogares nuevos de 2026-2030 más la reposición",
          int((~t.flujo_cubierto_hoy).sum()), None, None, "provincias", "2026-2030", f"{n} provincias analizadas", fu_p, "cota", "sin rango", "p1")
    hecho("P1-PROV-SIN-CIERRE-ACTUAL", "Provincias no selladas con atraso que no lo cierran antes de 2041 al ritmo de producción actual",
          int(t.cierre_ritmo_actual.isna().sum()), None, None, "provincias", "2026-2041", f"{n} provincias analizadas", fu_p, "juicio experto (calibración)", "sin rango", "p1")
    hecho("P1-PROV-SIN-CIERRE-X2", "Provincias no selladas que no cierran el atraso antes de 2041 produciendo el doble",
          int(t.cierre_x2.isna().sum()), None, None, "provincias", "2026-2041", f"{n} provincias analizadas", fu_p, "juicio experto (calibración)", "sin rango", "p1")
    fu_q = [f"MIVAU valor tasado de la vivienda libre {ANIO_PRECIO}", "UVE, IVE y APCE (2025-2026), costes de construcción", "Glaeser y Gyourko (2018)"]
    nq = int(t.q_central.notna().sum())
    hecho("P1-PROV-Q-BAJO-075", f"Provincias no selladas con valor tasado {ANIO_PRECIO} por debajo de 0,75 veces el coste mínimo de producción con suelo (coste central)",
          int((t.q_central < BANDA_BAJA).sum()), int((t.q_bajo < BANDA_BAJA).sum()), int((t.q_alto < BANDA_BAJA).sum()), "provincias", str(ANIO_PRECIO),
          f"{nq} provincias analizadas con dato", fu_q, "juicio experto (calibración)", "rango", "p1",
          f"min: construcción 1.100 €/m²; max: 1.645 €/m²; con costes blandos (+15 %): {int((t.q_central_con_blandos < BANDA_BAJA).sum())}")
    hecho("P1-PROV-Q-SOBRE-GG", f"Provincias no selladas con valor tasado {ANIO_PRECIO} por encima de 1,25 veces el coste mínimo de producción con suelo (coste central)",
          int((t.q_central > UMBRAL_GG).sum()), int((t.q_alto > UMBRAL_GG).sum()), int((t.q_bajo > UMBRAL_GG).sum()), "provincias", str(ANIO_PRECIO),
          f"{nq} provincias analizadas con dato", fu_q, "juicio experto (calibración)", "rango", "p1", "min: coste alto; max: coste bajo")
    hecho("P1-ATRASO-CUOTA-Q-BAJO", "Parte del atraso de las provincias analizadas que está en provincias con valor tasado por debajo de 0,75 veces el coste mínimo (coste central)",
          r1["cuota_atraso_bajo"], None, None, "%", str(ANIO_PRECIO), f"{nq} provincias analizadas con dato", fu_q + ["v5.1 T3 (atraso)"], "juicio experto (calibración)", "sin rango", "p1",
          f"en provincias por encima de 1,25: {r1['cuota_atraso_sobre']:.1f} %".replace(".", ","))
    mu = r1["mun"]
    hecho("P1-MUN-Q-SOBRE-GG", f"Municipios de más de 25.000 habitantes (provincias analizadas, sin bloques sellados de V15 y V16) con valor tasado {ANIO_PRECIO} por encima de 1,25 veces el coste mínimo (coste central)",
          int((mu.q_central > UMBRAL_GG).sum()), int((mu.q_alto > UMBRAL_GG).sum()), int((mu.q_bajo > UMBRAL_GG).sum()), "municipios", str(ANIO_PRECIO),
          f"{len(mu)} municipios con dato", ["MIVAU valor tasado, municipios de más de 25.000 habitantes"] + fu_q[1:],
          "juicio experto (calibración)", "rango", "p1", "min: coste alto; max: coste bajo")
    hecho("P1-MUN-Q-BAJO-075", f"Municipios de más de 25.000 habitantes con valor tasado {ANIO_PRECIO} por debajo de 0,75 veces el coste mínimo (coste central)",
          int((mu.q_central < BANDA_BAJA).sum()), int((mu.q_bajo < BANDA_BAJA).sum()), int((mu.q_alto < BANDA_BAJA).sum()), "municipios", str(ANIO_PRECIO),
          f"{len(mu)} municipios con dato", ["MIVAU valor tasado, municipios de más de 25.000 habitantes"] + fu_q[1:],
          "juicio experto (calibración)", "rango", "p1", "min: coste bajo; max: coste alto")
    hecho("P1-Q-NACIONAL", f"Valor tasado nacional {ANIO_PRECIO} sobre el coste mínimo de producción con suelo", r1["vt_nac"] / (COSTE_EJECUCION["central"] * RECARGO),
          r1["vt_nac"] / (COSTE_EJECUCION["alto"] * RECARGO), r1["vt_nac"] / (COSTE_EJECUCION["bajo"] * RECARGO), "cociente", str(ANIO_PRECIO), "España", fu_q,
          "juicio experto (calibración)", "rango", "p1")
    fu_e = ["INE EPA, ocupados por provincia (medias anuales)"]
    E = ANIO_EPA
    conc = r2["conc"].set_index("periodo")
    for per in ("2002-2007", "2014-2019", f"2019-{E}"):
        hecho(f"P2-CUOTA-TOP5-CREC-{per}", f"Cuota del aumento del empleo nacional que corresponde a las cinco provincias analizadas con más empleo, {per}",
              conc.loc[per, "cuota_top5_del_crec_nacional"], None, None, "%", per, "España; cinco provincias analizadas", fu_e, "hecho", "sin rango", "p2",
              f"cuota de esas provincias en el empleo al inicio: {conc.loc[per, 'cuota_top5_del_empleo_inicial']:.1f} %; "
              f"con tres provincias, {conc.loc[per, 'cuota_top3_del_crec_nacional']:.1f} %; con diez, {conc.loc[per, 'cuota_top10_del_crec_nacional']:.1f} %".replace(".", ","))
    ct = r2["cuota_top5"]
    hecho("P2-CUOTA-TOP5-EMPLEO", "Cuota del empleo nacional de las cinco provincias analizadas con más empleo", ct.loc[E], ct.loc[2014], ct.loc[2007],
          "%", f"{E} (min = 2014; max = 2007)", "España; cinco provincias analizadas", fu_e, "hecho", "referencias", "p2")
    gb = r2["gibrat"].set_index(["ventana", "ponderada"])
    for ventana in (f"2014-{E}", f"2002-{E}", "2007-2019"):
        x = gb.loc[(ventana, False)]
        w = gb.loc[(ventana, True)]
        hecho(f"P2-GIBRAT-{ventana}", f"Pendiente del crecimiento anual del empleo provincial sobre el log del empleo inicial (contraste de Gibrat), {ventana}; positiva = las grandes crecen más",
              x.pendiente, x.ic95_inf, x.ic95_sup, "pp de crecimiento anual por log", ventana, f"{r2['n']} provincias analizadas", fu_e,
              "asociación", "rango", "p2", f"MCO, errores HC3, IC95; ponderada por el empleo inicial: {w.pendiente:.2f} (IC95 {w.ic95_inf:.2f} a {w.ic95_sup:.2f})".replace(".", ","))
    d = r2["disim"]
    hecho("P2-DISIMILITUD-EMPLEO-VIVIENDA", f"Índice de disimilitud entre el reparto provincial del empleo nuevo (2021-{E}) y el de la vivienda nueva (2021-2025)",
          d["empleo_vs_vivienda"], None, None, "% (parte que habría que reubicar)", f"2021-{E}", f"{r2['n']} provincias analizadas",
          fu_e + ["V17 D3 (altas 2021-2025)"], "hecho", "sin rango", "p2", "sin referencia de ruido muestral de la EPA")
    hecho("P2-DISIMILITUD-HOGARES-VIVIENDA", "Índice de disimilitud entre el reparto provincial de los hogares nuevos y el de la vivienda nueva, 2021-2025",
          d["hogares_vs_vivienda"], None, None, "% (parte que habría que reubicar)", "2021-2025", f"{r2['n']} provincias analizadas",
          ["V17 D3 (hogares y altas 2021-2025)"], "hecho", "sin rango", "p2")
    cd = r2["cuota_def"]
    hecho("P2-CUOTA-HOGARES-TOP5-DEFICIT", "Cuota de los hogares nuevos proyectados en las cinco provincias analizadas con más déficit",
          cd["2026-2030"], cd["2036-2040"], r2["cuota_def_actual"], "%", "2026-2030 (min = 2036-2040; max = observado 2021-2025)",
          f"{len(r1['prov'])} provincias analizadas", ["INE Proyección de Hogares 2026-2041 (tabla 54562)", "V17 D3"], "juicio experto (calibración)", "referencias", "p2",
          "la proyección del INE reparte la inmigración con las cuotas de 2021-2024 fijas: la persistencia es en parte un supuesto del método")
    fu_s = ["Catastro, solares por municipio (territorio común)", "INE Proyección de Hogares 2026-2041 (tabla 54562)"]
    hecho("P4-SOLARES-VAR", f"Variación del número de solares (suelo urbano vacante) en las provincias analizadas de territorio común, 2012-{r4_['a1']}",
          r4_["var_solares_nac"], None, None, "%", f"2012-{r4_['a1']}", f"{r4_['n_solares']} provincias analizadas de territorio común", fu_s[:1], "hecho", "sin rango", "p4",
          "sin municipios de bloques sellados de V15 y V16; un solar es una parcela, no un número de viviendas")
    hecho("P4-SOLARES-TOTAL", f"Solares (parcelas urbanas vacantes) en {r4_['a1']} en las provincias analizadas de territorio común",
          r4_["solares_total"], None, None, "solares", r4_["a1"], f"{r4_['n_solares']} provincias analizadas de territorio común", fu_s[:1], "hecho", "sin rango", "p4",
          "sin municipios de bloques sellados de V15 y V16; incluye parcelas pequeñas y de municipios sin demanda; no es una capacidad en viviendas")
    (i0, f0), (i1, f1) = VENTANA_SUELO
    hecho("P4-PROV-SUELO-SUBE-MAS", f"Provincias no selladas en las que el precio del suelo urbano subió más que el valor tasado de la vivienda, {i0}-{f0} a {i1}-{f1}",
          r4_["n_suelo_sube_mas"], None, None, "provincias", f"{i0}-{f0} a {i1}-{f1}", f"{r4_['n_suelo']} provincias analizadas con dato",
          ["MIVAU, precio medio del suelo urbano", "MIVAU valor tasado de la vivienda libre"], "juicio experto (calibración)", "sin rango", "p4",
          "medias de tres años; el precio del suelo de la estadística depende de las pocas transacciones de cada trimestre")


def hechos_p6(r6: dict) -> None:
    m = r6["mig"]
    ine = m[(m.fuente == "INE 2026-2075") & (m.forma == "constante")].set_index("escenario")
    eu = m[(m.fuente == "EUROPOP2023") & (m.forma == "constante")].set_index("escenario")
    rp = m[(m.fuente == "INE 2026-2075") & (m.forma == "rampa")].set_index("escenario")
    fu = ["INE Proyección de Hogares 2026-2041 (tabla 54562)", "INE Proyecciones de Población 2026-2075 (escenarios)", "v5.1 T3 (atraso y reposición)",
          "V17 D3 (producción 2024-2025)"]
    met = "hogares de cada escenario = hogares del escenario central × población del escenario / población central (tamaño medio del hogar fijo)"
    sin_nulo = ine.drop(index="Saldo migratorio nulo")
    hecho("P6-PROD-CIERRE-2041-MIGR", "Producción anual constante que cerraría la brecha central a 1-1-2041 según el escenario de población del INE",
          ine.loc["Central", "prod_cierre_2041"], sin_nulo.prod_cierre_2041.min(), sin_nulo.prod_cierre_2041.max(), "viviendas/año", "2026-2040", "España", fu,
          "juicio experto (calibración)", "rango", "p6",
          f"{met}; min-max: escenarios con saldo bajo o alto, solo o con fecundidad; con saldo migratorio nulo: {fmt(ine.loc['Saldo migratorio nulo', 'prod_cierre_2041'])}; "
          f"EUROPOP2023 sin migración: {fmt(eu.loc['NMIGR', 'prod_cierre_2041'])}")
    hecho("P6-HOGARES-2026-2040-MIGR", "Hogares nuevos 2026-2040 según el escenario de población del INE (escalado propio)",
          r4(ine.loc["Central", "hogares_nuevos_2026_2040"]), r4(sin_nulo.hogares_nuevos_2026_2040.min()), r4(sin_nulo.hogares_nuevos_2026_2040.max()),
          "hogares", "2026-2040", "España", fu[:2], "juicio experto (calibración)", "rango", "p6",
          f"{met}; con saldo migratorio nulo: {fmt(r4(ine.loc['Saldo migratorio nulo', 'hogares_nuevos_2026_2040']))}; redondeada a decenas de millar")
    hecho("P6-CIERRE-X3-SALDO-BAJO", "Año de cierre de la brecha central produciendo tres veces lo actual desde 2026 con el saldo migratorio bajo del INE",
          ine.loc["Saldo migratorio bajo", "anio_cierre_x3"], None, None, "año (a 1 de enero)", "2026-2041", "España", fu, "juicio experto (calibración)", "sin rango", "p6",
          f"{met}; con la rampa: {anio(rp.loc['Saldo migratorio bajo', 'anio_cierre_x3'])}")
    hecho("P6-BRECHA-2041-X3-SALDO-ALTO", "Brecha que quedaría a 1-1-2041 produciendo tres veces lo actual desde 2026 con el saldo migratorio alto del INE (0 = cerrada antes)",
          r4(ine.loc["Saldo migratorio alto", "brecha_2041_x3"]), None, None, "viviendas", "2026-2041", "España", fu, "juicio experto (calibración)", "sin rango", "p6",
          f"{met}; con la rampa: {fmt(r4(rp.loc['Saldo migratorio alto', 'brecha_2041_x3']))}; redondeada a decenas de millar")
    t = r6["prov"]
    n = int(t.q_central_obra_nueva.notna().sum())
    fu_q = [f"MIVAU valor tasado de la vivienda libre de hasta 5 años {ANIO_PRECIO}", "UVE, IVE y APCE (2025-2026), costes de construcción", "Glaeser y Gyourko (2018)"]
    hecho("P6-PROV-Q-SOBRE-GG-OBRA-NUEVA", f"Provincias analizadas con valor tasado de la vivienda libre de hasta 5 años ({ANIO_PRECIO}) por encima de 1,25 veces el coste mínimo con suelo",
          int((t.q_central_obra_nueva > UMBRAL_GG).sum()), None, None, "provincias", str(ANIO_PRECIO), f"{n} provincias analizadas con dato", fu_q,
          "juicio experto (calibración)", "sin rango", "p6",
          "robustez de P1-PROV-Q-SOBRE-GG con el precio de la vivienda reciente; el corte publicado por el MIVAU es 5 años, no 2: "
          + ", ".join(t.loc[t.q_central_obra_nueva > UMBRAL_GG].sort_values("q_central_obra_nueva", ascending=False).provincia))
    hecho("P6-PROV-Q-BAJO-075-OBRA-NUEVA", f"Provincias analizadas con valor tasado de la vivienda libre de hasta 5 años ({ANIO_PRECIO}) por debajo de 0,75 veces el coste mínimo con suelo",
          int((t.q_central_obra_nueva < BANDA_BAJA).sum()), None, None, "provincias", str(ANIO_PRECIO), f"{n} provincias analizadas con dato", fu_q,
          "juicio experto (calibración)", "sin rango", "p6", "robustez de P1-PROV-Q-BAJO-075")
    # K33 (2026-12-06, orden del autor): el precio de la vivienda de hasta 5 años pasa a ser la medida principal del cociente precio/coste
    # (compara obra reciente con coste de obra nueva); el valor tasado medio queda como sensibilidad. Reparto del atraso por banda.
    con = t[t.q_central_obra_nueva.notna() & (t.atraso_central > 0)]
    tot = t.loc[t.atraso_central > 0, "atraso_central"].sum()
    bq = pd.cut(con.q_central_obra_nueva, [0, BANDA_BAJA, UMBRAL_GG, 99], labels=["BAJO", "MEDIO", "ALTO"])
    cuota = 100 * con.groupby(bq, observed=False).atraso_central.sum() / con.atraso_central.sum()
    # K36 (equipo rojo, U): sensibilidad al coste de construcción (bajo y alto de COSTE_EJECUCION)
    cq = {}
    for ce in ("bajo", "alto"):
        qx = con.q_central_obra_nueva * COSTE_EJECUCION["central"] / COSTE_EJECUCION[ce]
        bx = pd.cut(qx, [0, BANDA_BAJA, UMBRAL_GG, 99], labels=["BAJO", "MEDIO", "ALTO"])
        cq[ce] = 100 * con.groupby(bx, observed=False).atraso_central.sum() / con.atraso_central.sum()
    for k_, txt in (("ALTO", "por encima de 1,25"), ("MEDIO", "entre 0,75 y 1,25"), ("BAJO", "por debajo de 0,75")):
        lo_, hi_ = min(cq["bajo"][k_], cq["alto"][k_], cuota[k_]), max(cq["bajo"][k_], cq["alto"][k_], cuota[k_])
        hecho(f"P6-ATRASO-CUOTA-Q-{k_}-OBRA-NUEVA", f"Parte del atraso de las provincias con dato que está en provincias con el valor tasado de la vivienda de hasta 5 años {txt} veces el coste mínimo",
              cuota[k_], lo_, hi_, "%", str(ANIO_PRECIO), f"{n} provincias con dato", fu_q + ["v5.1 T3 (atraso)"], "juicio experto (calibración)", "rango", "p6",
              "K36: min-max con el coste de construcción bajo y alto (1.100-1.645 €/m²); " + ", ".join(con.loc[bq == k_].sort_values("atraso_central", ascending=False).provincia.head(6)))
    hecho("P6-PROV-Q-MEDIO-OBRA-NUEVA", f"Provincias con el valor tasado de la vivienda de hasta 5 años ({ANIO_PRECIO}) entre 0,75 y 1,25 veces el coste mínimo con suelo",
          int(((t.q_central_obra_nueva >= BANDA_BAJA) & (t.q_central_obra_nueva <= UMBRAL_GG)).sum()), None, None, "provincias", str(ANIO_PRECIO), f"{n} provincias con dato", fu_q,
          "juicio experto (calibración)", "sin rango", "p6", "")
    hecho("P6-PROV-Q-N-OBRA-NUEVA", f"Provincias con valor tasado de la vivienda de hasta 5 años publicado ({ANIO_PRECIO})", n, None, None, "provincias", str(ANIO_PRECIO), "52 provincias",
          fu_q[:1], "hecho", "sin rango", "p6", "sin dato: " + ", ".join(t.loc[t.q_central_obra_nueva.isna()].provincia))
    hecho("P6-ATRASO-CUOTA-SIN-DATO-OBRA-NUEVA", "Parte del atraso total en provincias sin valor tasado de la vivienda de hasta 5 años", 100 * t.loc[t.q_central_obra_nueva.isna(), "atraso_central"].sum() / tot,
          None, None, "%", str(ANIO_PRECIO), "52 provincias", fu_q[:1] + ["v5.1 T3 (atraso)"], "juicio experto (calibración)", "sin rango", "p6", "")
    bajo_vt = t[(t.q_central < BANDA_BAJA) & (t.atraso_central > 0)]
    hecho("P1-ATRASO-CUOTA-Q-BAJO-VALENCIA", "Parte del atraso de las provincias con valor tasado medio por debajo de 0,75 veces el coste que corresponde a Valencia (cociente 0,75 o muy cerca)",
          100 * bajo_vt.loc[bajo_vt.cod_prov == "46", "atraso_central"].sum() / bajo_vt.atraso_central.sum(), None, None, "%", str(ANIO_PRECIO), "provincias con valor tasado por debajo de 0,75",
          fu_q + ["v5.1 T3 (atraso)"], "juicio experto (calibración)", "sin rango", "p1", "")


def informe_p6(r6: dict) -> list[str]:
    m = r6["mig"]
    L = ['<a id="p6"></a>', "## P6. Robustez: escenarios migratorios y precio de la vivienda reciente", "",
         "Hogares de cada escenario: los del escenario central del INE multiplicados por la población del escenario sobre la central (el tamaño medio del hogar "
         "no cambia entre escenarios; con saldo nulo, el envejecimiento haría caer menos los hogares de lo que indica este escalado).", "",
         "| Fuente | Escenario | Forma | Hogares nuevos 2026-2040 | Cierre con el triple | Brecha 2041 con el triple | Brecha 2041 al ritmo actual | Producción que cierra en 2041 |",
         "|---|---|---|---|---|---|---|---|"]
    for r in m.itertuples():
        L.append(f"| {r.fuente} | {r.escenario} | {r.forma} | {fmt(r.hogares_nuevos_2026_2040)} | {anio(r.anio_cierre_x3)} | {fmt(r4(r.brecha_2041_x3))} | "
                 f"{fmt(r4(r.brecha_2041_ritmo_actual))} | {fmt(r.prod_cierre_2041)} |")
    t = r6["prov"]
    L += ["", "Lectura: el año en que construir deja de ser la solución depende sobre todo del saldo migratorio. Con saldo bajo, el triple cierra la brecha antes de 2041; "
          "con saldo alto, no.", "",
          f"Precio de la vivienda reciente (libre de hasta 5 años, {ANIO_PRECIO}) sobre el coste mínimo con suelo: "
          f"{int((t.q_central_obra_nueva > UMBRAL_GG).sum())} provincias por encima de 1,25 y {int((t.q_central_obra_nueva < BANDA_BAJA).sum())} por debajo de 0,75, "
          f"de {int(t.q_central_obra_nueva.notna().sum())} con dato. La vivienda reciente se tasa más cara que el conjunto; la clasificación apenas cambia.", ""]
    return L


def anio(x) -> str:
    return "después de 2041" if x is None or pd.isna(x) else str(int(x))


def fmt(x, d=0):
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "—"
    s = f"{x:,.{d}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def informe(r1: dict, r2: dict, r4_: dict, r6: dict) -> None:
    E = ANIO_EPA
    L = ["# V19 · Cuándo deja de ser construir la solución, concentración territorial y límite del suelo (a posteriori, C4)", "",
         "Análisis a posteriori, contable y descriptivo, hecho después de ver los datos del proyecto. Capa C4. No estima efectos ni usa lenguaje causal. "
         "Provincias analizadas: las 52. Madrid se abrió por orden del autor el 5-12-2026 (V19.2) y las otras diez provincias reservadas en v6, "
         "el 6-12-2026 (docs/v19/aperturas_v6.json; holdout.excluir_sellados_v6_salvo_abiertas): la validación sellada v6 queda gastada. "
         f"Revisión V19.1 tras el panel crítico (docs/v19/critica/sintesis.md): EPA y valor tasado hasta {ANIO_PRECIO} (topes de sellado de V18); "
         "municipios de bloques sellados de V15 y V16 fuera.", "",
         '<a id="p1"></a>', "## P1. ¿Cuándo dejaría de ser construir la solución?", "",
         "**Criterio de cantidad (condición necesaria).** La brecha de stock se cierra cuando la producción acumulada iguala el atraso inicial (déficit "
         "2021-2025 y emancipación retrasada; v5.1) más los hogares nuevos que proyecta el INE y la reposición. Es una identidad contable: no dice qué "
         "pasaría con los precios, y la formación de hogares que proyecta el INE no reacciona a los precios.", "",
         "| Producción objetivo | Viviendas/año | Cierre, desde 2026 (atraso central) | Cierre con rampa | Atraso mínimo (desde 2026) | Atraso máximo (desde 2026) | Central menos vacías (desde 2026) |",
         "|---|---|---|---|---|---|---|"]
    nac = r1["nac"]
    for esc, mult in ESCENARIOS.items():
        x = nac[nac.escenario == esc]
        c = x[x.forma == "constante"].set_index("atraso")
        rp = x[x.forma == "rampa"].set_index("atraso")
        a = lambda df, s: anio(df.loc[s, "anio_cierre"])
        L.append(f"| {fmt(mult, 1)} veces la actual | {fmt(c.loc['central', 'produccion_objetivo'])} | {a(c, 'central')} | {a(rp, 'central')} | "
                 f"{a(c, 'min')} | {a(c, 'max')} | {a(c, 'central_menos_vacias')} |")
    L += ["", f"Rampa: la producción actual hasta {RAMPA_INICIO} (lo terminado en esos años ya está visado o en obra) y subida lineal hasta el objetivo en {RAMPA_FIN}.", "",
          "Niveles absolutos (la base de producción difiere entre fuentes: 83.700 al año en V17 con fin de obra de 2024-2025; unas 92.000 en 2025 según el "
          "Banco de España; 100.980 terminadas en 2024 según el Observatorio de Vivienda y Suelo):", "",
          "| Producción objetivo (viviendas/año) | Cierre, desde 2026 | Cierre con rampa |", "|---|---|---|"]
    ab = r1["absol"]
    for nivel in NIVELES_ABS:
        z = ab[ab.produccion_objetivo == nivel].set_index("forma")
        L.append(f"| {fmt(nivel)} | {anio(z.loc['constante', 'anio_cierre'])} | {anio(z.loc['rampa', 'anio_cierre'])} |")
    rej = r1["rej"]
    for forma in ("constante", "rampa"):
        g = rej[rej.forma == forma].anio_cierre
        L.append(f"\nRejilla de incertidumbre, triple {forma} ({len(g)} combinaciones de hogares x 0,8-1,2, reposición x 1-5 y atraso mínimo a máximo): "
                 f"cierre entre {anio(g.min())} y {anio(g.max() if g.notna().all() else None)}; {int(g.isna().sum())} combinaciones no cierran antes de 2041.")
    L += ["", f"Hogares nuevos proyectados por el INE: {fmt(r1['quinq']['2026-2030'])} en 2026-2030, {fmt(r1['quinq']['2031-2035'])} en 2031-2035 "
          f"y {fmt(r1['quinq']['2036-2040'])} en 2036-2040. Reposición anual (v5.1, central): {fmt(r1['R'])}. Producción actual (2024-2025, libres + protegidas): {fmt(r1['q_actual'])}. "
          f"El margen entre la producción actual y los hogares nuevos más la reposición en 2040 es de {fmt(r1['margen_flujo'])} viviendas: el año en que el flujo cae "
          "por debajo de la producción actual queda indeterminado.",
          "Producción anual constante que cierra la brecha central: " + "; ".join(f"a 1-1-{m}, {fmt(q)}" for m, q in r1["prod_cierre"].items()) + ".",
          "", f"**Criterio de precio.** Se compara el valor tasado medio de {ANIO_PRECIO} con el coste mínimo de producción de Glaeser y Gyourko (2018): "
          "(construcción + suelo) x 1,17, con el suelo en el 20 % de la suma. Construcción por contrata de 1.100 a 1.645 €/m² (central 1.375; juicio experto). "
          "Bandas del original: por debajo de 0,75, claramente por debajo del coste; de 0,75 a 1,25, el precio no es distinto del coste; por encima de 1,25, "
          "el precio supera el coste. El valor tasado medio mezcla obra nueva y usada y pueblos con capitales: es una aproximación al precio de la obra nueva.", "",
          "| Provincia | Atraso central | Producción/año 2021-2025 | Hogares nuevos 2026-2030 | Cierre al ritmo actual | Cierre x2 | Valor tasado (€/m²) | Precio/coste mínimo (central) | Situación |",
          "|---|---|---|---|---|---|---|---|---|"]
    t = r1["prov"].sort_values("atraso_central", ascending=False)
    for r in t.itertuples():
        c = lambda v: "ya cerrado" if v == 2025 else anio(v)
        L.append(f"| {r.provincia} | {fmt(r.atraso_central)} | {fmt(r.produccion_anual_2021_2025)} | {fmt(r.hogares_nuevos_2026_2030)} | {c(r.cierre_ritmo_actual)} | "
                 f"{c(r.cierre_x2)} | {fmt(r.valor_tasado)} | {fmt(r.q_central, 2)} | {r.situacion} |")
    mu = r1["mun"]
    L += ["", f"Municipios de más de 25.000 habitantes con dato (provincias analizadas, cruzados por código INE; {mu.attrs['fuera_v15_v16']} fuera por "
          f"estar en bloques sellados de V15 o V16 y {mu.attrs['sin_codigo']} sin código): {len(mu)}. " +
          "; ".join(f"{k}: {v}" for k, v in mu.situacion.value_counts().items()) + ". Detalle en p1_umbral_municipal.csv.",
          f"Parte del atraso provincial en provincias por debajo de 0,75: {fmt(r1['cuota_atraso_bajo'], 1)} %; en provincias por encima de 1,25: {fmt(r1['cuota_atraso_sobre'], 1)} %."]
    L += ["", '<a id="p2"></a>', "## P2. ¿Hay concentración del empleo y de la demanda?", "",
          f"Cinco provincias analizadas con más empleo en 2014: {', '.join(r2['top5'])}. Madrid, abierta en V19.2, entra en estas cuentas.", "",
          "| Periodo | Aumento del empleo nacional (miles) | De ello, en las cinco (miles) | Cuota del aumento, cinco (%) | Tres (%) | Diez (%) | Cuota de las cinco en el empleo al inicio (%) |",
          "|---|---|---|---|---|---|---|"]
    for r in r2["conc"].itertuples():
        L.append(f"| {r.periodo} | {fmt(r.crec_nacional_miles, 1)} | {fmt(r.crec_top5_miles, 1)} | {fmt(r.cuota_top5_del_crec_nacional, 1)} | "
                 f"{fmt(r.cuota_top3_del_crec_nacional, 1)} | {fmt(r.cuota_top10_del_crec_nacional, 1)} | {fmt(r.cuota_top5_del_empleo_inicial, 1)} |")
    ct = r2["cuota_top5"]
    L += ["", f"Cuota de esas cinco en el empleo nacional: {fmt(ct.loc[2002], 1)} % en 2002, {fmt(ct.loc[2007], 1)} % en 2007, {fmt(ct.loc[2014], 1)} % en 2014 "
          f"y {fmt(ct.loc[E], 1)} % en {E}. Sube en las expansiones y baja en las recesiones.", "",
          "Contraste de Gibrat (crecimiento anual del empleo sobre el log del empleo inicial; MCO y MCP ponderados por el empleo inicial, errores HC3). "
          "Pendiente positiva: las provincias con más empleo crecen más. La pendiente cambia con la ventana y el error de muestreo de la EPA en el "
          "empleo inicial la sesga hacia valores negativos.", "", "| Ventana | Pendiente (MCO) | IC95 | Pendiente ponderada | IC95 |", "|---|---|---|---|---|"]
    gb = r2["gibrat"]
    for v in gb.ventana.unique():
        a_ = gb[(gb.ventana == v) & ~gb.ponderada].iloc[0]
        w = gb[(gb.ventana == v) & gb.ponderada].iloc[0]
        L.append(f"| {v} | {fmt(a_.pendiente, 3)} | {fmt(a_.ic95_inf, 3)} a {fmt(a_.ic95_sup, 3)} | {fmt(w.pendiente, 3)} | {fmt(w.ic95_inf, 3)} a {fmt(w.ic95_sup, 3)} |")
    L += ["", f"Índice de disimilitud (parte del total que habría que reubicar para igualar los repartos): empleo nuevo 2021-{E} frente a vivienda nueva 2021-2025, "
          f"{fmt(r2['disim']['empleo_vs_vivienda'], 1)} %; hogares nuevos frente a vivienda nueva, {fmt(r2['disim']['hogares_vs_vivienda'], 1)} %; "
          f"empleo nuevo frente a hogares nuevos, {fmt(r2['disim']['empleo_vs_hogares'], 1)} %. Sin referencia de ruido muestral.", "",
          '<a id="p3"></a>', "## P3. ¿Cuándo terminaría el desequilibrio?", "",
          f"Cinco provincias analizadas con más déficit 2021-2025: {', '.join(r2['top5_def'])}. Su cuota en los hogares nuevos fue del "
          f"{fmt(r2['cuota_def_actual'], 1)} % en 2021-2025; el INE la proyecta en " +
          ", ".join(f"{fmt(v, 1)} % en {k}" for k, v in r2["cuota_def"].items()) + ". El INE reparte la inmigración futura con las cuotas provinciales de "
          "2021-2024 y las mantiene: la persistencia de la concentración en la proyección es en parte un supuesto del método, no un resultado.", "",
          "Lectura: la proyección no fecha el fin del desequilibrio territorial. Depende de dónde se cree el empleo, del transporte y del suelo.", "",
          '<a id="p4"></a>', "## P4. ¿Se agota el suelo?", "",
          f"Viviendas que habría que terminar en 2026-2040 para cerrar la brecha central a 1-1-2041: {fmt(r1['prod_cierre'][2041] * 15)}.",
          f"Solares (parcelas urbanas vacantes) en las provincias analizadas de territorio común: {fmt(r4_['var_solares_nac'], 1)} % entre 2012 y {r4_['a1']}. "
          f"Solares por cada mil hogares nuevos proyectados en 2026-2040: mediana provincial {fmt(r4_['solares_por_mil_mediana'])} "
          f"(percentiles 10 y 90: {fmt(r4_['solares_por_mil_q'][0])} y {fmt(r4_['solares_por_mil_q'][1])}). Un solar es una parcela, no un número de viviendas.",
          f"Precio del suelo urbano frente al valor tasado ({VENTANA_SUELO[0][0]}-{VENTANA_SUELO[0][1]} a {VENTANA_SUELO[1][0]}-{VENTANA_SUELO[1][1]}): "
          f"el suelo subió más que la vivienda en {r4_['n_suelo_sube_mas']} de {r4_['n_suelo']} provincias analizadas con dato. Es la señal económica de escasez "
          "de suelo (la parte del suelo en el precio crece), con una estadística de suelo ruidosa.", "",
          "| Provincia | Solares 2012 | Solares " + r4_["a1"] + " | Variación (%) | Solares por mil hogares nuevos | Suelo, variación (%) | Valor tasado, variación (%) |",
          "|---|---|---|---|---|---|---|"]
    for cod, r in r4_["tabla"].sort_values("solares_por_mil_hogares_nuevos").iterrows():
        L.append(f"| {r.provincia} | {fmt(r.solares_2012)} | {fmt(r['solares_' + r4_['a1']])} | {fmt(r.var_solares_pct, 1)} | {fmt(r.solares_por_mil_hogares_nuevos)} | "
                 f"{fmt(r.var_suelo_pct, 1)} | {fmt(r.var_valor_tasado_pct, 1)} |")
    L += [""] + informe_p6(r6)
    L += ["## Límites", "",
          f"- Todas las provincias selladas en v6 están abiertas (docs/v19/aperturas_v6.json); las cifras provinciales cubren {len(r1['prov'])} provincias ({int(r1['prov'].q_central.notna().sum())} con dato de precio), Madrid incluida. Los totales nacionales incluyen todas.",
          "- La proyección del INE no reacciona a los precios ni a la vivienda disponible; su caída de hogares nuevos depende sobre todo del supuesto migratorio.",
          "- El coste mínimo es una calibración (juicio experto) con fuentes sectoriales; el valor tasado mezcla obra nueva y usada (P6 lo repite con la vivienda de hasta 5 años).",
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
    r1["vt_nueva"] = valor_tasado_obra_nueva(p)
    r6 = p6(r1, nac_h)
    r1["mun"] = valor_tasado_municipal(p)
    r1["mun"].to_csv(OUT / "p1_umbral_municipal.csv", index=False)
    r2 = p2(p, epa, epa_nac, proy)
    r4_ = p4(p, proy)
    construir_hechos(r1, r2, r4_)
    hechos_p6(r6)
    (OUT / "hechos.json").write_text(json.dumps(HECHOS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    informe(r1, r2, r4_, r6)
    gb = r2["gibrat"]
    g0 = gb[(gb.ventana == f"2014-{ANIO_EPA}") & ~gb.ponderada].iloc[0]
    res = {"rama": "V19", "pregunta": "¿Cuándo deja de ser construir la solución? ¿Hay concentración del empleo y la demanda y cuándo terminaría? ¿Se agota el suelo?",
           "capa": "C4", "datos": ["INE 54562", "INE proyecciones 2026-2075", "EUROPOP2023", "INE EPA provincial", "MIVAU valor tasado", "MIVAU suelo urbano", "Catastro solares", "v5.1 T3", "V17 D3"], "N": len(p),
           "metodo": "calendario contable de la brecha de stock con rampa y rejilla; coste mínimo de Glaeser y Gyourko; cuotas, disimilitud y contraste de Gibrat; solares y precio del suelo",
           "estimacion": {f"gibrat_2014_{ANIO_EPA}": g0.pendiente}, "ic95": [g0.ic95_inf, g0.ic95_sup], "p_ajustado": None,
           "nivel_evidencia": "DESCRIPTIVO (a posteriori)",
           "diagnosticos": {"provincias_selladas_excluidas": sorted(set(holdout.provincias_selladas_v6()) - set(holdout.provincias_abiertas_v6())),
                            "provincias_abiertas_v6": holdout.provincias_abiertas_v6(), "anio_epa": ANIO_EPA, "anio_precio": ANIO_PRECIO,
                            "municipios_fuera_v15_v16": r1["mun"].attrs["fuera_v15_v16"]},
           "fuera_muestra": None, "notas": "a posteriori; capa C4; sin lenguaje causal; revisión V19.1 tras el panel crítico"}
    (OUT / "resultado.json").write_text(json.dumps(res, ensure_ascii=False, indent=1, default=float) + "\n", encoding="utf-8")
    print(f"V19: {len(HECHOS)} cifras -> {OUT.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
