"""V19.2 · Cuartil Scimago del año de publicación de cada referencia (decisión del autor, 2026-12-05; K24).

Lee data/raw/v19/referencias/scimago_cuartiles_referencias.csv (extracto de las tablas anuales de Scimago descargadas a mano)
y rellena la columna cuartil_sjr de docs/v19/verificacion_referencias.csv:
- «Qn (SJR AAAA)» si hay tabla del año de publicación;
- artículos de 2026: cuartil de 2025, rotulado «aproximación: SJR 2025» (Scimago aún no publica 2026);
- anteriores a 1999: «cuartil no disponible para el año de publicación» (Scimago empieza en 1999);
- resto: «cuartil no verificado (falta la tabla SJR AAAA)» o «… (revista no indexada en SJR AAAA)».
Sin red. Escribe solo docs/v19/verificacion_referencias.csv.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
EXTRACTO = RAIZ / "data/raw/v19/referencias/scimago_cuartiles_referencias.csv"
VERIF = RAIZ / "docs/v19/verificacion_referencias.csv"
PRIMER_ANIO_SJR = 1999
ULTIMO_ANIO_SJR = 2025


def norm(issn: str) -> list[str]:
    return [x.replace("-", "").strip().upper().zfill(8) for x in str(issn).split(";") if x.strip() and x.strip() != "nan"]


def main() -> int:
    s = pd.read_csv(EXTRACTO, dtype={"issn": str})
    s["issn"] = s.issn.str.upper().str.zfill(8)
    anios = set(s.anio_sjr.astype(int))
    q = s.dropna(subset=["sjr_best_quartile"]).drop_duplicates(["anio_sjr", "issn"]).set_index(["anio_sjr", "issn"]).sjr_best_quartile
    v = pd.read_csv(VERIF, dtype=str, keep_default_na=False)
    out = []
    for r in v.itertuples():
        if r.existe != "sí" or not r.anio:
            out.append("cuartil no verificado")
            continue
        a = int(r.anio)
        aprox = a > ULTIMO_ANIO_SJR
        a_sjr = ULTIMO_ANIO_SJR if aprox else a
        if a < PRIMER_ANIO_SJR:
            out.append("cuartil no disponible para el año de publicación (Scimago empieza en 1999)")
        elif not norm(r.issn):
            out.append("cuartil no verificado (sin ISSN en Crossref)")
        elif a_sjr not in anios:
            out.append(f"cuartil no verificado (falta la tabla SJR {a_sjr})")
        else:
            hit = [q[(a_sjr, i)] for i in norm(r.issn) if (a_sjr, i) in q.index]
            if not hit:
                out.append(f"cuartil no verificado (revista no indexada en SJR {a_sjr})")
            else:
                best = sorted(hit)[0]
                out.append(f"{best} (aproximación: SJR {a_sjr}; Scimago aún no publica {a})" if aprox else f"{best} (SJR {a_sjr})")
    v["cuartil_sjr"] = out
    v.to_csv(VERIF, index=False, lineterminator="\n")
    print(pd.Series(out).str.split(" ").str[0].value_counts().to_string())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
