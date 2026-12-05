"""V19.2 · c. restricciones: registro de las láminas del SNCZI descargadas A MANO por el autor (05-12-2026).

El servicio gis.miteco.gob.es/descargas exige superar un desafío ALTCHA, que no se elude de forma automática:
el autor descargó los cuatro zip desde el navegador y aquí solo se copian (si hace falta) a
data/raw/v19/restricciones/_originales/snczi/ (ignorado por git: > 50 MB) y se registran con su sha256.
Uso: python c0_snczi_registro.py [carpeta_de_descargas]
"""
import shutil
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import RAIZ, registrar  # noqa: E402

FAM = "restricciones"
DEST = RAIZ / FAM / "_originales" / "snczi"
BASE = "https://gis.miteco.gob.es/descargas/app/DescargaFichero?f="
LIC = "MITECO: uso libre y gratuito citando al MITECO como autor y propietario"
FICHEROS = {
    "laminasPB-q100.zip": ("Zonas inundables T=100 años (probabilidad media u ocasional), Península y Baleares; "
                           "capa Q100_3Ciclo_PB_20260727 (3.er ciclo)"),
    "laminasCanarias-q100.zip": "Zonas inundables T=100 años, Canarias; capa Q100_2Ciclo_Canarias_20231218_ETRS89 (2.º ciclo)",
    "laminas-zfp-PB.zip": "Zona de flujo preferente, Península y Baleares; capa ZFP_PenBal_sinHipotesis_20260727",
    "laminas-zfp-can.zip": "Zona de flujo preferente, Canarias; capa ZFP_Can_sinHipotesis_20241204",
}

origen = Path(sys.argv[1]) if len(sys.argv) > 1 else None
DEST.mkdir(parents=True, exist_ok=True)
for nombre, desc in FICHEROS.items():
    d = DEST / nombre
    if not d.exists():
        if origen is None:
            raise SystemExit(f"falta {d}: indique la carpeta de descargas")
        shutil.copy2(origen / nombre, d)
    with zipfile.ZipFile(d) as z:  # falla si es la página HTML de la verificación y no un zip
        assert z.testzip() is None, nombre
        assert any(n.lower().endswith(".shp") for n in z.namelist()), nombre
    registrar(FAM, d, BASE + nombre, "SNCZI (MITECO), descarga manual del autor desde el navegador el 05-12-2026",
              LIC, desc + ". Original no versionado (_originales/snczi/)")
    print("OK", nombre, d.stat().st_size)
