"""V19 K40 (revisión del v15, cambios E4, E10 y E20 aprobados por el autor el 2026-12-08): sensibilidades del titular, sin estimación.

Reutiliza el calendario de src/v19/umbral_concentracion.py (mismas entradas, misma convención de cierre) y comprueba primero que reproduce
V19-P1-PROD-CIERRE-2041-RAMPA y V19-P1-CIERRE-X3-RAMPA-NO-CIERRA antes de escribir nada.
  E4  · rejilla de incertidumbre (la misma del triple gradual) con la cifra de titular: subida gradual hasta la producción que cierra en 2041;
  E10 · producción de 2026-2027 igual a los visados de dirección de obra nueva de 2024-2025 (lo ya visado), en vez de la producción actual;
  E20 · coste anual de construcción (sin suelo) de producir la cifra de titular, con el coste por vivienda de V19-P10-PEV-COSTE-VIVIENDA.
K41 (2026-12-09, decisiones delegadas por el autor: «Decide tú y sigue»), peticiones de árbitro de la ronda 5:
  R1 · sensibilidad del reparto de provincias por banda precio/coste al coste de construcción (1.100-1.645 €/m²) y a la cuota del suelo (15-30 %);
  R2 · qué supuesto mueve más el año de cierre del triple gradual (uno a uno, el resto en el central) y escenario sin la emancipación retrasada
       (comprobación de doble cómputo con la jefatura implícita en la proyección del INE).
Ejecutar con V19_SIN_CORTE=1, como umbral_concentracion.py. Añade V19-P11-* a output/v19/hechos.json. Sin red; determinista.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src"))
sys.path.insert(0, str(RAIZ / "src" / "v19"))
import umbral_concentracion as U  # noqa: E402

ALCANCE_TERRITORIAL = "nacional"
OUT = RAIZ / "output" / "v19"


def entradas():
    """Mismas entradas que p1() de umbral_concentracion.py (atraso, ΔH nacional, reposición, producción actual)."""
    p = U.provincias()
    _, nac_h = U.proyeccion_hogares(p)
    dHn = U.incrementos(nac_h)
    nn = pd.read_csv(RAIZ / "output/v5_1/T3/tablas/necesidad_nacional.csv")
    esc = pd.read_csv(RAIZ / "output/v17/d3/escenarios_produccion_5_10_anios.csv")
    q_actual = float(esc.produccion_actual_2024_2025.iloc[0]) + U.PROTEGIDAS_2024_2025
    A = {s: float(nn.loc[nn.componente == "A", s].iloc[0]) + U.HUECO_HOGARES for s in ("min", "central", "max")}
    A["central"] -= U.PROTEGIDAS_2021_2025 / 2
    A["max"] -= U.PROTEGIDAS_2021_2025
    R = float(nn.loc[nn.componente == "R", "central"].iloc[0]) / 10.0
    return A, dHn, R, q_actual


def rampa_base(q0: float, objetivo: float, anios) -> pd.Series:
    """Como U.rampa, pero con q0 (no la producción actual) en 2026-2027; la subida parte de q0."""
    return U.rampa(q0, objetivo, anios)


def objetivo_2041(A0: float, dHn: pd.Series, R: float, q0: float) -> float:
    anios = [a for a in dHn.index if a <= 2040]
    lo, hi = q0, q0 * 10
    for _ in range(80):
        mid = (lo + hi) / 2
        g = A0 + dHn.loc[anios].sum() + R * len(anios) - rampa_base(q0, mid, anios).sum()
        lo, hi = (lo, mid) if g <= 0 else (mid, hi)
    return hi


def main() -> int:
    if os.environ.get("V19_SIN_CORTE") != "1":
        print("k40_sensibilidades: ejecutar con V19_SIN_CORTE=1 (las mismas entradas que umbral_concentracion.py)")
        return 1
    ck = pd.read_csv(RAIZ / "output/v5/cifras_clave.csv").set_index("id")
    A, dHn, R, q = entradas()
    # comprobación: reproduce el titular y el recuento del triple gradual publicados
    obj = objetivo_2041(A["central"], dHn, R, q)
    assert abs(obj - ck.loc["V19-P1-PROD-CIERRE-2041-RAMPA", "valor"]) < 1, (obj, ck.loc["V19-P1-PROD-CIERRE-2041-RAMPA", "valor"])
    rej3 = [U.calendario(A[s], dHn * fh, R * fr, U.rampa(q, 3 * q, dHn.index))[0] for fh in U.F_HOGARES for fr in U.F_REPOSICION for s in ("min", "central", "max")]
    pct3 = 100 * sum(r is None for r in rej3) / len(rej3)
    assert abs(pct3 - ck.loc["V19-P1-CIERRE-X3-RAMPA-NO-CIERRA", "valor"]) < 0.01, pct3
    # E4: rejilla con la cifra de titular, y su sensibilidad a cómo se construye la rejilla (mismas variantes que K35)
    alt = {}
    for nombre, frs, ats in (("principal", U.F_REPOSICION, ("min", "central", "max")), ("reposicion_0_1_2", (0.0, 1.0, 2.0), ("min", "central", "max")),
                             ("reposicion_1_2_3", (1.0, 2.0, 3.0), ("min", "central", "max")), ("solo_atraso_central", U.F_REPOSICION, ("central",))):
        res = [U.calendario(A[s], dHn * fh, R * fr, U.rampa(q, obj, dHn.index))[0] for fh in U.F_HOGARES for fr in frs for s in ats]
        alt[nombre] = 100 * sum(r is None for r in res) / len(res)
    pd.DataFrame([{"rejilla": k, "pct_sin_cierre": v} for k, v in alt.items()]).to_csv(OUT / "p11_rejilla_titular.csv", index=False)
    U.HECHOS.clear()
    U.hecho("P11-TITULAR-NO-CIERRA", "Combinaciones de supuestos en que la cifra de titular (subida gradual hasta la producción que cierra en 2041) no cierra la brecha a 1-1-2041",
            alt["principal"], min(alt.values()), max(alt.values()), "% de la rejilla", "2026-2041", "España", ["INE, proyección de hogares", "cálculo del estudio"],
            "juicio experto (calibración)", "rango", "p11",
            "misma rejilla que V19-P1-CIERRE-X3-RAMPA-NO-CIERRA (hogares ×0,8/1/1,2; reposición ×1/3/5; atraso mín./central/máx.); recuento sin ponderar, no una probabilidad; "
            "min y max: según cómo se construye la rejilla")
    # E10: lo ya visado en 2024-2025 como producción de 2026-2027
    a7 = pd.read_csv(OUT / "p7_series_anuales.csv").set_index("anio")
    q_vis = float(a7.loc[[2024, 2025], "visados"].mean())
    cierre_x3_vis = U.calendario(A["central"], dHn, R, rampa_base(q_vis, 3 * q, dHn.index))[0]
    obj_vis = objetivo_2041(A["central"], dHn, R, q_vis)
    U.hecho("P11-VISADOS-2024-2025", "Viviendas con visado de dirección de obra nueva, media anual 2024-2025", q_vis, None, None, "viviendas/año", "2024-2025", "España",
            ["MIVAU, visados de dirección de obra nueva (Colegios de Aparejadores)"], "hecho", "sin rango", "p11", "incluye libres y protegidas; no todo visado acaba en vivienda terminada")
    U.hecho("P11-CIERRE-X3-RAMPA-VISADOS", "Año a cuyo 1 de enero la brecha central está cerrada con el triple gradual si en 2026-2027 se termina lo visado en 2024-2025",
            cierre_x3_vis if cierre_x3_vis is not None else 2042, None, None, "año (a 1 de enero)", "2026-2041", "España", ["MIVAU (visados)", "INE (hogares)", "cálculo del estudio"],
            "juicio experto (calibración)", "sin rango", "p11", "cota optimista: supone que todo lo visado se termina en dos años; frente a V19-P1-CIERRE-X3-RAMPA")
    U.hecho("P11-PROD-CIERRE-2041-RAMPA-VISADOS", "Producción anual desde 2031 que cierra la brecha central a 1-1-2041 si en 2026-2027 se termina lo visado en 2024-2025",
            obj_vis, None, None, "viviendas/año", "2031-2040", "España", ["MIVAU (visados)", "INE (hogares)", "cálculo del estudio"], "juicio experto (calibración)", "sin rango", "p11",
            "frente a V19-P1-PROD-CIERRE-2041-RAMPA")
    # E20: coste anual de construir la cifra de titular (sin suelo)
    cv = ck.loc["V19-P10-PEV-COSTE-VIVIENDA"]
    U.hecho("P11-COSTE-TITULAR-ANUAL", "Coste anual de construcción (sin suelo ni urbanización) de la producción de titular desde 2031",
            obj * cv.valor / 1e6, obj * cv["min"] / 1e6, obj * cv["max"] / 1e6, "millones de euros/año", "2031-2040", "España",
            ["cálculo del estudio con V19-P1-PROD-CIERRE-2041-RAMPA y V19-P10-PEV-COSTE-VIVIENDA"], "calibracion", "rango", "p11",
            "euros de 2024 (coste por contrata de 90 m²); escala, no previsión; lo pagan sobre todo los compradores y promotores, no el presupuesto público")
    # R2: uno a uno, el resto en el central (año a cuyo 1 de enero está cerrada; 2042 = no cierra en 2041)
    def anio(A0, fh=1.0, fr=1.0, a2=0.0):
        r = U.calendario(A0 - a2, dHn * fh, R * fr, U.rampa(q, 3 * q, dHn.index))[0]
        return 2042 if r is None else int(r)
    central = anio(A["central"])
    assert central == int(ck.loc["V19-P1-CIERRE-X3-RAMPA", "valor"]), central
    fu_r2 = ["INE (hogares)", "MIVAU (terminadas)", "cálculo del estudio"]
    nota_r2 = "triple gradual; uno a uno, el resto de supuestos en el central; 2042 = no cierra en 2041"
    oat = {"HOGARES": [anio(A["central"], fh=f) for f in U.F_HOGARES], "REPOSICION": [anio(A["central"], fr=f) for f in U.F_REPOSICION],
           "ATRASO": [anio(A[s_]) for s_ in ("min", "central", "max")]}
    etiq = {"HOGARES": "hogares del INE ×0,8 a ×1,2", "REPOSICION": "reposición ×1 a ×5", "ATRASO": "atraso mínimo a máximo"}
    for k, v in oat.items():
        U.hecho(f"P11-OAT-{k}", f"Año de cierre del triple gradual según {etiq[k]} (uno a uno)", central, min(v), max(v), "año (a 1 de enero)", "2026-2041", "España",
                fu_r2, "juicio experto (calibración)", "rango", "p11", nota_r2)
    a2 = float(ck.loc["E-B1-A2", "valor"])
    U.hecho("P11-CIERRE-X3-RAMPA-SIN-EMANCIPACION", "Año de cierre del triple gradual si se quita del atraso la emancipación retrasada (cota del posible doble cómputo con la jefatura del INE)",
            anio(A["central"], a2=a2), None, None, "año (a 1 de enero)", "2026-2041", "España", fu_r2, "juicio experto (calibración)", "sin rango", "p11",
            "atraso central menos E-B1-A2; frente a V19-P1-CIERRE-X3-RAMPA")
    # R1: reparto por banda según el coste y la cuota del suelo (cociente = valor tasado de hasta 5 años / coste mínimo con suelo)
    t = pd.read_csv(OUT / "p1_umbral_provincial.csv")
    qb = t.q_central_obra_nueva.dropna()
    filas = []
    for coste in (1100.0, 1375.0, 1645.0):
        for suelo in (0.15, 0.20, 0.25, 0.30):
            qq = qb * (U.COSTE_EJECUCION["central"] / coste) * ((1 - suelo) / (1 - 0.20))
            filas.append({"coste": coste, "suelo": suelo, "alto": int((qq > U.UMBRAL_GG).sum()), "bajo": int((qq < U.BANDA_BAJA).sum())})
    sens = pd.DataFrame(filas)
    sens.to_csv(OUT / "p11_bandas_sensibilidad.csv", index=False)
    cen = sens[(sens.coste == 1375.0) & (sens.suelo == 0.20)].iloc[0]
    assert int(cen.alto) == int(ck.loc["V19-P6-PROV-Q-SOBRE-GG-OBRA-NUEVA", "valor"]) and int(cen.bajo) == int(ck.loc["V19-P6-PROV-Q-BAJO-075-OBRA-NUEVA", "valor"])
    fu_r1 = ["MIVAU valor tasado de la vivienda libre de hasta 5 años 2024", "UVE, IVE y APCE (costes)", "Glaeser y Gyourko (2018)"]
    for b, txt in (("alto", "por encima de 1,25"), ("bajo", "por debajo de 0,75")):
        U.hecho(f"P11-BANDA-{b.upper()}-SENS", f"Provincias con el cociente precio/coste {txt} según el coste de construcción (1.100-1.645 €/m²) y la cuota del suelo (15-30 %)",
                int(cen[b]), int(sens[b].min()), int(sens[b].max()), "provincias", "2024", f"{len(qb)} provincias con dato", fu_r1, "juicio experto (calibración)", "rango", "p11",
                "coste único nacional; sin costes por provincia (no hay fuente primaria); tabla en p11_bandas_sensibilidad.csv")
    nuevos = list(U.HECHOS)
    h = [x for x in json.loads((OUT / "hechos.json").read_text(encoding="utf-8")) if not x["id"].startswith("V19-P11-")]
    (OUT / "hechos.json").write_text(json.dumps(h + nuevos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for x in nuevos:
        print(x["id"], round(x["valor"], 1), x["min"], x["max"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
