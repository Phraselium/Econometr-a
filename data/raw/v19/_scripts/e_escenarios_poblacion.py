"""V19.2 · e. escenarios_poblacion: Eurostat EUROPOP2023 (proj_23np), España, todas las variantes.

Guarda el SDMX-CSV original (total y por sexo y edad) y un CSV derivado con la población total
por variante y año hasta 2050.
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import LIC_ESP, LIC_EUROSTAT, RAIZ, descargar, registrar  # noqa: E402

FAM = "escenarios_poblacion"
BASE = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/proj_23np/"
ED = "EUROPOP2023 (proj_23np), última actualización Eurostat según columna LAST UPDATE"

tot = descargar(FAM, "eurostat_proj_23np_ES_total.csv", BASE + "A..T.TOTAL..ES?format=SDMX-CSV", ED, LIC_EUROSTAT,
                "Población total 1 de enero, todas las variantes (BSL, LMIGR, HMIGR, NMIGR, LFRT, LMRT), 2022-2100")
descargar(FAM, "eurostat_proj_23np_ES_sexo_edad.csv", BASE + "A.....ES?format=SDMX-CSV", ED, LIC_EUROSTAT,
          "Todas las variantes, por sexo y edad simple, 2022-2100")

d = pd.read_csv(tot)
out = (d[d.TIME_PERIOD <= 2050][["projection", "TIME_PERIOD", "OBS_VALUE"]]
       .rename(columns={"projection": "variante", "TIME_PERIOD": "anio", "OBS_VALUE": "poblacion"})
       .sort_values(["variante", "anio"]))
deriv = RAIZ / FAM / "europop2023_ES_total_variantes_2022_2050.csv"
out.to_csv(deriv, index=False, lineterminator="\n")
registrar(FAM, deriv, BASE + "A..T.TOTAL..ES?format=SDMX-CSV", ED, LIC_EUROSTAT,
          "Derivado de eurostat_proj_23np_ES_total.csv: variante, anio, poblacion (1 de enero), hasta 2050")
print(out.pivot(index="anio", columns="variante", values="poblacion").loc[[2025, 2035, 2050]])

# INE: Proyecciones de Población 2026-2075 (escenarios de sensibilidad, solo nacional) y Proyección de Hogares
INE = "https://www.ine.es/jaxiT3/files/t/es/csv_bdsc/{}.csv"
ED_INE = "INE, Proyecciones de Población 2026-2075 (edición vigente en INEbase el día de descarga)"
sens = descargar(FAM, "ine_36652_escenarios_sensibilidad.csv", INE.format(36652), ED_INE, LIC_ESP,
                 "Análisis de sensibilidad: población a 1 de enero según escenario (8), sexo, edad y año; separador ';', miles '.' y decimal ','")
descargar(FAM, "ine_36642_poblacion_lugar_nacimiento.csv", INE.format(36642), ED_INE, LIC_ESP,
          "Escenario central: población a 1 de enero por lugar de nacimiento")
descargar(FAM, "ine_54562_hogares_tamano.csv", INE.format(54562),
          "INE, Proyección de Hogares (edición vigente en INEbase el día de descarga)", LIC_ESP,
          "Hogares a 1 de enero por tamaño, nacional, CCAA y provincias")

s2 = pd.read_csv(sens, sep=";", dtype=str, encoding="utf-8-sig")
s2 = s2[(s2.Sexo == "Total") & (s2.Edad == "Todas las edades")].copy()
s2["poblacion"] = s2.Total.str.replace(".", "", regex=False).str.replace(",", ".", regex=False).astype(float).round(0)
s2["anio"] = s2.Periodo.astype(int)
o2 = s2[s2.anio <= 2050][["Escenario", "anio", "poblacion"]].rename(columns={"Escenario": "escenario"})
o2 = o2.sort_values(["escenario", "anio"])
d2 = RAIZ / FAM / "ine_prop_2026_2075_total_escenarios_hasta_2050.csv"
o2.to_csv(d2, index=False, lineterminator="\n")
registrar(FAM, d2, INE.format(36652), ED_INE, LIC_ESP,
          "Derivado de ine_36652: escenario, anio, poblacion total (1 de enero, redondeada a la unidad), hasta 2050")
print(o2.pivot(index="anio", columns="escenario", values="poblacion").loc[[2030, 2050]].T)
