"""V19.2 · f. referencias: tablas de Scimago por año (descarga manual del autor) y extracto de cuartiles.

El autor eligió el cuartil SJR del AÑO DE PUBLICACIÓN de cada artículo y descargó a mano las tablas
«scimagojr AAAA.csv» (desplegable de año + «Download data» en https://www.scimagojr.com/journalrank.php;
el sitio bloquea las consultas automáticas). Este script:
  1. busca esas tablas en la carpeta de descargas, fija su año por la cabecera («Total Docs. (AAAA)») y comprueba
     que coincide con el nombre; las copias duplicadas («... (1).csv») con el mismo sha256 se descartan;
  2. copia cada tabla sin modificar a referencias/_originales/scimago/scimagojr_AAAA.csv (ignorado por git) y la
     registra con su sha256 (la de 2025 ya está versionada en referencias/scimagojr_2025.csv);
  3. escribe referencias/scimago_cuartiles_referencias.csv con las filas cuyas ISSN coinciden con alguna ISSN de
     docs/v19/verificacion_referencias.csv: anio_sjr, issn, titulo_sjr, sjr, sjr_best_quartile, categorias.
Uso: python f3_scimago_anios.py [carpeta_de_descargas]
"""
import hashlib
import re
import shutil
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import RAIZ, registrar  # noqa: E402

FAM = "referencias"
ORIG = RAIZ / FAM / "_originales" / "scimago"
REPO = RAIZ.parents[2]
URL = "https://www.scimagojr.com/journalrank.php?year={}&out=xls (desplegable de año + botón «Download data»)"
LIC = "SCImago Journal & Country Rank: uso con cita (SCImago, SJR, https://www.scimagojr.com)"


def anio_cabecera(p: Path) -> int:
    cab = p.read_bytes()[:600].decode("utf-8-sig", "ignore")
    assert cab.startswith("Rank;Sourceid;Title"), f"{p.name}: no es una tabla de Scimago"
    return int(re.search(r"Total Docs\. \((\d{4})\)", cab).group(1))


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    ORIG.mkdir(parents=True, exist_ok=True)
    gi = RAIZ / FAM / ".gitignore"
    if not gi.exists():
        gi.write_text("_originales/\n", encoding="utf-8")
    if len(sys.argv) > 1:
        vistos: dict[int, str] = {}
        for p in sorted(Path(sys.argv[1]).glob("scimagojr*.csv")):
            m = re.search(r"(\d{4})", p.name)
            a = anio_cabecera(p)
            if m and int(m.group(1)) != a:
                print(f"AVISO {p.name}: el nombre dice {m.group(1)} y la cabecera {a}")
            h = sha(p)
            if a in vistos:
                print(f"{p.name}: año {a} repetido ({'idéntico' if vistos[a] == h else 'DISTINTO'}), se omite")
                continue
            vistos[a] = h
            if a == 2025:
                continue  # ya versionada en referencias/scimagojr_2025.csv
            d = ORIG / f"scimagojr_{a}.csv"
            shutil.copy2(p, d)
            registrar(FAM, d, URL.format(a), f"SCImago Journal Rank {a} (descarga manual del autor desde el navegador)",
                      LIC, "Tabla de revistas completa, CSV original sin modificar; no versionada (_originales/scimago/)")
            print("OK", d.name, d.stat().st_size)

    # Extracto
    ver = pd.read_csv(REPO / "docs/v19/verificacion_referencias.csv", dtype=str)
    issn_ref = {i.strip().replace("-", "").upper() for x in ver.issn.dropna() for i in x.split(";") if i.strip()}
    tablas = sorted(ORIG.glob("scimagojr_*.csv")) + [RAIZ / FAM / "scimagojr_2025.csv"]
    filas = []
    for t in tablas:
        a = anio_cabecera(t)
        s = pd.read_csv(t, sep=";", dtype=str, encoding="utf-8-sig")
        for _, r in s.iterrows():
            for i in str(r["Issn"]).replace(" ", "").split(","):
                i = i.upper()
                if len(i) == 8 and i in issn_ref:
                    filas.append({"anio_sjr": a, "issn": i, "titulo_sjr": r["Title"],
                                  "sjr": (r["SJR"] or "").replace(",", ".") if isinstance(r["SJR"], str) else "",
                                  "sjr_best_quartile": r["SJR Best Quartile"], "categorias": r["Categories"]})
    ext = pd.DataFrame(filas).drop_duplicates().sort_values(["issn", "anio_sjr"])
    dest = RAIZ / FAM / "scimago_cuartiles_referencias.csv"
    ext.to_csv(dest, index=False, lineterminator="\n")
    registrar(FAM, dest, "derivado: ver _scripts/f3_scimago_anios.py", "SCImago, años " +
              ", ".join(str(anio_cabecera(t)) for t in tablas), LIC,
              "Extracto: filas de las tablas anuales cuya ISSN coincide con docs/v19/verificacion_referencias.csv")
    print("años en el extracto:", sorted(ext.anio_sjr.unique()), "filas:", len(ext), "ISSN:", ext.issn.nunique(),
          "de", len(issn_ref))


if __name__ == "__main__":
    main()
