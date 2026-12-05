"""V19 K31 · Reestimación de V18 con el corte nuevo (docs/v19/apertura_corte.json) y comparación con V18.

Ejecuta los módulos de src/v18/estimacion cuya muestra termina en el último dato disponible (sus ventanas están atadas a
src/v18/sellado.tope y sellado.desplazamiento: con V19_SIN_CORTE=1 reproducen V18 byte a byte). Cada módulo escribe en
output/v18/estimacion/<e>/; este script copia lo que cambie a output/v19/reestimacion/<e>/ y deja output/v18 como estaba (git
checkout), de modo que el registro de V18 no se altera. Después compara las cifras (hechos.json, por identificador).

No se reestiman, porque no hay dato nuevo dentro del corte o no hay coeficiente:
  E1 y E10 (SERPAVI 2025 sin publicar), E3 (ventanas de episodio y padrón por nacionalidad hasta 2022), E6 (IPVA 2025 sin publicar;
  E6-R2 y E6-A3 NO ESTIMABLES por el instrumento), E9 (recuento de choques, sin coeficiente), E2 (Incasòl no redistribuible: solo
  en el PC del autor; ver docs/v19/reestimacion/estado.md).
Requiere la base actualizada (make actualizacion_v19). SEED de cada módulo; sin red.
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
SAL = RAIZ / "output" / "v19" / "reestimacion"
EST = RAIZ / "output" / "v18" / "estimacion"
MODULOS = [   # (script, carpetas de salida que produce)
    ("e4_e10_e12.py", ["e12"]),
    ("e5_oferta.py", ["e5"]),
    ("e7_tipos.py", ["e7"]),
    ("e7_bvar.py", ["e7_bvar"]),
    ("e8_itp.py", ["e8"]),
    ("f_conjunto.py", ["f_conjunto"]),
]


def ejecutar(script: str, carpetas: list[str]) -> dict:
    t0 = time.time()
    env = {k: v for k, v in os.environ.items() if k != "V19_SIN_CORTE"}
    r = subprocess.run([sys.executable, str(RAIZ / "src" / "v18" / "estimacion" / script)], cwd=RAIZ, env=env,
                       capture_output=True, text=True)
    info = {"script": script, "exit": r.returncode, "segundos": round(time.time() - t0), "ultima_linea": (r.stdout.strip().splitlines() or [""])[-1]}
    for c in carpetas:
        dst = SAL / c
        if dst.exists():
            shutil.rmtree(dst)
        if r.returncode == 0:
            shutil.copytree(EST / c, dst)
    subprocess.run(["git", "checkout", "-q", "--", "output/v18"], cwd=RAIZ, check=True)
    if r.returncode != 0:
        info["error"] = r.stderr.strip().splitlines()[-1:] if r.stderr else []
    return info


def hechos(ruta: Path) -> pd.DataFrame:
    if not ruta.exists():
        return pd.DataFrame(columns=["id", "valor", "min", "max", "periodo", "clasificacion_v18"])
    h = json.loads(ruta.read_text(encoding="utf-8"))
    h = h if isinstance(h, list) else h.get("hechos", [])
    return pd.DataFrame(h)


def comparar() -> pd.DataFrame:
    filas = []
    for _s, carpetas in MODULOS:
        for c in carpetas:
            a, b = hechos(EST / c / "hechos.json"), hechos(SAL / c / "hechos.json")
            if a.empty or b.empty:
                continue
            m = a.merge(b, on="id", how="outer", suffixes=("_v18", "_k31"))
            for _, r in m.iterrows():
                va, vb = r.get("valor_v18"), r.get("valor_k31")
                filas.append({"modulo": c, "id": r.id, "valor_v18": va, "valor_k31": vb,
                              "min_v18": r.get("min_v18"), "max_v18": r.get("max_v18"), "min_k31": r.get("min_k31"), "max_k31": r.get("max_k31"),
                              "periodo_v18": r.get("periodo_v18"), "periodo_k31": r.get("periodo_k31"),
                              "clase_v18": r.get("clasificacion_v18_v18"), "clase_k31": r.get("clasificacion_v18_k31"),
                              "cambia": not (pd.isna(va) and pd.isna(vb)) and (pd.isna(va) or pd.isna(vb) or abs(float(va) - float(vb)) > 1e-9)})
    return pd.DataFrame(filas)


def main() -> int:
    sys.path.insert(0, str(RAIZ / "src"))
    import holdout
    if not holdout.apertura_corte():
        print("reestimacion: sin apertura del corte; nada que hacer")
        return 0
    SAL.mkdir(parents=True, exist_ok=True)
    solo = set(sys.argv[1:])
    log = []
    for s, c in MODULOS:
        if solo and s.split(".")[0] not in solo:
            continue
        info = ejecutar(s, c)
        log.append(info)
        print(f"reestimacion: {s} exit {info['exit']} en {info['segundos']} s")
    previo = SAL / "ejecuciones.json"
    viejo = json.loads(previo.read_text(encoding="utf-8")) if previo.exists() else []
    hechos_ = {x["script"]: x for x in viejo}
    hechos_.update({x["script"]: x for x in log})
    previo.write_text(json.dumps(list(hechos_.values()), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    cmp_ = comparar()
    cmp_.to_csv(SAL / "comparacion.csv", index=False)
    print(f"reestimacion: {int(cmp_.cambia.sum()) if len(cmp_) else 0} cifras cambian de {len(cmp_)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
