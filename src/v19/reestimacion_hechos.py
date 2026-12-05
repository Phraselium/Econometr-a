"""V19 K31 · Cifras de la reestimación de V18 con el corte nuevo (docs/v19/apertura_corte.json) para cifras_clave.

Las cifras V18-* NO se sustituyen: son el resultado de V18 con su corte pre-registrado y siguen como estaban. Por cada cifra que cambia
en output/v19/reestimacion/comparacion.csv se añade a output/v19/hechos.json una cifra nueva V19-K31-<id sin «V18-»> con el valor
reestimado, su periodo, la misma unidad, capa (C4) y tipo de rango que la V18, y una nota con el valor anterior. Las que no cambian no
se duplican. Sin red; determinista. Lee solo ficheros versionados.
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
ALCANCE_TERRITORIAL = "lo que declare cada cifra V18 de origen (ya filtrada por sellado.filtrar y holdout.excluir_sellados_v6)"
OUT = RAIZ / "output" / "v19"
SAL = OUT / "reestimacion"
F6 = RAIZ / "output" / "v18" / "f6" / "hechos.json"
PREF = "V19-K31-"


def lista(ruta: Path) -> list[dict]:
    h = json.loads(ruta.read_text(encoding="utf-8"))
    return h if isinstance(h, list) else h.get("hechos", [])


def fmt(x: float) -> str:
    return f"{x:.4g}".replace(".", ",")


def main() -> int:
    cmp_ = pd.read_csv(SAL / "comparacion.csv")
    cambian = cmp_[cmp_.cambia.astype(bool)]
    v18 = {x["id"]: x for x in lista(F6)}
    nuevos = []
    for r in cambian.itertuples():
        k31 = next(x for x in lista(SAL / r.modulo / "hechos.json") if x["id"] == r.id)
        base = v18[r.id]
        h = dict(k31)
        h["id"] = PREF + r.id.removeprefix("V18-")
        h["indicador"] = k31["indicador"] + " · reestimada con datos hasta el corte nuevo (V19 K31)"
        h["capa"] = "C4"
        h["tipo_rango"] = base.get("tipo_rango", "sin rango")
        h["clasificacion_v18"] = k31.get("clasificacion_v18", base.get("clasificacion_v18"))
        h["fecha_dato"] = "2026-12-05"
        h["ficha"] = "output/v19/reestimacion/comparacion.csv"
        h["nota"] = (f"a posteriori (V19 K31, orden del autor del 2026-12-05): misma especificación que {r.id} con el corte de datos abierto "
                     f"(2025 anual, 2026T3 trimestral, 2026-09 mensual; solo periodos publicados y sin revisar el pasado). {r.id} = {fmt(r.valor_v18)} "
                     f"({base.get('periodo')}) se conserva como resultado de V18. Clasificación: {base.get('clasificacion_v18')} → {h['clasificacion_v18']}. "
                     + str(k31.get("nota", "")))
        nuevos.append(h)
    h = [x for x in lista(OUT / "hechos.json") if not x["id"].startswith(PREF)]
    (OUT / "hechos.json").write_text(json.dumps(h + nuevos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"reestimacion_hechos: {len(nuevos)} cifras {PREF}*")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
