"""V19 · Controles de la ampliación a posteriori (sin red; solo lectura)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src"))
import holdout  # noqa: E402

OUT = RAIZ / "output" / "v19"


def test_hechos_c4_a_posteriori():
    h = json.loads((OUT / "hechos.json").read_text(encoding="utf-8"))
    assert h, "sin cifras V19"
    for x in h:
        assert x["id"].startswith("V19-")
        assert x["capa"] == "C4"
        assert "a posteriori" in x["nota"]
        assert x["tipo_rango"] in {"rango", "referencias", "sin rango"}


def test_sin_provincias_selladas():
    sel = set(holdout.provincias_selladas_v6())
    for f, col in (("p1_umbral_provincial.csv", "cod_prov"), ("p1_umbral_municipal.csv", "cod_prov")):
        d = pd.read_csv(OUT / f, dtype={col: str})
        assert not set(d[col].str.zfill(2)) & sel, f
    e = pd.read_csv(OUT / "p2_empleo_provincial.csv", dtype={"codigo": str})
    assert not set(e["codigo"].str.zfill(2)) & sel


def test_calendario_coherente():
    c = pd.read_csv(OUT / "p1_calendario_nacional.csv")
    cen = c[c.atraso == "central"].set_index("escenario")
    # más producción nunca deja más brecha a 2041
    b = cen.loc[["ritmo_actual", "x1_5", "x2", "x2_5", "x3"], "brecha_2041"].tolist()
    assert all(x >= y for x, y in zip(b, b[1:]))


def test_en_cifras_clave():
    ck = pd.read_csv(RAIZ / "output" / "v5" / "cifras_clave.csv")
    v = ck[ck.id.str.startswith("V19-")]
    h = json.loads((OUT / "hechos.json").read_text(encoding="utf-8"))
    assert len(v) == len(h)
    assert (v.capa == "C4").all()
    assert v.origen.str.startswith("output/v19/hechos.json:").all()
