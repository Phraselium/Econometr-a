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
import os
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


FILAS_B = OUT / "paso_b_filas.csv.gz"


def paso_b(con: duckdb.DuckDBPyConnection, corte: dict, overlay: Path) -> tuple[pd.DataFrame, list[dict]]:
    """Periodos nuevos (posteriores al último de la base y dentro del tope nuevo) de las claves de V18, tomados de una base
    reconstruida aparte con las descargas de data/raw/v19/actualizacion_20261205 (src/v19/paso_b_overlay.sh). Solo se añaden en
    las series (clave, desagregación y territorio) cuyo histórico común coincide EXACTAMENTE con la base; si el origen ha revisado
    el pasado, la serie se deja como estaba (sin costuras entre ediciones) y se anota. Todo en duckdb (la base no cabe en pandas)."""
    man = json.loads((RAIZ / "docs" / "v18" / "sellado_v18.json").read_text(encoding="utf-8"))
    t = corte["tope_nuevo"]
    claves = pd.DataFrame([k.split("|") for k in man["topes"] if not k.endswith("|D")], columns=["variable", "nivel", "frecuencia"])
    claves["tope"] = claves.frecuencia.map(t)
    con.register("claves", claves)
    con.execute(f"CREATE OR REPLACE VIEW ov AS SELECT o.*, c.tope FROM read_parquet('{overlay.as_posix()}') o "
                "JOIN claves c USING (variable, nivel, frecuencia)")
    s = "variable, nivel, frecuencia, coalesce(desagregacion, '') AS d, territorio_codigo"
    k = "variable, nivel, frecuencia, d, territorio_codigo"
    con.execute(f"""CREATE OR REPLACE TEMP TABLE bb AS SELECT {s}, periodo, valor FROM base
                    WHERE (variable, nivel, frecuencia) IN (SELECT (variable, nivel, frecuencia) FROM claves)""")
    con.execute(f"""CREATE OR REPLACE TEMP TABLE estado AS
        SELECT {k}, max(periodo) AS ult,
               bool_and(o_valor IS NULL OR o_valor = valor OR abs(o_valor - valor) / greatest(abs(valor), 1e-300) < {TOL}) AS igual,
               count(o_valor) AS n_comun
        FROM (SELECT b.*, o.valor AS o_valor FROM bb b LEFT JOIN (SELECT {s}, periodo, valor FROM ov) o USING ({k}, periodo))
        GROUP BY {k}""")
    filas = con.execute(f"""SELECT o.* EXCLUDE (tope), e.igual FROM ov o JOIN estado e
        ON o.variable = e.variable AND o.nivel = e.nivel AND o.frecuencia = e.frecuencia
           AND coalesce(o.desagregacion, '') = e.d AND o.territorio_codigo = e.territorio_codigo
        WHERE o.periodo > e.ult AND o.periodo <= o.tope AND e.n_comun > 0""").df()
    bien = filas[filas.igual].drop(columns=["igual"]).sort_values(["variable", "nivel", "frecuencia", "territorio_codigo", "periodo"]).reset_index(drop=True)
    rev = filas[~filas.igual]
    bien = bien.assign(metodo_dato=MARCA + " paso B: periodo nuevo de la edición de 2026-12-05; histórico común idéntico ("
                       + bien.metodo_dato.fillna("").astype(str) + ")")
    informe = []
    for (v, n, f), g in filas.groupby(["variable", "nivel", "frecuencia"]):
        gb, gr = g[g.igual], g[~g.igual]
        informe.append({"variable": v, "nivel": n, "frecuencia": f,
                        "periodos_nuevos": ";".join(sorted(gb.periodo.astype(str).unique())), "filas": int(len(gb)),
                        "territorios": int(gb.territorio_codigo.nunique()),
                        "series_revisadas_sin_anadir": int(gr[["desagregacion", "territorio_codigo"]].drop_duplicates().shape[0])})
    return bien, informe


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
    del h
    cols = [r[0] for r in con.execute("DESCRIBE base").fetchall()]
    a = a.reindex(columns=cols)
    # Paso B: se calcula con V19_OVERLAY_BASE (base reconstruida aparte) y se guarda; si no, se leen las filas guardadas

    inf_b = []
    if os.environ.get("V19_OVERLAY_BASE"):
        b, inf_b = paso_b(con, corte, Path(os.environ["V19_OVERLAY_BASE"]))
        OUT.mkdir(parents=True, exist_ok=True)
        b.reindex(columns=cols).to_csv(FILAS_B, index=False)
        pd.DataFrame(inf_b).to_csv(OUT / "anadidas_paso_b.csv", index=False)
    if FILAS_B.exists():
        b = pd.read_csv(FILAS_B, dtype={"territorio_codigo": str, "periodo": str, "desagregacion": str})
        b["desagregacion"] = b.desagregacion.fillna("")
    else:
        b = pd.DataFrame(columns=cols)
    a = pd.concat([a, b.reindex(columns=cols)], ignore_index=True)
    # guarda de fuga v6: no se añade ninguna fila de unidades selladas (salvo las provincias abiertas por el autor)
    a = pd.concat([holdout.excluir_sellados_v6_salvo_abiertas(g, "territorio_codigo", nv) for nv, g in a.groupby("nivel")], ignore_index=True)
    for c in ("muestra_sellada_v6", "posterior_prereg", "redistribuible"):
        a[c] = a[c].fillna(False).astype(bool)
    con.register("nuevas", a)
    tmp = HECHOS.with_suffix(".tmp.parquet")
    con.execute(f"COPY (SELECT * FROM base UNION ALL BY NAME SELECT * FROM nuevas) TO '{tmp.as_posix()}' (FORMAT parquet, COMPRESSION zstd)")
    con.close()
    tmp.replace(HECHOS)
    OUT.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(inf_a).to_csv(OUT / "anadidas.csv", index=False)
    marca_b = a.metodo_dato.astype(str).str.contains("paso B", regex=False)
    res = {"corte": corte["tope_nuevo"], "guarda": "sin filas de unidades selladas (holdout.excluir_sellados_v6_salvo_abiertas)",
           "paso_a": {"series": len(inf_a), "filas": int((~marca_b).sum())},
           "paso_b": {"filas": int(marca_b.sum()), "detalle": "anadidas_paso_b.csv"}}
    (OUT / "resumen.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"actualizacion: {len(a)} filas añadidas (paso A {int((~marca_b).sum())}; paso B {int(marca_b.sum())})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
