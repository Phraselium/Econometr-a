"""V19.2 · Cuartil Scimago del año de publicación de cada referencia (decisión del autor, 2026-12-05; K24).

Lee data/raw/v19/referencias/scimago_cuartiles_referencias.csv (extracto de las tablas anuales de Scimago descargadas a mano)
y rellena la columna cuartil_sjr de docs/v19/verificacion_referencias.csv:
- «Qn (SJR AAAA)» si hay tabla del año de publicación y la revista está indexada ese año;
- si no (año sin tabla en el proyecto, anterior a 1999 o 2026): cuartil SJR 2025 rotulado «aproximación» con el motivo
  (decisión del autor del 2026-12-05: no descargar más tablas);
- sin ISSN o revista no indexada en 2025: «cuartil no verificado».
Sin red. Escribe solo docs/v19/verificacion_referencias.csv.
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
EXTRACTO = RAIZ / "data/raw/v19/referencias/scimago_cuartiles_referencias.csv"
VERIF = RAIZ / "docs/v19/verificacion_referencias.csv"
ALCANCE_TERRITORIAL = "sin lectura de datos"   # solo bibliografía (Scimago y Crossref); guarda de fuga v6 de check_v17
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
        if not norm(r.issn):
            out.append("cuartil no verificado (sin ISSN en Crossref)")
            continue
        hit = []
        if a in anios:
            hit = [q[(a, i)] for i in norm(r.issn) if (a, i) in q.index]
        if hit:
            out.append(f"{sorted(hit)[0]} (SJR {a})")
            continue
        # Sin tabla del año (o revista no indexada ese año): SJR del último año disponible, rotulado como aproximación (decisión del autor)
        hit = [q[(ULTIMO_ANIO_SJR, i)] for i in norm(r.issn) if (ULTIMO_ANIO_SJR, i) in q.index]
        if hit:
            motivo = ("Scimago empieza en 1999" if a < PRIMER_ANIO_SJR else f"Scimago aún no publica {a}" if a > ULTIMO_ANIO_SJR
                      else f"sin tabla SJR {a} en el proyecto" if a not in anios else f"revista no indexada en SJR {a}")
            out.append(f"{sorted(hit)[0]} (aproximación: SJR {ULTIMO_ANIO_SJR}; {motivo})")
        else:
            out.append(f"cuartil no verificado (revista no indexada en SJR {ULTIMO_ANIO_SJR})")
    v["cuartil_sjr"] = out
    v.to_csv(VERIF, index=False, lineterminator="\n")
    print(pd.Series(out).str.split(" ").str[0].value_counts().to_string())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
