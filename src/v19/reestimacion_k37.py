"""V19 K37 · Reestimación de los modelos de V18 afectados por los cambios del 2026-12-06 y comparación con lo vigente.

Dos cambios, por orden del autor:
  1. Bloques sellados de V15 y V16 abiertos también para los modelos (docs/v19/apertura_modelos_v15_v16.json; sellado.mascara_v15_v16
     y sellado.filtrar dejan de excluirlos). Afecta a los módulos con unidades municipales, de distrito o de sección: E1, E3, E4/E10-E12,
     E5 (solares del Catastro por municipio), E6 y E8 (E8-A2 municipal). E2 (Incasòl, no redistribuible) solo se puede rehacer en el PC
     del autor. E7 y F son provinciales o nacionales: no cambian.
  2. Viviendas terminadas = libres + protegidas (producción de referencia del informe desde K34). En los modelos solo aparecen como
     variantes (E3-R1q-v1, E3-R2q-v1, E5-R1-v6; el resultado principal es la obra libre iniciada): se estiman como SENSIBILIDAD con
     V19_TERMINADAS_TOTAL=1 en una pasada aparte, sin sustituir la especificación pre-registrada.

Referencia de comparación: la reestimación de K31 (output/v19/reestimacion/<e>) si existe; si no, V18 (output/v18/estimacion/<e>).
Salidas: output/v19/reestimacion_k37/{<e>/, terminadas/<e>/, comparacion.csv, ejecuciones.json}. output/v18 queda como estaba.
Uso: python3 src/v19/reestimacion_k37.py [modulo ...] [--solo-comparar]   SEED de cada módulo; sin red.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
SAL = RAIZ / "output" / "v19" / "reestimacion_k37"
K31 = RAIZ / "output" / "v19" / "reestimacion"
EST = RAIZ / "output" / "v18" / "estimacion"
MODULOS = {   # script -> carpetas de salida
    "e1_turismo.py": ["e1"],          # en el PC del autor: registro HUT de Barcelona (data/manual/v11) no versionado
    "e2_topes.py+e2_robustez.py": ["e2"],   # en el PC del autor: Incasòl no redistribuible; la robustez B6 va después de e2_topes
    "e3_inmigracion.py": ["e3"],
    "e4_e10_e12.py": ["e4", "e10", "e11", "e12"],
    "e5_oferta.py": ["e5"],
    "e6_obra_nueva.py": ["e6"],       # en el PC del autor: edificios del Catastro (zips por municipio) no versionados
    "e8_itp.py": ["e8"],
}
TERMINADAS = {"e3_inmigracion.py": ["e3"], "e5_oferta.py": ["e5"]}
IDS_TERMINADAS = ("E3-R1q-v1", "E3-R2q-v1", "E5-R1-v6")


def ejecutar(script: str, carpetas: list[str], destino: Path, extra_env: dict | None = None) -> dict:
    t0 = time.time()
    env = {k: v for k, v in os.environ.items() if k not in ("V19_SIN_CORTE", "V19_TERMINADAS_TOTAL")}
    env.update(extra_env or {})
    for parte in script.split("+"):    # varios scripts encadenados sobre la misma salida (p. ej. E2 y su robustez B6)
        r = subprocess.run([sys.executable, str(RAIZ / "src" / "v18" / "estimacion" / parte)], cwd=RAIZ, env=env, capture_output=True, text=True)
        if r.returncode != 0:
            break
    info = {"script": script, "env": extra_env or {}, "exit": r.returncode, "segundos": round(time.time() - t0),
            "ultima_linea": (r.stdout.strip().splitlines() or [""])[-1]}
    for c in carpetas:
        dst = destino / c
        if dst.exists():
            shutil.rmtree(dst)
        if r.returncode == 0 and (EST / c).exists():
            shutil.copytree(EST / c, dst)
    subprocess.run(["git", "checkout", "-q", "--", "output/v18"], cwd=RAIZ, check=True)
    subprocess.run(["git", "clean", "-fdq", "--", "output/v18"], cwd=RAIZ, check=True)
    if r.returncode != 0:
        info["error"] = (r.stderr.strip().splitlines() or [""])[-3:]
    return info


def hechos(ruta: Path) -> pd.DataFrame:
    if not ruta.exists():
        return pd.DataFrame(columns=["id", "valor", "min", "max", "periodo", "clasificacion_v18", "N"])
    h = json.loads(ruta.read_text(encoding="utf-8"))
    return pd.DataFrame(h if isinstance(h, list) else h.get("hechos", []))


def referencia(c: str) -> tuple[str, Path]:
    return ("K31", K31 / c) if (K31 / c / "hechos.json").exists() else ("V18", EST / c)


F6 = RAIZ / "output" / "v18" / "f6" / "hechos.json"
REPRO = SAL / "reproduccion"


def _f6() -> dict:
    """Clase consolidada (K12) de cada cifra de V18: la que se difunde, no la del módulo (revisión K37, H1)."""
    return {x["id"]: x for x in json.loads(F6.read_text(encoding="utf-8"))} if F6.exists() else {}


def clases_propias(destino: Path) -> dict:
    """Clase propia (K12, src/v18/f6_hechos.clase_propia) de cada cifra K37, con las «no se clasifica» de V18 y de K37."""
    sys.path.insert(0, str(RAIZ / "src" / "v18"))
    import f6_hechos  # noqa: E402
    no_cl = f6_hechos._no_se_clasifica()
    for p in sorted(destino.glob("*/resultado.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        c = r.get("clasificaciones") or r.get("clasificacion_v18_por_especificacion") or {}
        no_cl |= {f"V18-{k}" for k, v in c.items() if str(v).startswith("no se clasifica")}
    out = {}
    for p in sorted(destino.glob("*/hechos.json")):
        for h in json.loads(p.read_text(encoding="utf-8")):
            out[h["id"]] = f6_hechos.clase_propia(h, no_cl)
    return out


def comparar(destino: Path, carpetas: list[str], etiqueta: str) -> list[dict]:
    filas = []
    f6 = _f6()
    propias, propias_k31 = clases_propias(destino), clases_propias(K31)
    for c in carpetas:
        ref, ruta = referencia(c)
        a, b = hechos(ruta / "hechos.json"), hechos(destino / c / "hechos.json")
        rp = hechos(REPRO / c / "hechos.json")
        rp = dict(zip(rp["id"], rp["valor"])) if not rp.empty else {}
        if b.empty:
            continue
        m = a.merge(b, on="id", how="outer", suffixes=("_ref", "_k37"))
        for _, r in m.iterrows():
            va, vb = r.get("valor_ref"), r.get("valor_k37")
            ca, cb = r.get("clasificacion_v18_ref"), r.get("clasificacion_v18_k37")
            cambia = not (pd.isna(va) and pd.isna(vb)) and (pd.isna(va) or pd.isna(vb) or abs(float(va) - float(vb)) > 1e-9 * max(1, abs(float(va))))
            if ref == "V18" and r.id in f6:
                ca = f6[r.id].get("clasificacion_v18", ca)
            if ref == "K31" and r.id in propias_k31:
                ca = propias_k31[r.id][0]
            if r.id in propias:
                cb = propias[r.id][0]
            ua, ub = r.get("unidad_ref"), r.get("unidad_k37")
            vr = rp.get(r.id)
            filas.append({"pasada": etiqueta, "modulo": c, "referencia": ref, "id": r.id, "valor_ref": va, "valor_k37": vb,
                          "min_ref": r.get("min_ref"), "max_ref": r.get("max_ref"), "min_k37": r.get("min_k37"), "max_k37": r.get("max_k37"),
                          "unidad_ref": ua, "unidad_k37": ub,
                          "indicador_distinto": not (pd.isna(ua) or pd.isna(ub)) and str(ua) != str(ub),
                          "valor_repro": vr,
                          "efecto_edicion": (vr - va) if vr is not None and pd.notna(va) and pd.notna(vr) else None,
                          "efecto_municipios": (vb - vr) if vr is not None and pd.notna(vb) and pd.notna(vr) else None,
                          "clase_ref": ca, "clase_k37": cb, "cambia": bool(cambia),
                          "cambia_clase": not (pd.isna(ca) and pd.isna(cb)) and str(ca) != str(cb)})
    return filas


def filas_terminadas() -> list[dict]:
    """Las tres especificaciones con viviendas terminadas no están en hechos.json: se comparan desde tabla.csv (revisión K37, H9)."""
    filas = []
    for c, ids in (("e3", ("E3-R1q-v1", "E3-R2q-v1")), ("e5", ("E5-R1-v6",))):
        a, b = SAL / c / "tabla.csv", SAL / "terminadas" / c / "tabla.csv"
        if not (a.exists() and b.exists()):
            continue
        ta, tb = pd.read_csv(a).set_index("id"), pd.read_csv(b).set_index("id")
        for i in ids:
            ca, cb = ta.loc[i].get("clase"), tb.loc[i].get("clase")
            filas.append({"pasada": "terminadas libres + protegidas (tabla)", "modulo": c, "referencia": "K37 solo libres", "id": i,
                          "clase_ref": ca, "clase_k37": cb, "cambia": False, "cambia_clase": str(ca) != str(cb),
                          "nota": "sensibilidad no calculable: la variante hereda NO ESTIMABLE de su principal" if str(cb).startswith("NO ESTIMABLE") else ""})
    return filas


def main() -> int:
    pedir = [a for a in sys.argv[1:] if not a.startswith("-")]
    if "--solo-comparar" in sys.argv:
        pedir = ["(ninguno)"]
    SAL.mkdir(parents=True, exist_ok=True)
    ej_path = SAL / "ejecuciones.json"
    ejec = json.loads(ej_path.read_text(encoding="utf-8")) if ej_path.exists() else []
    for s, cs in MODULOS.items():
        if pedir and not set(s.split("+")) & set(pedir) and s not in pedir:
            continue
        ejec = [x for x in ejec if not (x["script"] == s and not x["env"])] + [ejecutar(s, cs, SAL)]
        print(ejec[-1], flush=True)
    for s, cs in TERMINADAS.items():
        if pedir and s not in pedir:
            continue
        env = {"V19_TERMINADAS_TOTAL": "1"}
        ejec = [x for x in ejec if not (x["script"] == s and x["env"])] + [ejecutar(s, cs, SAL / "terminadas", env)]
        print(ejec[-1], flush=True)
    ej_path.write_text(json.dumps(ejec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    filas = comparar(SAL, sorted({c for cs in MODULOS.values() for c in cs}), "municipios V15/V16 abiertos")
    filas += [f for f in comparar(SAL / "terminadas", sorted({c for cs in TERMINADAS.values() for c in cs}), "terminadas libres + protegidas")]
    filas += filas_terminadas()
    cmp_ = pd.DataFrame(filas)
    cmp_.to_csv(SAL / "comparacion.csv", index=False)
    if not cmp_.empty:
        g = cmp_.groupby("pasada").agg(cifras=("id", "size"), cambian=("cambia", "sum"), cambian_clase=("cambia_clase", "sum"))
        print(g.to_string())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
