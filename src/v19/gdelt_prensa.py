"""Recuento de prensa GDELT DOC 2.0 (reintento 2026-12-07).

Consultas y parámetros fijados en data/raw/v19/k39_20261206/FALLIDAS.md, sección 7.
Una petición cada >= 60 s; ante 429 o respuesta vacía espera 5 min y reintenta (3 veces).
Solo guarda respuestas válidas (con timeline no vacío) en data/raw/v19/gdelt_20261207/.
"""
import csv
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ALCANCE_TERRITORIAL = "nacional"  # recuento de noticias de prensa, sin datos por provincia ni municipio

RAIZ = Path(__file__).resolve().parents[2]
DESTINO = RAIZ / "data" / "raw" / "v19" / "gdelt_20261207"
BASE = "https://api.gdeltproject.org/api/v2/doc/doc"
SUFIJO = " sourcecountry:spain sourcelang:spanish"
PARAMS = {"mode": "timelinevolraw", "format": "json",
          "startdatetime": "20260908000000", "enddatetime": "20261206000000"}
CONSULTAS = [
    ("00", "referencia", 'vivienda'),
    ("01", "burbuja", 'vivienda burbuja'),
    ("02", "inmigracion", 'vivienda (inmigración OR inmigrantes)'),
    ("03", "pisos_turisticos", '("pisos turísticos" OR "viviendas turísticas" OR "alquiler turístico" OR "vivienda turística")'),
    ("04", "fondos", 'vivienda ("fondos buitre" OR "fondos de inversión" OR "grandes tenedores")'),
    ("05", "vacias", '("viviendas vacías" OR "pisos vacíos" OR "vivienda vacía")'),
    ("06", "suelo", 'vivienda ("falta de suelo" OR "suelo urbanizable" OR "suelo residencial" OR "suelo finalista")'),
    ("07", "construir_mas", 'vivienda ("construir más" OR "obra nueva" OR "construcción de viviendas")'),
    ("08", "tipos", 'vivienda ("tipos de interés" OR euríbor OR hipotecas)'),
    ("09", "precio", '("precio de la vivienda" OR "precios de la vivienda" OR "precio del alquiler")'),
]
PAUSA = 65
ESPERA_429 = 300
REINTENTOS = 3
_ultima = [0.0]


def pedir(url):
    falta = PAUSA - (time.time() - _ultima[0])
    if falta > 0:
        time.sleep(falta)
    _ultima[0] = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": "research-client/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()
    except Exception as e:  # red
        return None, str(e).encode()


def valido(cuerpo):
    try:
        d = json.loads(cuerpo.decode("utf-8"))
    except Exception:
        return None
    tl = d.get("timeline") or []
    if not tl or not tl[0].get("data"):
        return None
    return d


def main():
    DESTINO.mkdir(parents=True, exist_ok=True)
    log = []
    manifest, resumen = [], []
    for nn, nombre, q in CONSULTAS:
        url = BASE + "?" + urllib.parse.urlencode({"query": q + SUFIJO, **PARAMS})
        datos = None
        for intento in range(1 + REINTENTOS):
            st, cuerpo = pedir(url)
            hora = datetime.now(timezone.utc).isoformat(timespec="seconds")
            d = valido(cuerpo) if st == 200 else None
            log.append({"nn": nn, "intento": intento, "hora_utc": hora, "http": st,
                        "bytes": len(cuerpo), "inicio": cuerpo[:120].decode("utf-8", "replace")})
            print(nn, intento, hora, st, len(cuerpo), flush=True)
            if d is not None:
                datos = (d, cuerpo, hora)
                break
            if intento < REINTENTOS:
                time.sleep(ESPERA_429)
        if datos is None:
            continue
        d, cuerpo, hora = datos
        f = DESTINO / f"{nn}_{nombre}.json"
        f.write_bytes(cuerpo)
        filas = d["timeline"][0]["data"]
        manifest.append({"fichero": f.name, "url": url, "fecha_utc": hora,
                         "sha256": hashlib.sha256(cuerpo).hexdigest(), "filas": len(filas)})
        resumen.append({"nn": nn, "consulta": nombre, "query": q + SUFIJO, "dias": len(filas),
                        "articulos": sum(int(x.get("value", 0)) for x in filas),
                        "norm_total": sum(int(x.get("norm", 0)) for x in filas)})
    (Path(sys.argv[1]) if len(sys.argv) > 1 else DESTINO / "_log.json").write_text(
        json.dumps(log, ensure_ascii=False, indent=1), encoding="utf-8")
    if manifest:
        for nombre_f, filas in (("_manifest.csv", manifest), ("_resumen.csv", resumen)):
            with open(DESTINO / nombre_f, "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=list(filas[0]))
                w.writeheader()
                w.writerows(filas)
    print("validas:", len(manifest), "de", len(CONSULTAS))


if __name__ == "__main__":
    main()
