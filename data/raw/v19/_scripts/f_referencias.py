"""V19.2 · f. referencias: verificación en Crossref de los DOI citados.

Lee los DOI de docs/v19/bibliografia_autoridad.md, docs/literatura.md y
docs/documento_final/plantilla/95_anexo_f_bibliografia.md, consulta https://api.crossref.org/works/<DOI>
y escribe docs/v19/verificacion_referencias.csv. El cuartil de Scimago (SJR) se intenta en scimagojr.com;
si el sitio no responde (p. ej. 403 por su protección frente a accesos automáticos) queda «cuartil no verificado».
Las respuestas JSON de Crossref se guardan en data/raw/v19/referencias/crossref/ (metadatos CC0).
"""
import csv
import json
import re
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import requests  # noqa: E402

from _comun import RAIZ, UA, registrar  # noqa: E402,F401

REPO = RAIZ.parents[2]
DOCS = ["docs/v19/bibliografia_autoridad.md", "docs/literatura.md",
        "docs/documento_final/plantilla/95_anexo_f_bibliografia.md"]
SALIDA = REPO / "docs/v19/verificacion_referencias.csv"
CACHE = RAIZ / "referencias" / "crossref"
# Los DOI SICI de Wiley llevan ';', '<' y '>' dentro: se reconocen aparte.
PAT = re.compile(r"10\.\d{4,9}/\(SICI\)[^\s|`]+|10\.\d{4,9}/[^\s\]\[<>\"|`*,;]+", re.IGNORECASE)


def limpiar(doi: str) -> str:
    doi = doi.rstrip(".:'")
    while doi.endswith(")") and doi.count(")") > doi.count("("):
        doi = doi[:-1].rstrip(".:'")
    return doi.rstrip(".")


def dois() -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for d in DOCS:
        for m in PAT.findall((REPO / d).read_text(encoding="utf-8")):
            doi = limpiar(urllib.parse.unquote(m))
            out.setdefault(doi.lower(), set()).add(d)
    return out


def scimago_disponible() -> bool:
    try:
        r = requests.get("https://www.scimagojr.com/journalsearch.php?q=0002-8282", headers=UA, timeout=30)
        return r.status_code == 200
    except Exception:  # noqa: BLE001
        return False


def main() -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    lista = dois()
    sjr = scimago_disponible()
    filas = []
    for i, (doi, fuentes) in enumerate(sorted(lista.items())):
        f = CACHE / (re.sub(r"[^A-Za-z0-9._-]", "_", doi) + ".json")
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/:;()._-")
        estado = None
        if not f.exists():
            for k in range(4):
                try:
                    r = requests.get(url, headers=UA, timeout=60)
                    estado = r.status_code
                    if r.status_code == 200:
                        f.write_text(json.dumps(r.json(), ensure_ascii=False, indent=1), encoding="utf-8")
                    if r.status_code in (200, 404):
                        break
                except Exception:  # noqa: BLE001
                    pass
                time.sleep(2 * (k + 1))
            time.sleep(0.2)
        fila = {"doi": doi, "existe": "no", "titulo_crossref": "", "revista": "", "anio": "", "issn": "",
                "cuartil_sjr": "cuartil no verificado", "documentos": " | ".join(sorted(fuentes)), "notas": ""}
        if f.exists():
            m = json.loads(f.read_text(encoding="utf-8"))["message"]
            fecha = (m.get("published-print") or m.get("published-online") or m.get("issued") or {}).get("date-parts", [[None]])
            fila.update({
                "existe": "sí",
                "titulo_crossref": " ".join((m.get("title") or [""])[0].split()),
                "revista": " ".join((m.get("container-title") or [""])[0].split()),
                "anio": fecha[0][0] or "",
                "issn": ";".join(m.get("ISSN") or []),
                "notas": f"tipo Crossref: {m.get('type', '')}",
            })
        else:
            fila["notas"] = f"Crossref HTTP {estado}" if estado else "Crossref sin respuesta"
        if not sjr:
            fila["notas"] = (fila["notas"] + "; scimagojr.com devolvió 403 a la consulta automática").lstrip("; ")
        filas.append(fila)
        if i % 25 == 0:
            print(i, doi, fila["existe"])
    with open(SALIDA, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    n = sum(x["existe"] == "sí" for x in filas)
    print(f"{len(filas)} DOI; existen en Crossref {n}; no {len(filas) - n}; Scimago accesible: {sjr}")


if __name__ == "__main__":
    main()
