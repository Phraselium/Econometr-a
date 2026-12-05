"""V19.2 · b. siu (1/2): descarga del Sistema de Información Urbana (MIVAU).

Página: https://www.mivau.gob.es/urbanismo-y-suelo/sistema-de-informacion-urbana
(el enlace de datos.gob.es, e05233601-siu-datos-graficos, apunta a una URL antigua de mitma.gob.es que da 404).
- Datos alfanuméricos SIU en Excel (zip, 26-11-2026): se versiona.
- Capas gráficas (shapefile, 19-10-2026): Sectores y Recintos (≈ 45-48 MB) y Clases de suelo (≈ 300 MB) quedan
  en _originales/ (ignorado por git), con su sha256 en el manifiesto y en data/CHECKSUMS.sha256.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import LIC_ESP, RAIZ, descargar, get, registrar  # noqa: E402

FAM = "siu"
CDN = "https://cdn.mivau.gob.es/portal-web-mivau/urbanismo-suelo/"
ED_ALFA = "MIVAU, SIU, datos alfanuméricos en Excel (fichero fechado 20261126)"
ED_GRAF = "MIVAU, SIU, datos gráficos (ficheros fechados 20261019)"

descargar(FAM, "SIU_datos_alfanumericos_excel_20261126.zip",
          CDN + "planeamiento-urbanistico/Datos%20alfanumericos%20SIU%20-%20Excel%20-%2020261126.zip",
          ED_ALFA, LIC_ESP, "Datos alfanuméricos por municipio, ámbito y sector", timeout=900)

orig = RAIZ / FAM / "_originales"
orig.mkdir(parents=True, exist_ok=True)
(RAIZ / FAM / ".gitignore").write_text("_originales/\n", encoding="utf-8")
for nombre in ["SECTORES_20261019.zip", "RECINTOS_20261019.zip", "CLASES_SUELO_20261019.zip"]:
    destino = orig / nombre
    if not destino.exists():
        destino.write_bytes(get(CDN + nombre, timeout=3600).content)
    registrar(FAM, destino, CDN + nombre, ED_GRAF, LIC_ESP, "Shapefile original no versionado (_originales/)")
    print("OK", nombre, destino.stat().st_size)
