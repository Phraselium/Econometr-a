"""V19.2 · c. restricciones (1/2): descarga de los originales.

- Red Natura 2000 (MITECO, Banco de Datos de la Naturaleza), shapefile nacional.
- Límites municipales oficiales: IGN, servicio WFS INSPIRE de Unidades Administrativas (au:AdministrativeUnit),
  descargado por páginas de 500 objetos (GML 3.2, ETRS89 EPSG:4258).
- SNCZI (zonas inundables T100 y zona de flujo preferente): las descargas de gis.miteco.gob.es exigen superar
  un desafío ALTCHA (protección frente a accesos automáticos), que no se elude. Si el autor descarga a mano los
  zip y los deja en _originales/snczi/, c2 los usa; si no, las columnas quedan vacías (NO DISPONIBLE).

Los originales pesan más de 50 MB: quedan en data/raw/v19/restricciones/_originales/ (ignorado por git);
se versionan este script, el CSV derivado y los sha256 (manifiesto y data/CHECKSUMS.sha256).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import LIC_IGN, RAIZ, get, registrar  # noqa: E402

FAM = "restricciones"
ORIG = RAIZ / FAM / "_originales"
ORIG.mkdir(parents=True, exist_ok=True)
(RAIZ / FAM / ".gitignore").write_text("_originales/\n", encoding="utf-8")

LIC_MITECO = "MITECO: uso libre y gratuito citando la fuente (CC BY 4.0 en datos.gob.es)"
RN = "https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/servicios/banco-datos-naturaleza/3-rn2000/rn2000-shp.zip"
WFS = ("https://www.ign.es/wfs-inspire/unidades-administrativas?service=WFS&version=2.0.0&request=GetFeature"
       "&typeNames=au:AdministrativeUnit&count=500&startIndex={}")


def bajar(url: str, destino: Path, edicion: str, lic: str, notas: str, timeout: int = 900) -> None:
    if not destino.exists():
        r = get(url, timeout=timeout)
        destino.write_bytes(r.content)
    registrar(FAM, destino, url, edicion, lic, notas)
    print("OK", destino.name, destino.stat().st_size)


bajar(RN, ORIG / "rn2000-shp.zip", "Red Natura 2000, actualización publicada por MITECO (Last-Modified del servidor 08-01-2025)",
      LIC_MITECO, "Original > 50 MB, no versionado (_originales/); ZEC/LIC y ZEPA")

inicio = 0
while True:  # numberMatched del servicio refleja la página, no el total: se pagina hasta una página incompleta
    destino = ORIG / "ign_au" / f"au_{inicio:05d}.gml"
    destino.parent.mkdir(exist_ok=True)
    bajar(WFS.format(inicio), destino, "IGN, WFS INSPIRE Unidades Administrativas (estado del servicio el día de descarga)",
          LIC_IGN, "Página del WFS (500 objetos); original no versionado (_originales/ign_au/)", timeout=1200)
    cab = destino.read_bytes()[:3000].decode("utf-8", "ignore")
    n = int(re.search(r'numberReturned="(\d+)"', cab).group(1))
    print("objetos en la página:", n)
    if n < 500:
        break
    inicio += 500
