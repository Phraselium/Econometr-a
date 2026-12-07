"""V19 · K33 · Conciliación de magnitudes del informe ejecutivo y comprobación automática.

Cada magnitud que el informe repite tiene UNA cifra de referencia: un identificador de
output/v5/cifras_clave.csv, un periodo, una unidad, la forma en que se imprime y la regla
por la que se eligió (fijada antes de mirar el resultado; véase docs/v19/decisiones.md, K33).

    python src/v19/conciliacion.py            # comprueba (make check): sale con 1 ante cualquier discrepancia
    python src/v19/conciliacion.py --escribir  # escribe la tabla (lo llama src/v19/informe_ejecutivo.py)

La comprobación falla si:
  1. la cifra impresa de una magnitud no aparece en el informe con su forma de referencia;
  2. aparece una variante prohibida (una cifra antigua o un periodo distinto para la misma magnitud);
  3. la tabla de conciliación escrita no coincide con la que sale ahora de cifras_clave (tabla caducada);
  4. un identificador de la tabla no existe en cifras_clave.
No escribe nada en el repositorio salvo con --escribir.
"""
from __future__ import annotations

import csv
import html
import io
import math
import re
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
CK_RUTA = RAIZ / "output" / "v5" / "cifras_clave.csv"
INF = RAIZ / "output" / "v19" / "informe_ejecutivo"
TABLA_CSV = INF / "conciliacion.csv"
TABLA_MD = INF / "conciliacion.md"


def n(x: float, d: int = 0) -> str:
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def mil(x: float) -> str:
    return n(round(x, -3))


def mill(x: float, d: int = 2) -> str:
    return n(x / 1e6, d)


def signo(x: float, d: int = 0) -> str:
    return ("+" if x > 0 else "") + n(x, d)


def pct_real(lp: float) -> float:
    return 100 * (math.exp(lp / 100) - 1)


