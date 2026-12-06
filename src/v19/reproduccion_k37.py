"""V19 K37 · Reproducción versionada de V18 (V19_SIN_CORTE=1) para E1, E2 (e2_topes + e2_robustez) y E6, y procedencia de la edición de Incasòl.

Con V19_SIN_CORTE=1 los bloques de V15 y V16 vuelven a quedar fuera (sellado.v15_v16_abiertos_modelos) y el código de K37 debe dar las cifras de V18.
Se guardan solo hechos.json y tabla.csv de cada módulo (sin datos) en output/v19/reestimacion_k37/reproduccion/<e>/, con:
  - hashes.json: sha256 de cada hechos.json reproducido y del de output/v18/estimacion/<e> (V18 publicado), y las cifras que difieren
    (valor, min, max o clase); en E2, E2-A1 y E2-A4 dependen de la edición de Incasòl.
  - incasol.json: edición de Incasòl usada (data/raw/v9/incasol/_manifest.csv, no versionado: fecha de descarga, filas, sha256); la edición de
    V18 (2026-10-14, 46.105 filas) ya no se puede recuperar (Socrata solo sirve la vigente). Recuento de municipios con dato en 2026T1 en el
    panel de E2-A1 con la edición nueva, con los bloques de V15 y V16 abiertos (K37) y sin abrir.
Uso: python src/v19/reproduccion_k37.py   SEED de cada módulo; sin red. output/v18 queda como estaba.
"""
from __future__ import annotations

import csv
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src" / "v19"))
import reestimacion_k37 as R  # noqa: E402

DEST = R.SAL / "reproduccion"
MODULOS = {"e1_turismo.py": "e1", "e2_topes.py+e2_robustez.py": "e2", "e6_obra_nueva.py": "e6"}
DEPENDEN_EDICION = {"V18-E2-A1", "V18-E2-A4"}       # usan los trimestres de 2026 de Incasòl
MANIFIESTO_INCASOL = RAIZ / "data" / "raw" / "v9" / "incasol" / "_manifest.csv"
V18_INCASOL = {"fecha_descarga": "2026-10-14", "filas": 46105, "edicion": "Socrata qww9-bvhh (rowsUpdatedAt 1785409817)",
               "sha256": "8a3931f8678d4da12b927954d42b878783ef808b82b606a8dc11d948d3fe829c", "recuperable": False,
               "nota": "Socrata solo sirve la edición vigente; el fichero de V18 no se versionó (Incasòl no es redistribuible)"}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def cache_e6() -> None:
    """La caché de edificios de E6 depende del filtro territorial: se borra antes de cada pasada."""
    (Path(tempfile.gettempdir()) / "v18_e6_edificios_46.parquet").unlink(missing_ok=True)


def diferencias(ref: Path, nuevo: Path) -> list[dict]:
    a = {h["id"]: h for h in json.loads(ref.read_text(encoding="utf-8"))}
    b = {h["id"]: h for h in json.loads(nuevo.read_text(encoding="utf-8"))}
    out = []
    for i in sorted(set(a) | set(b)):
        x, y = a.get(i, {}), b.get(i, {})
        campos = [k for k in ("valor", "min", "max", "clasificacion_v18") if x.get(k) != y.get(k)]
        if campos:
            out.append({"id": i, "campos": campos, "v18": {k: x.get(k) for k in campos}, "reproducido": {k: y.get(k) for k in campos},
                        "depende_de_la_edicion_de_incasol": i in DEPENDEN_EDICION})
    return out


