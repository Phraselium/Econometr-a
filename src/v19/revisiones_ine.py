"""V19 · P8. Revisiones de la ECP del INE adoptadas en el informe ejecutivo (a posteriori, capa C4, sin estimación).

Qué hace: el 2026-12-05 el INE publica una edición revisada de la Estadística Continua de Población. El autor decidió
adoptarla (K29). Este módulo recalcula, con la misma identidad contable de V17-D3, las tres cifras demográficas que usa el
informe ejecutivo:
  - V19-P8-POB-CRECIMIENTO: población residente 1-1-2015 a 1-1-2026 (ECP320).
  - V19-P8-RESIDUO-MIGRACION: crecimiento menos saldo vegetativo acumulado 2015-2025 (V17-D3-SV-ACUMULADO, sin cambios).
  - V19-P8-RESIDUO-PESO: peso del residuo en el crecimiento.
  - V19-P8-HOGARES-CAMBIO-2021-2026: hogares en viviendas familiares 1-1-2021 a 1-1-2026 (ECP355533).
Las cifras V17-D3 quedan en cifras_clave con la edición anterior (ERRATA, 2026-12-05).

Lee data/raw/v19/ine_revisiones_20261205/revisiones.csv (extracto literal con URL y sha256 de los JSON originales) y
output/v17/d3/hechos.json. Respeta el tope de sellado de V18 (nada posterior a 1-1-2026). Escribe V19-P8-* en
output/v19/hechos.json y una sección P8 en output/v19/informe.md. Sin red; determinista.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src" / "v19"))
import umbral_concentracion as U  # noqa: E402

ALCANCE_TERRITORIAL = "nacional"   # solo series nacionales (guarda de fuga v6 de check_v17)
OUT = RAIZ / "output" / "v19"
RAW = RAIZ / "data" / "raw" / "v19" / "ine_revisiones_20261205" / "revisiones.csv"
TOPE = "2026-01-01"   # 1-1-2026: el último stock de la ECP dentro del tope de sellado de V18 (2026T1)


def v17(id_: str) -> dict:
    return next(x for x in json.loads((RAIZ / "output" / "v17" / "d3" / "hechos.json").read_text(encoding="utf-8")) if x["id"] == id_)


def main() -> int:
    U.HECHOS.clear()
    r = pd.read_csv(RAW, dtype={"fecha": str})
    assert (r.fecha <= TOPE).all(), "revisiones.csv trae registros posteriores al tope de sellado"
    val = r.set_index(["serie", "fecha"]).valor
    p0, p1 = val[("ECP320", "2015-01-01")], val[("ECP320", "2026-01-01")]
    h0, h1 = val[("ECP355533", "2021-01-01")], val[("ECP355533", "2026-01-01")]
    sv = v17("V17-D3-SV-ACUMULADO")["valor"]
    dpob, resid, dhog = p1 - p0, (p1 - p0) - sv, h1 - h0
    viejo = {k: v17(f"V17-D3-{k}")["valor"] for k in ("POB-CRECIMIENTO", "RESIDUO-MIGRACION", "HOGARES-CAMBIO-2021-2026")}
    fu_p = ["INE, Estadística Continua de Población, edición vigente el 2026-12-05 (serie ECP320, tabla 56934)",
            "INE, Movimiento Natural de la Población (saldo vegetativo, V17-D3-SV-ACUMULADO)"]
    fu_h = ["INE, Estadística Continua de Población, edición vigente el 2026-12-05 (serie ECP355533, tabla 60131)"]
    U.hecho("P8-POB-CRECIMIENTO", "Crecimiento de la población residente (ECP revisada), 1-1-2015 a 1-1-2026", dpob, None, None, "personas",
            "1-1-2015 a 1-1-2026", "España", fu_p[:1], "OF", "sin rango", "p8",
            f"1-1-2015 = {U.fmt(p0)}; 1-1-2026 = {U.fmt(p1)}; sustituye a V17-D3-POB-CRECIMIENTO ({U.fmt(viejo['POB-CRECIMIENTO'])}, edición anterior)")
    U.hecho("P8-RESIDUO-MIGRACION", "Crecimiento no explicado por el saldo vegetativo (saldo migratorio exterior neto y ajustes estadísticos), ECP revisada",
            resid, None, None, "personas", "2015-2025", "España", fu_p, "hecho", "sin rango", "p8",
            f"identidad contable: ΔPoblación − saldo vegetativo ({U.fmt(sv)}); sustituye a V17-D3-RESIDUO-MIGRACION ({U.fmt(viejo['RESIDUO-MIGRACION'])})")
    U.hecho("P8-RESIDUO-PESO", "Peso del residuo migratorio (más ajustes) en el crecimiento de la población, ECP revisada", 100 * resid / dpob, None, None,
            "% del crecimiento (puede superar 100)", "2015-2025", "España", fu_p, "hecho", "sin rango", "p8",
            "supera el 100 % porque el saldo vegetativo es negativo")
    U.hecho("P8-HOGARES-CAMBIO-2021-2026", "Variación del número de hogares en viviendas familiares (ECP revisada)", dhog, None, None, "hogares",
            "1-1-2021 a 1-1-2026", "España", fu_h, "OF", "sin rango", "p8",
            f"1-1-2021 = {U.fmt(h0)}; 1-1-2026 = {U.fmt(h1)}; sustituye a V17-D3-HOGARES-CAMBIO-2021-2026 ({U.fmt(viejo['HOGARES-CAMBIO-2021-2026'])})")

    nuevos = list(U.HECHOS)
    h = [x for x in json.loads((OUT / "hechos.json").read_text(encoding="utf-8")) if not x["id"].startswith("V19-P8-")]
    (OUT / "hechos.json").write_text(json.dumps(h + nuevos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    L = ["", '<a id="p8"></a>', "## P8. Revisiones de la ECP adoptadas (INE, 2026-12-05)", "",
         "Descriptivo (C4), sin estimación. El INE revisó la población a 1-1-2026 y los hogares de la ECP; el autor adoptó la edición "
         "vigente el 2026-12-05 (docs/v19/decisiones.md, K29; ERRATA.md). Nada posterior a 1-1-2026 (tope de sellado de V18).", "",
         f"- Población 1-1-2015 a 1-1-2026: +{U.fmt(dpob)} (antes +{U.fmt(viejo['POB-CRECIMIENTO'])}).",
         f"- Saldo vegetativo 2015-2025: {U.fmt(sv)} (sin cambios); residuo migratorio y ajustes: +{U.fmt(resid)} (antes +{U.fmt(viejo['RESIDUO-MIGRACION'])}).",
         f"- Hogares 1-1-2021 a 1-1-2026: +{U.fmt(dhog)} (antes +{U.fmt(viejo['HOGARES-CAMBIO-2021-2026'])}).",
         "", "Ninguna lectura ni veredicto cambia; el documento final 2.0 conserva la edición anterior hasta que se regenere."]
    inf = (OUT / "informe.md").read_text(encoding="utf-8")
    cuerpo, lim = (inf.split("\n## Límites", 1) + [""])[:2]
    cuerpo = cuerpo.split('\n<a id="p8"></a>')[0].rstrip("\n")
    (OUT / "informe.md").write_text(cuerpo + "\n".join(L) + "\n\n## Límites" + (lim if lim else "\n"), encoding="utf-8")
    print(f"V19 P8: {len(nuevos)} cifras; población +{dpob:,.0f}; residuo +{resid:,.0f}; hogares +{dhog:,.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