# Cada magnitud: clave, magnitud, id(s), periodo, unidad, cálculo -> texto impreso, regla de elección,
# sensibilidad declarada, variantes prohibidas (regex sobre el texto del informe y de la versión móvil).
# El cálculo recibe c(id, campo="valor").
MAGNITUDES = [
    ("terminadas", "Viviendas terminadas al año, libres y protegidas (referencia)", "V19-P7-TERMINADAS-MEDIA-2021-2025", "2021-2025", "viviendas/año (media)",
     lambda c: f"{mil(c('V19-P7-TERMINADAS-MEDIA-2021-2025'))} viviendas terminadas",
     "Libres (fin de obra) + protegidas (calificaciones definitivas): la misma oferta que descuenta el déficit (K34, orden del autor). Ventana de los hogares nuevos.",
     "Solo libres: V19-P7-TERMINADAS-LIBRES-MEDIA-2021-2025.", [r"\b8[0-9]\.000 viviendas terminadas al año frente", r"terminadas[^.]{0,40}frente(?!(?:(?!\. ).){0,140}2021-2025)"]),
    ("terminadas_escenarios", "Viviendas terminadas al año, libres y protegidas (base de los escenarios)", "V19-P7-TERMINADAS-MEDIA-2024-2025", "2024-2025", "viviendas/año (media)",
     lambda c: f"El ritmo de 2024-2025, {mil(c('V19-P7-TERMINADAS-MEDIA-2024-2025'))}",
     "Los escenarios parten del ritmo más reciente; libres + protegidas.", "Solo libres: V17-D3-PROD-ACTUAL (min de la ficha).", []),
    ("terminadas_boom", "Viviendas terminadas al año, libres y protegidas, en el auge", "V19-P7-TERMINADAS-MEDIA-2005-2007", "2005-2007", "viviendas/año (media)",
     lambda c: "una sexta parte de la de 2005-2007" if 5.5 < c('V19-P7-TERMINADAS-MEDIA-2005-2007') / c('V19-P7-TERMINADAS-MEDIA-2024-2025') < 7.5 else "COCIENTE FUERA DE «SEXTA PARTE»",
     "Misma definición (libres + protegidas) en los dos periodos.", "—", [r"séptima parte", r"de la de 2006\b", r"(?<!menos de )una sexta parte de"]),
    ("hogares_anual", "Hogares nuevos al año", "V19-P8-HOGARES-CAMBIO-2021-2026", "1-1-2021 a 1-1-2026", "hogares/año (media)",
     lambda c: f"{mil(c('V19-P8-HOGARES-CAMBIO-2021-2026') / 5)} hogares nuevos",
     "ECP revisada (adoptada en K29); variación total entre 5.", "—", []),
    ("hogares_total", "Aumento de hogares", "V19-P8-HOGARES-CAMBIO-2021-2026", "1-1-2021 a 1-1-2026", "hogares",
     lambda c: f"{mill(c('V19-P8-HOGARES-CAMBIO-2021-2026'), 2)} millones de hogares",
     "ECP revisada. La descomposición de Shapley usa la edición anterior (V17-D3-HOGARES-CAMBIO-2021-2026) y lo dice.", "—", []),
    ("hogares_por_vivienda", "Hogares nuevos por vivienda terminada", "V19-P7-HOGARES-POR-VIVIENDA-2021-2025", "2021-2025", "hogares por vivienda",
     lambda c: "más de dos hogares y medio por cada vivienda terminada" if 2.5 < c('V19-P7-HOGARES-POR-VIVIENDA-2021-2025') < 2.75 else "COCIENTE FUERA DE «DOS Y MEDIO»",
     "Cociente de las dos medias anteriores (libres + protegidas).", "—", [r"\btres hogares por cada vivienda", r"La causa:"]),
    ("saldo_migratorio", "Saldo migratorio exterior (ciclo actual)", "V19-P9-FLUJO-MEDIA-RECIENTE", "2022-2025", "personas/año (media)",
     lambda c: f"{n(c('V19-P9-FLUJO-MEDIA-RECIENTE') / 1000)} mil",
     "Estadística de Migraciones (EM/EMCR) en los ciclos con dato (2008-2013, 2014-2019 y el actual) y en la pág. de horizonte.", "—", []),
    ("saldo_migratorio_crisis", "Saldo migratorio exterior, crisis", "V19-P9-FLUJO-MEDIA-2008-2013", "2008-2013", "personas/año (media)",
     lambda c: f"{signo(c('V19-P9-FLUJO-MEDIA-2008-2013') / 1000)} mil", "Misma serie que el ciclo actual (revisión independiente).", "Crecimiento no vegetativo (V12-B1): +115 mil.", [r"\+115 mil"]),
    ("saldo_migratorio_recuperacion", "Saldo migratorio exterior, recuperación", "V19-P9-FLUJO-MEDIA-2014-2019", "2014-2019", "personas/año (media)",
     lambda c: f"{signo(c('V19-P9-FLUJO-MEDIA-2014-2019') / 1000)} mil", "Ídem.", "Crecimiento no vegetativo (V12-B1): +212 mil.", [r"\+212 mil"]),
    ("prod_10a", "Producción constante que cierra la brecha central en 10 años", "V19-P1-PROD-CIERRE-2036", "2026-2035", "viviendas/año",
     lambda c: f"cerrar en 2036 (no en 2041): {mil(c('V19-P1-PROD-CIERRE-2036'))}",
     "Mismos supuestos (atraso, hogares del INE, reposición) que el objetivo de 2041 (revisión independiente).", "V17-D3-PROD-NECESARIA-10A usaba otro déficit y otros hogares.", [r"(?<![\d.])223\.000"]),
    ("prod_2041", "Producción constante que cierra la brecha central en 2041", "V19-P1-PROD-CIERRE-2041", "2026-2040", "viviendas/año",
     lambda c: f"por igual desde 2026 serían {mil(c('V19-P1-PROD-CIERRE-2041'))}",
     "Escenario migratorio central del INE; atraso con el trimestre 2025T4-2026T1 incluido.", "Según el escenario migratorio del INE: mínimo y máximo de V19-P6-PROD-CIERRE-2041-MIGR.", []),
    ("multiplo_2041", "Múltiplo de la producción actual que hay que alcanzar desde 2031 para cerrar la brecha en 2041", "V19-P1-PROD-CIERRE-2041-RAMPA / V19-P7-TERMINADAS-MEDIA-2024-2025", "2031-2040", "veces",
     lambda c: f"{n(c('V19-P1-PROD-CIERRE-2041-RAMPA') / c('V19-P7-TERMINADAS-MEDIA-2024-2025'), 1)} veces lo actual",
     "Una sola cifra de titular (revisión del v13, n.º 1): el múltiplo medio (×2,3) se retira.", "—", [r"casi triplicar", r"Sin (casi )?triplicar", r"más que duplicar", r"×2,3"]),
    ("objetivo_rampa_2041", "Producción desde 2031 que cierra la brecha en 2041 con la subida gradual", "V19-P1-PROD-CIERRE-2041-RAMPA", "2031-2040", "viviendas/año",
     lambda c: f"unas {mil(c('V19-P1-PROD-CIERRE-2041-RAMPA'))} al año",
     "Misma rampa que el escenario central (la actual hasta 2027, subida lineal hasta 2031); el múltiplo medio ×n es la media 2026-2040 de esa senda (2.ª revisión).", "—", []),
    ("brecha_ritmo", "Brecha en 2041 al ritmo actual", "V19-P1-BRECHA-2041-RITMO-ACTUAL", "1-1-2041", "viviendas",
     lambda c: f"{mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} millones de viviendas en 2041",
     "Ritmo 2024-2025 (libres + protegidas) mantenido.", "Mínimo y máximo de la ficha, por atraso inicial.", []),
    ("escenario_central", "Año de cierre con el triple gradual (escenario central)", "V19-P1-CIERRE-X3-RAMPA", "2026-2041", "año",
     lambda c: f"la cierra a 1 de enero de {int(c('V19-P1-CIERRE-X3-RAMPA'))}",
     "El escenario central es el triple gradual (lo ya visado no se adelanta); se da siempre con la parte de supuestos en que no cierra antes de 2041.",
     "Ver escenario_central_no_cierra.", [r"escenario (?:central|base)[^.]{0,40}(?:se cierra|cierra la brecha)[^.]{0,30}2038", r"cierra hacia 20\d\d"]),
    ("escenario_central_no_cierra", "Combinaciones de supuestos en que el triple gradual no cierra antes de 2041", "V19-P1-CIERRE-X3-RAMPA-NO-CIERRA", "2026-2041", "% de la rejilla",
     lambda c: f"no en 2041 en el {n(c('V19-P1-CIERRE-X3-RAMPA-NO-CIERRA'))} % de las combinaciones",
     "Siempre junto al año de cierre; recuento sin ponderar, no una probabilidad (2.ª revisión).", "Según cómo se construye la rejilla: mínimo y máximo de V19-P1-CIERRE-X3-RAMPA-NO-CIERRA-RANGO.", [r"% de los supuestos"]),
    ("cierre_x3", "Año de cierre con el triple desde 2026 (cota optimista)", "V19-P1-CIERRE-X3", "2026-2041", "año",
     lambda c: f"la brecha está cerrada a 1 de enero de {int(c('V19-P1-CIERRE-X3'))} con los supuestos centrales",
     "Se presenta como cota optimista, con su parte de supuestos sin cierre.", "Mínimo y máximo de la ficha.", [r"cierra la brecha a lo largo de"]),
    ("cierre_vacias", "Año de cierre con el triple desde 2026 y las vacías movilizadas en diez años", "V19-P1-CIERRE-X3-VACIAS-10A", "2026-2041", "año",
     lambda c: f"adelantan el cierre a {int(c('V19-P1-CIERRE-X3-VACIAS-10A'))}, frente a {int(c('V19-P1-CIERRE-X3'))}",
     "Misma producción (triple desde 2026) con y sin vacías; vacías repartidas en diez años, no todas en 2026 (3.ª revisión).",
     "Con el triple gradual: V19-P1-CIERRE-X3-RAMPA-VACIAS-10A.", [r"adelantan el cierre a 2031"]),
    ("alquiler_nuevo", "Renta de los contratos nuevos de alquiler, España", "V19-P7-IPVA-NUEVOS-2021-2024", "2021-2024", "%",
     lambda c: f"+{n(c('V19-P7-IPVA-NUEVOS-2021-2024'), 1)} %",
     "Dato nacional del IPVA del INE; la comunidad con la subida más alta, como contexto (3.ª revisión).", "Contratos en vigor: V19-P7-IPVA-EXISTENTES-2021-2024.",
     [r"donde hay datos"]),
    ("ue_rango_2022", "Puesto de España en la UE: subida del precio real y saldo migratorio, 2022-2025", "V19-P9-EU-RANGO-PRECIO-2022", "2022-2025", "puesto",
     lambda c: f"{int(c('V19-P9-EU-RANGO-PRECIO-2022'))}.ª de {int(c('V19-P9-EU-N-PRECIO-2022'))} en precio",
     "Misma ventana para precio y migración en el título (3.ª revisión).", "Saldo migratorio 2022-2025: V19-P9-EU-RANGO-MIGRACION-2022; desde 2015: V19-P9-EU-RANGO-*.",
     [r"destaca más por su saldo migratorio que por la subida"]),
    ("tipos_rango", "Parte de la subida real desde 2022 asociada a los tipos de interés", "V19-P7-TIPOS-PARTE-VENTANA-COMPLETA", "2022T3-2026T2", "%",
     lambda c: f"({n(c('V19-P7-TIPOS-PARTE-VENTANA-COMPLETA'))} % si se cuenta la subida",
     "El signo depende de si se cuenta la subida de tipos de 2022-2023; se da el rango con la bajada desde 2024 (V18-C5I-2022T3-2026T2-00-E7-P), no un reparto (3.ª revisión).", "—",
     [r"y un 19 % a los tipos"]),
    ("empleo_2041", "Ocupados adicionales en construcción para cerrar la brecha en 2041", "V19-P1-EMPLEO-INCREMENTO-2041", "2026-2040", "ocupados",
     lambda c: f"unos {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041'))} ocupados más",
     "Misma producción que el objetivo de 2041 (3.ª revisión).", "Rango por productividad e industrialización.", []),
    ("empleo_top5", "Parte del empleo nuevo 2015-2025 en las cinco provincias con más empleo en 2015", "V19-P9-PROV-TOP5FIJO-CUOTA-EMPLEO-NUEVO", "2015-2025", "%",
     lambda c: f"{n(c('V19-P9-PROV-TOP5FIJO-CUOTA-EMPLEO-NUEVO'))} %",
     "Conjunto fijado en 2015, no elegido por el resultado (3.ª revisión).", "—", [r"provincias que más (?:empleo crean|crecen)"]),
    ("deficit_2125", "Déficit acumulado 2021-2025 sin bajas", "V19-P7-DEFICIT-2021-2025", "2021-2025", "viviendas",
     lambda c: f"{mil(c('V19-P7-DEFICIT-2021-2025', 'min'))} a {mil(c('V19-P7-DEFICIT-2021-2025', 'max'))} según cómo se midan",
     "Variantes con la oferta libre + protegida o del Catastro (2.ª revisión).", "Con la variante sin protegida (descartada): máximo 888.000 (L3-DEF-2125).", [r"888\.000"]),
    ("empleo_10a", "Ocupados adicionales en construcción para cerrar la brecha en 10 años", "V19-P1-EMPLEO-INCREMENTO-10A", "2026-2035", "ocupados",
     lambda c: f"en 10 años, unos {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-10A'))}",
     "Necesidad a 10 años y producción de partida de este informe (2.ª revisión).", "Rango por productividad e industrialización.", [r"426\.000 ocupados"]),
    ("pob_6areas_2020", "Parte del aumento de población 2020-2025 en las seis mayores áreas urbanas", "V19-P5-CUOTA-POB-6AREAS-2020-2025", "2020-2025", "%",
     lambda c: f"{n(c('V19-P5-CUOTA-POB-6AREAS-2020-2025'))} %", "Se da junto a 2015-2025 porque la comparación con el resto cambia por periodo (2.ª revisión).", "—",
     [r"allí se terminan menos viviendas por habitante nuevo", r"apenas cubre", r"Madrid no publica", r"\d+ % de las viviendas nuevas"]),
    ("credito_actual", "Crédito para vivienda sobre el PIB (último dato)", "V17-B5-CREDITO-PIB", "2026-06", "% del PIB",
     lambda c: f"{n(c('V17-B5-CREDITO-PIB'))} % del PIB", "Último dato publicado.", "—", []),
    ("credito_pico", "Máximo del crédito para vivienda sobre el PIB", "V19-P7-CREDITO-PIB-PICO", "2010T2", "% del PIB",
     lambda c: f"{n(c('V19-P7-CREDITO-PIB-PICO'))} % en 2010",
     "El máximo de la serie, con su fecha; a final de 2007 era el 58 %.", "Con el PIB sin desestacionalizar el máximo cae en 2010T4 (meseta).",
     [r"62 % en 2007", r"m[aá]ximo[^.]{0,25}(?:de|en) 2007\)"]),
    ("jovenes", "Personas de 30 a 34 años que viven con sus padres", "V10-ATL-A11", "2025", "%",
     lambda c: f"{n(c('V10-ATL-A11'), 1)} %", "Último año de la ECV (microdatos, no versionados en el repositorio).", "IC 95 % de la ficha.", []),
    ("sobrecarga", "Inquilinos de mercado en sobrecarga (más del 40 % de la renta)", "V10-ATL-A1", "2025", "%",
     lambda c: f"{n(c('V10-ATL-A1'), 1)} %",
     "Indicador oficial por hogar (ECV/Eurostat); sustituye al alquiler de un contrato nuevo sobre la renta de una persona.",
     "IC 95 % de la ficha.", [r"\b42 %[^.]{0,60}(?:renta|ingres)[^.]{0,30}(?:una persona|individual)", r"apenas se nota"]),
    ("esfuerzo_joven", "Esfuerzo mediano de alquiler, 18-29 años", "V10-ATL-A8", "2025", "% de la renta del hogar",
     lambda c: f"{n(c('V10-ATL-A8'), 1)} %", "Mediana por hogar (ECV).", "IC 95 % de la ficha.", []),
    ("emancipacion_ue", "Mediana de la UE-27 de la edad de emancipación", "CA-EU-emancipacion-nivel", "2025", "años",
     lambda c: f"mediana de la UE: {n(float(re.search(r'mediana ([0-9.]+)', str(c('CA-EU-emancipacion-nivel', 'cobertura'))).group(1)), 1)}",
     "La mediana (en cobertura), no el percentil 25 (min).", "—", [r"mediana de la UE: 2[34],\d"]),
    ("vt_real_2008", "Valor tasado real frente a 2008", "V19-P7-VT-REAL-FRENTE-2008", "2008T1-2026T2", "% (deflactor del PIB)",
     lambda c: f"un {n(-c('V19-P7-VT-REAL-FRENTE-2008'))} % con el valor tasado y un {n(-c('V19-P7-IPV-REAL-FRENTE-PICO'))} % con el índice de transacciones",
     "Deflactor del PIB; se da con la medida del INE (IPV) al lado (3.ª revisión).", "—", []),
    ("cuota_pob_6areas", "Parte del aumento de población en las seis mayores áreas urbanas", "V19-P5-CUOTA-POB-6AREAS", "2015-2025", "%",
     lambda c: f"{n(c('V19-P5-CUOTA-POB-6AREAS'))} %",
     "Las seis áreas con más población (AUDES), todos los municipios (provincias v6 abiertas en K33 y bloques municipales V15/V16 en K34): Madrid, Barcelona, Valencia, Sevilla, Málaga y Bilbao.",
     "Con la exclusión municipal de V15/V16: 51,8 %.", [r"\b69 % de la poblaci[oó]n nueva", r"69,5 %", r"Seis [aá]reas: 6\d %", r"Asturias central entra en lugar"]),
    ("provincias_q_alto", "Provincias con la vivienda reciente por encima de 1,25 veces el coste de reposición", "V19-P6-PROV-Q-SOBRE-GG-OBRA-NUEVA; V19-P6-PROV-Q-N-OBRA-NUEVA", "2024", "provincias",
     lambda c: f"{int(c('V19-P6-PROV-Q-SOBRE-GG-OBRA-NUEVA'))} de {int(c('V19-P6-PROV-Q-N-OBRA-NUEVA'))}",
     "Medida principal: precio de la vivienda de hasta 5 años, con los cuatro trimestres de 2024. El valor tasado de todo el parque, como sensibilidad.",
     "Valor tasado: V19-P1-PROV-Q-SOBRE-GG y V19-P1-PROV-Q-BAJO-075.", [r"\b4 de 40\b"]),
    ("atraso_alto", "Parte del déficit en provincias con precio > 1,25 × coste", "V19-P6-ATRASO-CUOTA-Q-ALTO-OBRA-NUEVA", "2024", "% de la necesidad acumulada",
     lambda c: f"{n(c('V19-P6-ATRASO-CUOTA-Q-ALTO-OBRA-NUEVA'))} % de la necesidad acumulada", "Misma medida principal; necesidad acumulada = déficit más demanda latente (2.ª revisión).", "—", [r"\b(?:36|45|19) % del déficit", r"\b35 % del déficit"]),
    ("atraso_medio", "Parte del déficit en provincias con precio en torno al coste", "V19-P6-ATRASO-CUOTA-Q-MEDIO-OBRA-NUEVA", "2024", "% de la necesidad acumulada",
     lambda c: f"{n(c('V19-P6-ATRASO-CUOTA-Q-MEDIO-OBRA-NUEVA'))} % de la necesidad acumulada", "Misma medida principal; necesidad acumulada = déficit más demanda latente (2.ª revisión).", "—", [r"\b(?:36|45|19) % del déficit", r"\b23 % del déficit"]),
    ("atraso_bajo", "Parte del déficit en provincias con precio < 0,75 × coste", "V19-P6-ATRASO-CUOTA-Q-BAJO-OBRA-NUEVA", "2024", "% de la necesidad acumulada",
     lambda c: f"{n(c('V19-P6-ATRASO-CUOTA-Q-BAJO-OBRA-NUEVA'))} % de la necesidad acumulada", "Misma medida principal; necesidad acumulada = déficit más demanda latente (2.ª revisión).", "—", [r"\b(?:36|45|19) % del déficit", r"\b42 % del déficit"]),
    ("precio_ciclo_1", "Precio real, expansión", "V18-C5-1995T1-2007T4-00-NOEXPL-P", "1995T1-2007T4", "% real (deflactor del PIB), 100×(e^Δ−1)",
     lambda c: f"{signo(pct_real(c('V18-C5-1995T1-2007T4-00-NOEXPL-P')))} %",
     "Una unidad y unas ventanas para todos los ciclos: las de la contabilidad (nivel de partida: trimestre anterior a la ventana).",
     "Con el IPC y las ventanas de V8: +112 % (V8-OBS).", [r"\+112 %"]),
    ("precio_ciclo_2", "Precio real, crisis", "V18-C5-2008T1-2013T4-00-NOEXPL-P", "2008T1-2013T4", "% real (deflactor del PIB)",
     lambda c: f"{signo(pct_real(c('V18-C5-2008T1-2013T4-00-NOEXPL-P')))} %", "Ídem.", "Con el IPC y las ventanas de V8: −36 %.", [r"[−-]36 %"]),
    ("precio_ciclo_3", "Precio real, recuperación", "V18-C5-2014T1-2019T4-00-NOEXPL-P", "2014T1-2019T4", "% real (deflactor del PIB)",
     lambda c: f"{signo(pct_real(c('V18-C5-2014T1-2019T4-00-NOEXPL-P')))} %", "Ídem.", "—", []),
    ("precio_ciclo_actual", "Precio real, ciclo actual", "V18-C5-2022T3-2026T2-00-NOEXPL-P", "2022T3-2026T2", "% real (deflactor del PIB)",
     lambda c: f"{signo(pct_real(c('V18-C5-2022T3-2026T2-00-NOEXPL-P')), 1)} %", "Ídem.", "—", []),
    ("parte_inmigracion", "Parte de la subida real desde 2022 asociada a la inmigración (magnitudes de la literatura)", "V18-C5I-2022T3-2026T2-00-E3-P / V18-C5-2022T3-2026T2-00-NOEXPL-P", "2022T3-2026T2", "% de la subida (log)",
     lambda c: f"un {n(100 * c('V18-C5I-2022T3-2026T2-00-E3-P') / c('V18-C5-2022T3-2026T2-00-NOEXPL-P'))} % a la inmigración",
     "Una sola descomposición por página (contabilidad V18); el SVAR de V8 se cita aparte como otro método y no se suma.",
     "Intervalo de la ficha; población extranjera hasta 2024 (declarado en el pie).", [r"no explican la subida nacional\.", r"no pueden explicar"]),
    ("parte_tipos", "Parte de la subida real desde 2022 asociada a los tipos de interés", "V18-C5I-2022T3-2026T2-00-E7-P / V18-C5-2022T3-2026T2-00-NOEXPL-P", "2022T3-2026T2", "% de la subida (log)",
     lambda c: f"un {n(100 * c('V18-C5I-2022T3-2026T2-00-E7-P') / c('V18-C5-2022T3-2026T2-00-NOEXPL-P'))} % (",
     "Ídem; solo la bajada del tipo de los ocho últimos trimestres (declarado en el pie).", "Ventana desde 2021T4: pendiente (no reproducible desde el repositorio).", [r"descarta el crédito como motor"]),
    ("siu_espana", "Viviendas pendientes en el suelo en desarrollo (SIU)", "V19-P5-SIU-PENDIENTES-ESPANA", "SIU 2026", "viviendas",
     lambda c: f"{mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} millones de viviendas pendientes",
     "Todos los municipios del SIU (sin exclusiones).", "—", [r"4,6 millones de viviendas pendientes", r"6,2 millones de viviendas pendientes"]),
    ("siu_6areas", "Viviendas pendientes en el SIU por hogar nuevo, seis mayores áreas", "V19-P5-SIU-PENDIENTES-6AREAS", "SIU 2026; hogares 2026-2040", "viviendas por hogar nuevo",
     lambda c: f"{n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} por hogar nuevo",
     "El agregado oculta áreas por debajo de 1; la lista de áreas se da con el recuento de las que quedan por debajo (V19-P5-SIU-AREAS-BAJO-1).",
     "Con un 50 % más de densidad: máximo de la ficha.", [r"1,04 por hogar nuevo", r"1,16 por hogar nuevo", r"Alicante-Elche \(0,6"]),
]


