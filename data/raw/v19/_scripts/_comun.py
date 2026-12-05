"""Utilidades comunes de descarga de V19.2 (datos descargados en el PC del autor).

Cada fichero guardado en data/raw/v19/<familia>/ se registra en data/raw/v19/_manifest.csv
con URL exacta, edición, fecha de descarga, licencia y sha256. Solo fuentes oficiales.
"""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import os
import time
from pathlib import Path

import requests

try:  # almacén de certificados del sistema (www.ine.es no sirve la cadena intermedia completa)
    import truststore

    truststore.inject_into_ssl()
except ImportError:
    pass

RAIZ = Path(__file__).resolve().parents[1]  # data/raw/v19
MANIFEST = RAIZ / "_manifest.csv"
COLUMNAS = ["familia", "fichero", "url", "edicion", "fecha_descarga", "licencia", "sha256", "notas"]
UA = {"User-Agent": "Mozilla/5.0 (descarga de datos oficiales para investigacion; V19.2)"}

LIC_EUROSTAT = "Eurostat: reutilización permitida con cita (Decisión 2011/833/UE; CC BY 4.0)"
LIC_ESP = "Reutilización de la información del sector público (Ley 37/2007, RD 1495/2011); cita de la fuente"
LIC_IGN = "CC BY 4.0 (scne.es / IGN-CNIG): cita obligatoria"


def sha256(ruta: Path) -> str:
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def get(url: str, intentos: int = 4, **kw) -> requests.Response:
    ultimo = None
    for i in range(intentos):
        try:
            r = requests.get(url, headers=UA, timeout=kw.pop("timeout", 180), **kw)
            r.raise_for_status()
            return r
        except Exception as e:  # noqa: BLE001
            ultimo = e
            time.sleep(2 * (i + 1))
    raise RuntimeError(f"{url}: {ultimo}")


def registrar(familia: str, ruta: Path, url: str, edicion: str, licencia: str, notas: str = "") -> dict:
    cerrojo = RAIZ / "_manifest.lock"  # varios scripts pueden escribir a la vez
    for _ in range(600):
        try:
            fd = os.open(cerrojo, os.O_CREAT | os.O_EXCL)
            break
        except FileExistsError:
            time.sleep(0.1)
    try:
        return _registrar(familia, ruta, url, edicion, licencia, notas)
    finally:
        os.close(fd)
        os.remove(cerrojo)


def _registrar(familia: str, ruta: Path, url: str, edicion: str, licencia: str, notas: str = "") -> dict:
    filas = []
    if MANIFEST.exists():
        with open(MANIFEST, encoding="utf-8", newline="") as f:
            filas = list(csv.DictReader(f))
    rel = ruta.relative_to(RAIZ / familia).as_posix() if (RAIZ / familia) in ruta.parents else ruta.name
    nueva = {
        "familia": familia, "fichero": rel, "url": url, "edicion": edicion,
        "fecha_descarga": dt.date.today().isoformat(), "licencia": licencia,
        "sha256": sha256(ruta), "notas": notas,
    }
    filas = [x for x in filas if not (x["familia"] == familia and x["fichero"] == rel)] + [nueva]
    filas.sort(key=lambda x: (x["familia"], x["fichero"]))
    with open(MANIFEST, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNAS, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    return nueva


def descargar(familia: str, nombre: str, url: str, edicion: str, licencia: str, notas: str = "", **kw) -> Path:
    destino = RAIZ / familia / nombre
    destino.parent.mkdir(parents=True, exist_ok=True)
    r = get(url, **kw)
    destino.write_bytes(r.content)
    registrar(familia, destino, url, edicion, licencia, notas)
    print(f"OK {familia}/{nombre} {destino.stat().st_size} B")
    return destino
