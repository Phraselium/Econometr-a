"""V19.2 · f. referencias: registro de la tabla de revistas de Scimago descargada A MANO por el autor (05-12-2026).

scimagojr.com responde 403 a las consultas automáticas, que no se eluden: el autor la descargó con el botón
«Download data» de https://www.scimagojr.com/journalrank.php. El botón sirvió el ranking de 2025 (el año por
defecto), no el de 2024: se guarda con su año real, sin renombrar ni modificar (CSV original con ';').
Uso: python f2_scimago_registro.py [ruta_del_csv_descargado]
"""
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import RAIZ, registrar  # noqa: E402

FAM = "referencias"
DEST = RAIZ / FAM / "scimagojr_2025.csv"
URL = "https://www.scimagojr.com/journalrank.php?out=xls (botón «Download data»; año por defecto 2025)"

if not DEST.exists():
    if len(sys.argv) < 2:
        raise SystemExit("indique la ruta del CSV descargado")
    shutil.copy2(sys.argv[1], DEST)
cab = DEST.read_bytes()[:400].decode("utf-8-sig")
assert cab.startswith("Rank;Sourceid;Title") and "Total Docs. (2025)" in cab, "no es la tabla de Scimago 2025"
registrar(FAM, DEST, URL, "SCImago Journal Rank 2025 (descarga manual del autor desde el navegador, 05-12-2026)",
          "SCImago Journal & Country Rank: uso con cita (SCImago, SJR, https://www.scimagojr.com)",
          "Tabla de revistas completa, CSV original sin modificar (';', decimales con coma); 32.193 revistas")
print("OK", DEST.name, DEST.stat().st_size)
