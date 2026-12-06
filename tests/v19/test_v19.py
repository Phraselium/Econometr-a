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
    """Ninguna provincia sellada en v6 salvo las abiertas por el autor y registradas (V19.2: Madrid)."""
    sel = set(holdout.provincias_selladas_v6()) - set(holdout.provincias_abiertas_v6())
    for f, col in (("p1_umbral_provincial.csv", "cod_prov"), ("p1_umbral_municipal.csv", "cod_prov")):
        d = pd.read_csv(OUT / f, dtype={col: str})
        assert not set(d[col].str.zfill(2)) & sel, f
    e = pd.read_csv(OUT / "p2_empleo_provincial.csv", dtype={"codigo": str})
    assert not set(e["codigo"].str.zfill(2)) & sel


def test_calendario_coherente():
    c = pd.read_csv(OUT / "p1_calendario_nacional.csv")
    for forma in ("constante", "rampa"):
        cen = c[(c.atraso == "central") & (c.forma == forma)].set_index("escenario")
        # más producción nunca deja más brecha a 2041
        b = cen.loc[["ritmo_actual", "x1_5", "x2", "x2_5", "x3"], "brecha_2041"].tolist()
        assert all(x >= y for x, y in zip(b, b[1:]))
    # la rampa nunca cierra antes que la producción constante con el mismo objetivo
    x = c[c.atraso == "central"].pivot(index="escenario", columns="forma", values="brecha_2041")
    assert (x.rampa >= x.constante).all()


def test_topes_de_sellado_v18():
    """V19.1 (K7): EPA y valor tasado no pasan del tope de sellado de V18. Municipios: sin bloques V15/V16
    salvo la apertura descriptiva que ordenó el autor (K34, docs/v19/apertura_municipios_v15_v16.json)."""
    from v18 import sellado
    e = pd.read_csv(OUT / "p2_empleo_provincial.csv")
    tope = int(sellado.tope("ocupados_epa", "provincia", "A"))
    anios = [int(c.split("_")[1]) for c in e.columns if c.startswith("ocupados_")]
    assert max(anios) <= tope
    m = pd.read_csv(OUT / "p1_umbral_municipal.csv", dtype={"cod_mun": str})
    assert not sellado.mascara_v15_v16_descriptiva(m.cod_mun, "municipio").any()
    if not sellado.v15_v16_abiertos_descriptivo():
        assert not sellado.mascara_v15_v16(m.cod_mun, "municipio").any()
    r = json.loads((OUT / "resultado.json").read_text(encoding="utf-8"))
    assert r["diagnosticos"]["anio_precio"] <= int(sellado.tope("valor_tasado", "provincia", "A"))


def test_bandas_glaeser_gyourko():
    """V19.1 (K8): el cociente usa el coste mínimo con suelo (x 1,25) y margen (x 1,17) y las bandas del original."""
    t = pd.read_csv(OUT / "p1_umbral_provincial.csv").dropna(subset=["q_central"])
    assert ((t.valor_tasado / t.q_central) / 1375.0).round(4).eq(round(1.25 * 1.17, 4)).all()
    assert (t.loc[t.q_central < 0.75, "situacion"].str.startswith("claramente por debajo")).all()
    assert (t.loc[t.q_central.between(0.75, 1.25), "situacion"].str.startswith("en torno al coste")).all()


def test_en_cifras_clave():
    ck = pd.read_csv(RAIZ / "output" / "v5" / "cifras_clave.csv")
    v = ck[ck.id.str.startswith("V19-")]
    h = json.loads((OUT / "hechos.json").read_text(encoding="utf-8"))
    assert len(v) == len(h)
    assert (v.capa == "C4").all()
    assert v.origen.str.startswith("output/v19/hechos.json:").all()


def test_apertura_madrid_registrada():
    """V19.2 (Madrid) y K33 (las otras diez, 2026-12-06): cada apertura consta en docs/v19/aperturas_v6.json y en el registro versionado."""
    assert holdout.provincias_abiertas_v6() == sorted(holdout.provincias_selladas_v6())
    reg = (RAIZ / "docs" / "v2" / "holdout_accesos.md").read_text(encoding="utf-8")
    assert all(f"apertura v6 provincia {p}" in reg for p in holdout.provincias_abiertas_v6())


def test_areas_sin_municipios_sellados():
    """V19.2: ningún municipio excluido entra en las sumas por área; las otras diez provincias selladas no aparecen."""
    m = pd.read_csv(OUT / "p5_municipios_area.csv", dtype={"cod_mun": str, "cod_prov": str})
    sel = set(holdout.provincias_selladas_v6()) - set(holdout.provincias_abiertas_v6())
    assert m.loc[m.cod_prov.isin(sel), "excluido"].all()
    a = pd.read_csv(OUT / "p5_areas.csv")
    usable = m[~m.excluido].groupby("area").size()
    assert (a.set_index("area").municipios == usable.reindex(a.area).values).all()


def test_escenarios_migratorios_ordenados():
    """V19.2 (K22): más saldo migratorio, más hogares nuevos y más producción para cerrar; el central coincide con P1."""
    m = pd.read_csv(OUT / "p6_escenarios_migratorios.csv")
    c = m[(m.fuente == "INE 2026-2075") & (m.forma == "constante")].set_index("escenario")
    orden = ["Saldo migratorio nulo", "Saldo migratorio bajo", "Central", "Saldo migratorio alto"]
    assert c.loc[orden, "hogares_nuevos_2026_2040"].is_monotonic_increasing
    assert c.loc[orden, "prod_cierre_2041"].is_monotonic_increasing
    h = {x["id"]: x for x in json.loads((OUT / "hechos.json").read_text(encoding="utf-8"))}
    assert abs(c.loc["Central", "prod_cierre_2041"] - h["V19-P1-PROD-CIERRE-2041"]["valor"]) < 1


def test_capacidad_siu_rango():
    """V19.2 (K21): el rango de capacidad del SIU va de la ejecución parcial a la densidad mayor."""
    h = {x["id"]: x for x in json.loads((OUT / "hechos.json").read_text(encoding="utf-8"))}
    s = h["V19-P5-SIU-PENDIENTES-6AREAS"]
    assert s["min"] < s["valor"] < s["max"]
    b = h["V19-P5-SIU-AREAS-BAJO-1"]
    assert b["min"] <= b["valor"] <= b["max"]
    # K35: cuatro cifras más con el subperiodo 2020-2025 (cuotas y viviendas por habitante nuevo)
    # K36: con los solares del Catastro (áreas bajo 1 y las tres mayores áreas)
    assert sum(k.startswith("V19-P5-") and not k.startswith("V19-P5-SIU-PENDIENTES-") for k in h) == 18
    assert h["V19-P5-SIU-AREAS-BAJO-1-CON-SOLARES"]["valor"] <= b["valor"]
    # K33: una cifra por cada una de las diez mayores áreas, además del total y del agregado de las seis
    assert sum(k.startswith("V19-P5-SIU-PENDIENTES-") for k in h) == 12
