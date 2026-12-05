"""V19.2: añade a data/CHECKSUMS.sha256 el sha256 de los originales no versionados (_originales/), tomado del manifiesto.

Idempotente: sustituye las líneas ya presentes para la misma ruta. Respeta el fin de línea de la copia de trabajo.
"""
import csv
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]  # data/raw/v19
REPO = RAIZ.parents[2]
CHK = REPO / "data" / "CHECKSUMS.sha256"

with open(RAIZ / "_manifest.csv", encoding="utf-8", newline="") as f:
    nuevas = {f"data/raw/v19/{r['familia']}/{r['fichero']}": r["sha256"]
              for r in csv.DictReader(f) if "_originales/" in r["fichero"]}
texto = CHK.read_bytes().decode("utf-8") if CHK.exists() else ""
fin = "\r\n" if "\r\n" in texto else "\n"
lineas = [x for x in texto.splitlines() if x.split("  ", 1)[-1] not in nuevas]
lineas += [f"{h}  {p}" for p, h in sorted(nuevas.items())]
CHK.write_bytes((fin.join(lineas) + fin).encode("utf-8"))
print(f"{len(nuevas)} sha256 de originales no versionados en {CHK.relative_to(REPO)}")