def leer_ck() -> pd.DataFrame:
    return pd.read_csv(CK_RUTA, dtype={"id": str}).set_index("id")


def tabla(ck: pd.DataFrame) -> list[dict]:
    def c(id_: str, campo: str = "valor"):
        v = ck.loc[id_, campo]
        return v if campo == "cobertura" else float(v)

    filas = []
    for clave, mag, ids, periodo, unidad, f, regla, sens, _ in MAGNITUDES:
        filas.append({"clave": clave, "magnitud": mag, "id": ids, "periodo": periodo, "unidad": unidad,
                      "impreso": f(c), "regla": regla, "sensibilidad": sens})
    return filas


def texto(ruta: Path) -> str:
    s = ruta.read_text(encoding="utf-8")
    s = re.sub(r"<script.*?</script>|<style.*?</style>", " ", s, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", " ", s))
    return re.sub(r"\s+", " ", t).replace("−", "-")


def a_csv(filas: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(filas[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(filas)
    return buf.getvalue()


def a_md(filas: list[dict]) -> str:
    out = ["# Conciliación de magnitudes del informe ejecutivo", "",
           "Una cifra de referencia por magnitud, con su periodo, su unidad y su identificador en output/v5/cifras_clave.csv. "
           "La regla de elección se fijó antes de ver el resultado (K33). `make check` (src/v19/conciliacion.py) falla si el informe "
           "imprime otra cifra o una variante prohibida.", "",
           "| Magnitud | Cifra impresa | Periodo | Unidad | Identificador | Regla | Sensibilidad declarada |",
           "|---|---|---|---|---|---|---|"]
    for r in filas:
        out.append("| " + " | ".join(str(r[k]).replace("|", "/") for k in ("magnitud", "impreso", "periodo", "unidad", "id", "regla", "sensibilidad")) + " |")
    return "\n".join(out) + "\n"


def escribir() -> None:
    filas = tabla(leer_ck())
    TABLA_CSV.write_text(a_csv(filas), encoding="utf-8")
    TABLA_MD.write_text(a_md(filas), encoding="utf-8")


def comprobar() -> list[str]:
    errores = []
    ck = leer_ck()
    for _, _, ids, *_ in MAGNITUDES:
        for id_ in re.split(r"\s*[;/]\s*", ids):
            if id_ not in ck.index:
                errores.append(f"identificador inexistente en cifras_clave: {id_}")
    if errores:
        return errores
    filas = tabla(ck)
    if not TABLA_CSV.exists() or TABLA_CSV.read_text(encoding="utf-8") != a_csv(filas):
        errores.append(f"{TABLA_CSV.relative_to(RAIZ)} caducada: regenerar con src/v19/informe_ejecutivo.py")
    t_inf = texto(INF / "index.html")
    t_mov = texto(INF / "movil.html")
    for fila, (*_, prohibidos) in zip(filas, MAGNITUDES):
        if fila["impreso"].replace("−", "-") not in t_inf:
            errores.append(f"[{fila['clave']}] el informe no imprime la cifra de referencia «{fila['impreso']}» ({fila['id']}, {fila['periodo']})")
        for pat in prohibidos:
            for nombre, t in (("informe", t_inf), ("móvil", t_mov)):
                m = re.search(pat, t)
                if m:
                    errores.append(f"[{fila['clave']}] variante prohibida en {nombre}: «{t[max(0, m.start() - 40):m.end() + 20]}»")
    return errores


def main() -> int:
    if "--escribir" in sys.argv:
        escribir()
        print(f"conciliación: {len(MAGNITUDES)} magnitudes -> {TABLA_CSV.relative_to(RAIZ)}")
        return 0
    errores = comprobar()
    for e_ in errores:
        print("CONCILIACIÓN:", e_)
    print(f"conciliación V19: {len(MAGNITUDES)} magnitudes, {len(errores)} discrepancias")
    return 1 if errores else 0


if __name__ == "__main__":
    raise SystemExit(main())
