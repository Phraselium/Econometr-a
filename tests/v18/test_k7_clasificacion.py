"""V19 K37 · regla K7 (docs/v18/decisiones.md, 2026-10-20): no existe «SUGESTIVO sin significación».

Un resultado con p tras Holm >= 0,10 y sin equivalencia (TOST) es NO CONCLUYENTE si supera I1-I5 y ASOCIACIÓN si no. Desde K37 la regla vale por defecto en los
dos clasificadores comunes (_e2e8_comun.clasificar y _e359_comun.clasificar) y se comprueba sobre todas las tablas publicadas de V18 y de la reestimación K37.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src" / "v18" / "estimacion"))
sys.path.insert(0, str(RAIZ / "src" / "v18"))
import _e2e8_comun as K  # noqa: E402
import _e359_comun as K3  # noqa: E402

TABLAS = sorted(list((RAIZ / "output" / "v18" / "estimacion").glob("*/tabla.csv")) + list((RAIZ / "output" / "v19" / "reestimacion_k37").glob("*/tabla.csv")))


def _sugestivo_sin_significacion(t: pd.DataFrame) -> pd.DataFrame:
    col = next((c for c in ("clase", "clasificacion_v18") if c in t.columns), None)
    if col is None or "p_holm" not in t.columns:
        return t.iloc[0:0]
    clase = t[col].fillna("").astype(str)
    p = pd.to_numeric(t["p_holm"], errors="coerce")
    return t[clase.str.startswith("SUGESTIVO") & ~clase.str.contains("nulo acotado") & (p >= 0.10)]


@pytest.mark.parametrize("tabla", TABLAS, ids=lambda p: f"{p.parent.parent.name}/{p.parent.name}")
def test_tablas_sin_sugestivo_no_significativo(tabla):
    malas = _sugestivo_sin_significacion(pd.read_csv(tabla, dtype=str))
    assert malas.empty, f"SUGESTIVO con p tras Holm >= 0,10 y sin equivalencia (K7): {malas.iloc[:, 0].tolist()}"


def test_hay_tablas():
    assert TABLAS, "no hay tablas de salida que comprobar"


def test_e2e8_k7_por_defecto():
    base = {"estimable": True, "coprincipal": False, "p_holm": 0.6, "coef": 0.01, "tost": {"equivalente": False}, "pretend_p": 0.5, "roth_ok": True,
            "placebo_fecha": {"p": 0.5, "coef": -0.001, "mismo_signo": False}, "placebo_resultado": "no disponible",
            "robustez": {"cambio_signo": False, "frac_mismo_signo": 1.0, "solape_ic": True}, "inferencia_banda": "apta", "topes": []}
    assert K.clasificar(base)["clase"] == "ASOCIACIÓN"
    assert K.clasificar({**base, "nulo_sin_sugestivo": False})["clase"] == "SUGESTIVO"
    assert K.clasificar({**base, "placebo_resultado": "pasa"})["clase"] == "NO CONCLUYENTE (sin potencia)"


def test_e2e8_placebo_de_fecha_no_aplicable():
    base = {"estimable": True, "coprincipal": False, "p_holm": 0.6, "coef": 0.01, "tost": {"equivalente": False}, "pretend_p": 0.5, "roth_ok": True,
            "placebo_fecha_no_aplica": True, "placebo_resultado": "pasa", "inferencia_banda": "apta", "topes": [],
            "robustez": {"cambio_signo": False, "frac_mismo_signo": 1.0, "solape_ic": True}}
    assert K.clasificar(base)["clase"] == "NO CONCLUYENTE (sin potencia)"
    sin_clave = {k: v for k, v in base.items() if k != "placebo_fecha_no_aplica"}
    assert K.clasificar(sin_clave)["clase"] == "ASOCIACIÓN"          # sin la clave y sin placebo de fecha: «no realizable», prueba débil


def test_e359_k7_por_defecto():
    base = {"estimable": True, "coprincipal": False, "p_holm": 0.6, "tost": {"equivalente": False}, "pretend_p": 0.5, "placebo_fecha_p": 0.5,
            "placebo_resultado_p": np.nan, "robustez": {"cambio_signo": False, "frac_mismo_signo": 1.0, "solape_ic": True}, "topes": []}
    assert K3.clasificar(base)["clase"] == "ASOCIACIÓN"
    assert K3.clasificar({**base, "nulo_sin_sugestivo": False})["clase"] == "SUGESTIVO"
    assert K3.clasificar({**base, "placebo_resultado_p": 0.5})["clase"] == "NO CONCLUYENTE (sin potencia)"


def test_robustez_incluye_b4_en_el_solapamiento():
    import e1_resultados as R
    v = [{"coef": 0.010, "ic95": (0.005, 0.015)}]
    b4_lejos = [{"coef": 0.050, "ic95": (0.040, 0.060), "nombre": "lejos"}]
    assert R.robustez(0.010, (0.005, 0.015), v, [])["solape_ic"] is True
    r = R.robustez(0.010, (0.005, 0.015), v, b4_lejos)
    assert r["solape_ic"] is False and not r["cambio_signo"]
    r = R.robustez(0.010, (0.005, 0.015), v, [{"coef": np.nan, "ic95": (np.nan, np.nan), "nombre": "VU"}, {"coef": -0.01, "ic95": (-0.02, 0.0), "nombre": "€/mes"}])
    assert r["b4_no_realizables"] == ["VU"] and r["b4_cambio_signo"] == ["€/mes"] and r["cambio_signo"]
