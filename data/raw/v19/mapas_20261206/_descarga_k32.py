"""V19 K32: descargas para los mapas del informe (Eurostat NUTS 2 y país; INE proyecciones PROP y saldos migratorios).

Escribe en <copia>/data/raw/v19/mapas_20261206/: CSV tal como los da la API (Eurostat SDMX-CSV) o en formato largo
fecha, periodo, serie, nombre, valor (INE), UTF-8 con LF, y _manifest.csv.
"""
import csv
import datetime as dt
import hashlib
import io
import re
import sys
import time
from pathlib import Path

import pandas as pd
import requests
import truststore

truststore.inject_into_ssl()
OUT = Path(sys.argv[1]) / "data/raw/v19/mapas_20261206"
OUT.mkdir(parents=True, exist_ok=True)
EU = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
INE = "https://servicios.ine.es/wstempus/js/ES/"
MAN = []


def pedir(url, as_json=False):
    for i in range(4):
        try:
            r = requests.get(url, timeout=600, headers={"User-Agent": "Mozilla/5.0"})
            r.raise_for_status()
            return r.json() if as_json else r.content
        except Exception as e:  # noqa: BLE001
            if i == 3:
                raise RuntimeError(f"{url}: {e}") from e
            time.sleep(5 * (i + 1))


def registrar(nombre, urls, titulo, df, col_periodo):
    p = OUT / nombre
    b = df.to_csv(index=False, lineterminator="\n").encode("utf-8")
    p.write_bytes(b)
    per = df[col_periodo].astype(str)
    MAN.append({"fichero": nombre, "url": " | ".join(urls), "titulo": titulo,
                "fecha_descarga_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "sha256": hashlib.sha256(b).hexdigest(), "filas": len(df), "primer_periodo": per.min(),
                "ultimo_periodo": per.max()})
    print("[ok]", nombre, len(df), per.min(), per.max(), flush=True)


FALLOS = []

# 1) Eurostat
EUROSTAT = [
    ("eurostat_lfst_r_lfe2emp.csv", "lfst_r_lfe2emp", ["A.THS_PER.T.Y15-64+Y_GE15."],
     "Empleo por sexo, edad y NUTS 2 (miles); sex=T, age=Y15-64 y Y_GE15"),
    ("eurostat_demo_r_d2jan.csv", "demo_r_d2jan", ["A.NR.T.TOTAL."], "Población a 1 de enero por NUTS 2; sex=T, age=TOTAL"),
    ("eurostat_nama_10r_2gdp.csv", "nama_10r_2gdp", ["A.PPS_EU27_2020_HAB+MIO_EUR."],
     "PIB regional por NUTS 2; unit=PPS_EU27_2020_HAB y MIO_EUR"),
    ("eurostat_htec_emp_reg2.csv", "htec_emp_reg2", ["A.KIS+HTC+TOTAL.THS_PER+PC_EMP.T."],
     "Empleo en alta tecnología y servicios intensivos en conocimiento por NUTS 2; nace_r2=KIS, HTC, TOTAL; unit=THS_PER y PC_EMP; sex=T"),
    ("eurostat_prc_hpi_a.csv", "prc_hpi_a", ["A.TOTAL.I15_A_AVG."], "Índice de precios de vivienda anual; purchase=TOTAL; unit=I15_A_AVG"),
    ("eurostat_demo_gind.csv", "demo_gind", ["A.CNMIGRATRT+JAN."], "Indicadores demográficos por país; indic_de=CNMIGRATRT y JAN"),
]
for nombre, cod, claves, titulo in EUROSTAT:
    try:
        urls, partes = [], []
        for k in claves:
            u = f"{EU}{cod}/{k}?format=SDMX-CSV&startPeriod=2008"
            urls.append(u)
            partes.append(pd.read_csv(io.BytesIO(pedir(u)), dtype=str, keep_default_na=False))
        df = pd.concat(partes, ignore_index=True)
        registrar(nombre, urls, f"Eurostat {cod}: {titulo}", df, "TIME_PERIOD")
    except Exception as e:  # noqa: BLE001
        FALLOS.append(f"{cod}: {e}")
        print("[FALLO]", cod, e, flush=True)


# 2) y 3) INE
def ine_tabla(tid, corto, titulo, nult=100):
    u = f"{INE}DATOS_TABLA/{tid}?nult={nult}"
    try:
        d = pedir(u, as_json=True)
        filas = []
        for s in d:
            for x in s["Data"]:
                f = dt.datetime.fromtimestamp(x["Fecha"] / 1000 + 43200, dt.timezone.utc).date().isoformat()
                filas.append({"fecha": f, "periodo": x.get("Anyo"), "serie": s["COD"], "nombre": s["Nombre"].strip(),
                              "valor": x.get("Valor")})
        df = pd.DataFrame(filas).sort_values(["serie", "fecha"])
        registrar(f"ine_{tid}_{corto}.csv", [u], f"INE tabla {tid}: {titulo}", df, "periodo")
    except Exception as e:  # noqa: BLE001
        FALLOS.append(f"INE {tid}: {e}")
        print("[FALLO] INE", tid, e, flush=True)


tit = {str(t["Id"]): t["Nombre"].strip() for t in pedir(f"{INE}TABLAS_OPERACION/PROP", as_json=True)}
for tid, corto in [("36642", "prop_poblacion_lugar_nacimiento"), ("36648", "prop_inmigraciones_generacion"),
                   ("36650", "prop_emigraciones_generacion"), ("36662", "prop_saldo_migratorio_por_mil"),
                   ("36776", "prop_flujos_inmigracion_lugar_nacimiento"), ("36777", "prop_flujos_emigracion_lugar_nacimiento"),
                   ("36686", "prop_ccaa_inmigraciones_generacion"), ("36688", "prop_ccaa_emigraciones_generacion")]:
    ine_tabla(tid, corto, tit.get(tid, "?"))
tit71 = {str(t["Id"]): t["Nombre"].strip() for t in pedir(f"{INE}TABLAS_OPERACION/71", as_json=True)}
tit455 = {str(t["Id"]): t["Nombre"].strip() for t in pedir(f"{INE}TABLAS_OPERACION/455", as_json=True)}
ine_tabla("24309", "em_saldo_exterior_nacionalidad_nacimiento", "Estadística de Migraciones (2008-2020). " + tit71["24309"])
ine_tabla("24320", "em_saldo_exterior_ccaa_nacionalidad", "Estadística de Migraciones (2008-2020). " + tit71["24320"])
ine_tabla("69758", "emcr_saldos_nacionalidad", "Estadística de Migraciones y Cambios de Residencia (2021-). " + tit455["69758"])

with open(OUT / "_manifest.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(MAN[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(MAN)
print("FALLOS:", FALLOS)
