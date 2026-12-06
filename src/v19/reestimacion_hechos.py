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
    k37 = k37_hechos(v18)
    h = [x for x in lista(OUT / "hechos.json") if not x["id"].startswith((PREF, PREF37))]
    (OUT / "hechos.json").write_text(json.dumps(h + nuevos + k37, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"reestimacion_hechos: {len(nuevos)} cifras {PREF}*, {len(k37)} cifras {PREF37}*")
    return 0


PREF37 = "V19-K37-"
SAL37 = OUT / "reestimacion_k37"


def k37_hechos(v18: dict) -> list[dict]:
    """V19 K37: cifras de los modelos reestimados con los bloques de V15/V16 abiertos (docs/v19/apertura_modelos_v15_v16.json) que
    cambian frente a lo vigente (K31 si existe; si no, V18). Las V18-* y V19-K31-* se conservan. La pasada de sensibilidad con las
    terminadas libres + protegidas no genera cifras (no cambia ninguna: sus especificaciones heredan NO ESTIMABLE)."""
    ruta = SAL37 / "comparacion.csv"
    if not ruta.exists():
        return []
    cmp_ = pd.read_csv(ruta)
    cmp_ = cmp_[(cmp_.pasada == "municipios V15/V16 abiertos") & cmp_.cambia.astype(bool) & cmp_.valor_k37.notna()]
    out = []
    for r in cmp_.itertuples():
        h = dict(next(x for x in lista(SAL37 / r.modulo / "hechos.json") if x["id"] == r.id))
        base = v18.get(r.id, {})
        clase = r.clase_k37                                # clase propia (K12), ya consolidada en comparacion.csv
        detalle = ""
        if r.id in CLASE_DECIDIDA_K37:
            clase, detalle = CLASE_DECIDIDA_K37[r.id]
        h["id"] = PREF37 + r.id.removeprefix("V18-")
        h["indicador"] = h["indicador"] + " · reestimada con los municipios de V15/V16 (V19 K37)"
        h["capa"] = "C4"
        h["clasificacion_v18"] = clase
        if detalle:
            h["clase_detalle"] = detalle
        h["tipo_rango"] = base.get("tipo_rango", h.get("tipo_rango", "sin rango"))
        h["fecha_dato"] = "2026-12-06"
        h["ficha"] = "output/v19/reestimacion_k37/comparacion.csv"
        ref = f"Referencia ({r.referencia}) = {fmt(r.valor_ref)}" + (" (otro indicador: estimabilidad, no coeficiente)" if r.clase_ref == "NO ESTIMABLE" and r.clase_k37 != "NO ESTIMABLE" else "")
        edic = (f" Con la regla anterior y la edición nueva de Incasòl (reproducción) = {fmt(r.valor_repro)}: efecto de la edición {fmt(r.efecto_edicion)}, de los municipios {fmt(r.efecto_municipios)}."
                if pd.notna(getattr(r, "valor_repro", float("nan"))) and r.modulo == "e2" and pd.notna(r.efecto_edicion) and abs(r.efecto_edicion) > 1e-9 else "")
        h["nota"] = ((detalle + ". ") if detalle else "") + (
            f"a posteriori (V19 K37, orden del autor del 2026-12-06): misma especificación que {r.id} con los bloques sellados de V15 y V16 "
            f"abiertos. {ref}; clase {r.clase_ref} → {clase}. Provisional hasta repetir la réplica independiente (I8) con esta muestra.{edic} " + str(h.get("nota", "")))
        out.append(h)
    sobran = sorted(x["id"] for x in out if x["clasificacion_v18"] == "SUGESTIVO" and x["id"] not in SUGESTIVO_PERMITIDO_K37)
    if sobran:
        raise SystemExit(f"K12 (V19 K37): cifras SUGESTIVO fuera de la lista permitida: {sobran}")
    return out


# Revisión independiente K37 (ronda 4): solo E2-R1 (y E1-R4 si el autor elige esa lectura) pueden llevar SUGESTIVO.
SUGESTIVO_PERMITIDO_K37 = {"V19-K37-E2-R1"}
# Decisiones del autor sobre clases con dos lecturas (K8 bis: la más prudente salvo orden distinta).
CLASE_DECIDIDA_K37 = {
    "V18-E1-R4": ("ASOCIACIÓN", "Clase por K8 bis (la lectura más prudente): el IC90 cabe en ±0,05 (efecto nulo acotado), pero aparecen dos pruebas débiles nuevas (Roth y signo de las variantes); confirmada por el autor el 2026-12-06"),
}


if __name__ == "__main__":
    raise SystemExit(main())