def recuento_2026t1() -> dict:
    """Municipios catalanes con renta y al menos un contrato en 2026T1 y tamaño del panel de E2-A1 (2022T1-2026T1, equilibrado)."""
    sys.path.insert(0, str(RAIZ / "src" / "v18" / "estimacion"))
    import e2_datos as D
    import e2_diseno as G
    d = G.cargar()
    rT, cT = d["rT"], d["cT"]
    cat = [c for c in rT.index if c[:2] in D.CAT]
    import pandas as pd
    sys.path.insert(0, str(RAIZ / "src"))
    import holdout                      # guarda v6 explícita sobre el recuento (Cataluña no tiene provincias v6: no quita ninguna)
    cat = list(holdout.excluir_sellados_v6(pd.DataFrame({"cod": cat}), "cod", "municipio")["cod"])
    def con(t):
        return sum(1 for c in cat if t in rT.columns and rT.at[c, t] > 0 and c in cT.index and cT.at[c, t] >= 1)
    p = G.panel_a1(d)
    return {"municipios_catalanes_con_dato_2026T1": con("2026T1"), "referencia_2025T4": con("2025T4"), "referencia_2024T1": con("2024T1"),
            "panel_E2_A1_municipios": int(len(p["cod"])), "panel_E2_A1_tratados": p["n_tr"], "panel_E2_A1_nunca_tratados": p["n_co"]}


def incasol() -> dict:
    filas = list(csv.DictReader(MANIFIESTO_INCASOL.open(encoding="utf-8")))
    nueva = filas[-1]
    gz = RAIZ / nueva["fichero"].replace("\\", "/")
    rec = {}
    for etiqueta, env in (("K37 (bloques de V15 y V16 abiertos)", {}), ("V19_SIN_CORTE=1 (bloques fuera, como V18)", {"V19_SIN_CORTE": "1"})):
        e = {k: v for k, v in os.environ.items() if k != "V19_SIN_CORTE"} | env
        r = subprocess.run([sys.executable, __file__, "--recuento"], cwd=RAIZ, env=e, capture_output=True, text=True, check=True)
        rec[etiqueta] = json.loads(r.stdout.strip().splitlines()[-1])
    return {"edicion_usada": {"fecha_descarga": nueva["fecha_descarga"], "filas": int(nueva["n_filas"]), "edicion": nueva["edicion"], "periodo": nueva["periodo"],
                              "sha256_manifiesto": nueva["sha256"], "sha256_fichero": sha256(gz) if gz.exists() else None, "notas": nueva["notas"]},
            "edicion_v18": V18_INCASOL,
            "recuento_2026T1_edicion_usada": rec}


def main() -> int:
    if "--recuento" in sys.argv:
        print(json.dumps(recuento_2026t1()))
        return 0
    DEST.mkdir(parents=True, exist_ok=True)
    hashes, ejec = {}, []
    with tempfile.TemporaryDirectory() as tmp:
        for script, c in MODULOS.items():
            cache_e6()
            info = R.ejecutar(script, [c], Path(tmp), {"V19_SIN_CORTE": "1"})
            ejec.append(info)
            print(info, flush=True)
            if info["exit"] != 0:
                return 1
            (DEST / c).mkdir(parents=True, exist_ok=True)
            for f in ("hechos.json", "tabla.csv"):
                shutil.copy2(Path(tmp) / c / f, DEST / c / f)
            ref, nuevo = R.EST / c / "hechos.json", DEST / c / "hechos.json"
            dif = diferencias(ref, nuevo)
            hashes[c] = {"hechos_reproducido_sha256": sha256(nuevo), "hechos_v18_sha256": sha256(ref), "identico": sha256(nuevo) == sha256(ref),
                         "cifras_distintas": dif, "cifras_distintas_fuera_de_incasol": [x["id"] for x in dif if not x["depende_de_la_edicion_de_incasol"]]}
    cache_e6()
    (DEST / "hashes.json").write_text(json.dumps(hashes, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (DEST / "ejecuciones.json").write_text(json.dumps(ejec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (DEST / "incasol.json").write_text(json.dumps(incasol(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for c, h in hashes.items():
        print(c, "idéntico" if h["identico"] else f"distinto: {[x['id'] for x in h['cifras_distintas']]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
