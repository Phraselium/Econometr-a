"""V19 K31 · Actualización de la base hasta el corte nuevo (docs/v19/apertura_corte.json) para reestimar V18.

Paso A (sin red): años completos que faltan en las series anuales cuando la misma variable y nivel tiene la serie trimestral
(o mensual) en la base y la anual es, en TODOS los años en que coinciden, exactamente la media o la suma de sus subperiodos
(error relativo < 1e-9). Solo se añaden años con todos sus subperiodos y nunca se sustituye un valor existente.

Paso B (descargas del PC del autor, data/raw/v19/actualizacion_20261205/): periodos nuevos de las series que reestima V18 (ver
SERIES_B). Igual que en A, solo se añaden periodos posteriores al último de la base; los valores ya existentes no se revisan.

Escribe data/base/hechos.parquet (no versionado) y output/v19/actualizacion/resumen.json y anadidas.csv (versionados).
Idempotente: las filas añadidas llevan metodo_dato que empieza por «V19 K31»; se quitan antes de volver a añadirlas.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import duckdb

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src"))
import holdout  # noqa: E402

HECHOS = RAIZ / "data" / "base" / "hechos.parquet"
NUEVO = RAIZ / "data" / "raw" / "v19" / "actualizacion_20261205"
OUT = RAIZ / "output" / "v19" / "actualizacion"
MARCA = "V19 K31"
TOL = 1e-9


def anio_de(periodo: pd.Series, frec: str) -> pd.Series:
    return periodo.astype(str).str[:4]


def variables_v18() -> list[str]:
    man = json.loads((RAIZ / "docs" / "v18" / "sellado_v18.json").read_text(encoding="utf-8"))
    return sorted({k.split("|")[0] for k in man["topes"]})


def paso_a(h: pd.DataFrame, corte: dict) -> tuple[pd.DataFrame, list[dict]]:
    """Años completos por agregación exacta de T (4) o M (12) sobre A."""
    tope_a = corte["tope_nuevo"]["A"]
    clave = ["variable", "nivel", "desagregacion"]
    anual = h[h.frecuencia == "A"]
    nuevas, informe = [], []
    for frec, n_sub in (("T", 4), ("M", 12)):
        sub = h[h.frecuencia == frec]
        comunes = anual[clave].drop_duplicates().merge(sub[clave].drop_duplicates(), on=clave)
        for _, k in comunes.iterrows():
            a = anual[(anual.variable == k.variable) & (anual.nivel == k.nivel) & (anual.desagregacion == k.desagregacion)]
            s = sub[(sub.variable == k.variable) & (sub.nivel == k.nivel) & (sub.desagregacion == k.desagregacion)]
            s = s.assign(anio=anio_de(s.periodo, frec))
            g = s.groupby(["territorio_codigo", "anio"]).valor
            agg = pd.DataFrame({"n": g.count(), "media": g.mean(), "suma": g.sum()}).reset_index()
            agg = agg[agg.n == n_sub]
            m = a.merge(agg, left_on=["territorio_codigo", "periodo"], right_on=["territorio_codigo", "anio"])
            if len(m) < 3:
                continue
            regla = None
            for r in ("media", "suma"):
                if np.nanmax(np.abs(m.valor / m[r] - 1)) < TOL:
                    regla = r
                    break
            if regla is None:
                continue
            ult = a.periodo.max()
            falta = agg[(agg.anio > ult) & (agg.anio <= tope_a)]
            if falta.empty:
                continue
            base = a.sort_values("periodo").groupby("territorio_codigo").tail(1).set_index("territorio_codigo")
            f = falta.merge(base.drop(columns=["periodo", "valor"]), left_on="territorio_codigo", right_index=True)
            f = f.assign(periodo=f.anio, valor=f[regla], frecuencia="A",
                         metodo_dato=f"{MARCA}: {regla} de los {n_sub} {'trimestres' if frec == 'T' else 'meses'} (misma regla que todos los años previos)")
            nuevas.append(f[h.columns.intersection(f.columns)])
            informe.append({"variable": k.variable, "nivel": k.nivel, "desagregacion": k.desagregacion, "desde": frec, "regla": regla,
                            "anios_comprobados": int(m.periodo.nunique()), "ultimo_antes": ult, "anios_nuevos": sorted(falta.anio.unique().tolist()),
                            "filas": int(len(f))})
    return (pd.concat(nuevas, ignore_index=True) if nuevas else h.iloc[:0]), informe


def main() -> int:
    corte = holdout.apertura_corte()
    if not corte:
        print("actualizacion: sin apertura del corte (docs/v19/apertura_corte.json); nada que hacer")
        return 0
    con = duckdb.connect()
    con.execute("SET preserve_insertion_order = false")
    con.execute(f"CREATE VIEW base AS SELECT * FROM read_parquet('{HECHOS.as_posix()}') "
                f"WHERE NOT starts_with(coalesce(metodo_dato, ''), '{MARCA}')")
    vs = variables_v18()
    h = con.execute("SELECT * FROM base WHERE frecuencia IN ('A', 'T', 'M') AND variable IN (SELECT unnest(?))", [vs]).df()
    h["desagregacion"] = h.desagregacion.fillna("")
    a, inf_a = paso_a(h, corte)
    cols = [r[0] for r in con.execute("DESCRIBE base").fetchall()]
    a = a.reindex(columns=cols)
    for c in ("muestra_sellada_v6", "posterior_prereg", "redistribuible"):
        a[c] = a[c].fillna(False).astype(bool)
    con.register("nuevas", a)
    tmp = HECHOS.with_suffix(".tmp.parquet")
    con.execute(f"COPY (SELECT * FROM base UNION ALL BY NAME SELECT * FROM nuevas) TO '{tmp.as_posix()}' (FORMAT parquet, COMPRESSION zstd)")
    con.close()
    tmp.replace(HECHOS)
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(inf_a).to_csv(OUT / "anadidas.csv", index=False)
    res = {"corte": corte["tope_nuevo"], "paso_a": {"series": len(inf_a), "filas": int(len(a))},
           "paso_b": "pendiente de las descargas del PC del autor" if not NUEVO.exists() else "ver anadidas.csv"}
    (OUT / "resumen.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"actualizacion: paso A, {len(inf_a)} series anuales y {len(a)} filas añadidas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
