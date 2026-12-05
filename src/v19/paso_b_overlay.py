"""V19 K31 · Paso B de la actualización: reconstruye la base en una copia aparte (nunca en el repositorio) con las descargas de
data/raw/v19/actualizacion_20261205 y llama a src/v19/actualizacion.py con V19_OVERLAY_BASE para que añada a la base del repositorio
solo los periodos nuevos de las claves de V18 cuyo histórico común coincide exactamente.

Pasos (todos en la copia, DESTINO, por defecto /tmp/ov_k31):
1. Copia del repositorio sin .git.
2. Los ficheros descargados sustituyen a sus homónimos de data/raw de la copia. Si el INE ha cambiado el rótulo (columna nombre) de una
   serie con el mismo código, se conserva el rótulo anterior (mismo código = misma serie): los constructores seleccionan por rótulo.
3. Los crudos no versionados que faltan en la nube (Registradores y Notariado, data/raw/pdf) se leen como tablas vacías: esas variables
   quedan vacías en la copia y no se usan (paso B solo añade periodos nuevos de series con histórico idéntico).
4. Fin de los paneles v2 y v8 en 2026Q3 en vez de 2026Q2 (en la copia).
5. build_dataset.py, build_dataset_v2.py, v7/r1_panel.py, v8/f1_paneles.py y v10/base.py en la copia (los fallos al final de
   build_dataset.py y f1_paneles.py, en controles que leen los crudos ausentes, se toleran: los paneles ya están escritos).
6. actualizacion.py en el repositorio con V19_OVERLAY_BASE = <copia>/data/base/hechos.parquet: escribe
   output/v19/actualizacion/paso_b_filas.csv.gz y anadidas_paso_b.csv (versionados); después se reproduce sin la copia.

Uso: python src/v19/paso_b_overlay.py [DESTINO]. Sin red. Tarda unos 5 minutos.
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
NUEVO = RAIZ / "data" / "raw" / "v19" / "actualizacion_20261205"

PARCHES = {
    "src/build_dataset.py": [
        ('''    cols = usecols
    df = pd.read_csv(RAW / name, dtype=str, usecols=cols)''',
         '''    cols = usecols
    if not (RAW / name).exists():
        df = pd.DataFrame(columns=cols or ["fecha", "serie", "valor", "nivel", "territorio"], dtype=str)
    else:
        df = pd.read_csv(RAW / name, dtype=str, usecols=cols)'''),
        ('''        raise ValueError(f"serie no encontrada: {code}")''',
         '''        return pd.Series(dtype=float, index=pd.DatetimeIndex([]))'''),
    ],
    "src/v8/f1_paneles.py": [
        ('''def rd(rel: str, **kw) -> pd.DataFrame:
    return pd.read_csv(RAW / rel, low_memory=False, **kw)''',
         '''def rd(rel: str, **kw) -> pd.DataFrame:
    if not (RAW / rel).exists():
        return pd.DataFrame({c: pd.Series(dtype=object) for c in ["fecha", "periodo", "serie", "valor", "nivel", "territorio", "categoria", "tabla", "nacionalidad", "acto", "provincia"]})
    return pd.read_csv(RAW / rel, low_memory=False, **kw)'''),
        ('''INI, FIN = "1995Q1", "2026Q2"''', '''INI, FIN = "1995Q1", "2026Q3"'''),
        ('''f"{FIN[:4]}-06-30"''', '''str(pd.Period(FIN, freq="Q").end_time.date())'''),
    ],
    "src/build_dataset_v2.py": [
        ('''pd.period_range("2002Q1", "2026Q2", freq="Q")''', '''pd.period_range("2002Q1", "2026Q3", freq="Q")'''),
    ],
}
TOLERADOS = {"src/build_dataset.py", "src/v8/f1_paneles.py"}


def copiar(dest: Path) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(RAIZ, dest, ignore=shutil.ignore_patterns(".git"), symlinks=True)


def crudos(dest: Path) -> list[str]:
    notas = []
    for f in sorted(NUEVO.glob("*.csv")):
        if f.name.startswith("_") or not (RAIZ / "data" / "raw" / f.name).exists():
            continue
        n = pd.read_csv(f, dtype=str, keep_default_na=False)
        o = pd.read_csv(RAIZ / "data" / "raw" / f.name, dtype=str, keep_default_na=False)
        if "serie" in n and "nombre" in n:
            mapa = o.drop_duplicates("serie").set_index("serie")["nombre"]
            viejo = n["serie"].map(mapa)
            cambia = viejo.notna() & (viejo != n["nombre"])
            if cambia.any():
                notas.append(f"{f.name}: rótulo anterior conservado en {n.loc[cambia, 'serie'].nunique()} series")
                n.loc[cambia, "nombre"] = viejo[cambia]
        n.to_csv(dest / "data" / "raw" / f.name, index=False)
    return notas


def parchear(dest: Path) -> None:
    for rel, cambios in PARCHES.items():
        p = dest / rel
        s = p.read_text(encoding="utf-8")
        for a, b in cambios:
            assert s.count(a) == 1, f"{rel}: el parche no encaja ({a[:40]}…)"
            s = s.replace(a, b)
        p.write_text(s, encoding="utf-8")


def correr(dest: Path, rel: str) -> None:
    r = subprocess.run([sys.executable, rel], cwd=dest, capture_output=True, text=True)
    if r.returncode != 0 and rel not in TOLERADOS:
        raise SystemExit(f"{rel} falló en la copia:\n{r.stderr[-2000:]}")
    print(f"paso_b_overlay: {rel} exit {r.returncode}")


def main() -> int:
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/ov_k31")
    assert RAIZ not in dest.resolve().parents and dest.resolve() != RAIZ, "la copia no puede estar dentro del repositorio"
    copiar(dest)
    for x in crudos(dest):
        print("paso_b_overlay:", x)
    parchear(dest)
    for rel in ("src/build_dataset.py", "src/build_dataset_v2.py", "src/v7/r1_panel.py", "src/v8/f1_paneles.py", "src/v10/base.py"):
        correr(dest, rel)
    env = dict(os.environ, V19_OVERLAY_BASE=str(dest / "data" / "base" / "hechos.parquet"))
    subprocess.run([sys.executable, "src/v19/actualizacion.py"], cwd=RAIZ, env=env, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
