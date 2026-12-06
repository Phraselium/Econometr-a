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
    ("terminadas", "Viviendas terminadas al año (referencia)", "V19-P7-TERMINADAS-MEDIA-2021-2025", "2021-2025", "viviendas/año (media)",
     lambda c: f"{mil(c('V19-P7-TERMINADAS-MEDIA-2021-2025'))} viviendas terminadas",
     "Misma ventana que los hogares nuevos (1-1-2021 a 1-1-2026), para que el cociente compare lo mismo.",
     "Ritmo 2024-2025 (84.000, V17-D3-PROD-ACTUAL): base de los escenarios; último año, 2025 (81.000).",
     [r"\b8[0-9]\.000 viviendas terminadas al año frente(?!(?:(?!\. ).){0,140}2021-2025)"]),
    ("terminadas_escenarios", "Viviendas terminadas al año (base de los escenarios)", "V17-D3-PROD-ACTUAL", "2024-2025", "viviendas/año (media)",
     lambda c: f"{mil(c('V17-D3-PROD-ACTUAL'))} en 2024-2025",
     "Los escenarios parten del ritmo más reciente, no de la media de cinco años.", "—", []),
    ("hogares_anual", "Hogares nuevos al año", "V19-P8-HOGARES-CAMBIO-2021-2026", "1-1-2021 a 1-1-2026", "hogares/año (media)",
     lambda c: f"{mil(c('V19-P8-HOGARES-CAMBIO-2021-2026') / 5)} hogares nuevos",
     "ECP revisada (adoptada en K29); variación total entre 5.", "—", []),
    ("hogares_total", "Aumento de hogares", "V19-P8-HOGARES-CAMBIO-2021-2026", "1-1-2021 a 1-1-2026", "hogares",
     lambda c: f"{mill(c('V19-P8-HOGARES-CAMBIO-2021-2026'), 2)} millones de hogares",
     "ECP revisada. La descomposición de Shapley usa la edición anterior (V17-D3-HOGARES-CAMBIO-2021-2026, 376 hogares más) y lo dice.",
     "—", []),
    ("hogares_por_vivienda", "Hogares nuevos por vivienda terminada", "V19-P7-HOGARES-POR-VIVIENDA-2021-2025", "2021-2025", "hogares por vivienda",
     lambda c: f"{n(c('V19-P7-HOGARES-POR-VIVIENDA-2021-2025'), 1)} hogares nuevos por cada vivienda terminada",
     "Cociente de las dos medias anteriores.", "—", []),
    ("saldo_migratorio", "Saldo migratorio exterior (ciclo actual)", "V19-P9-FLUJO-MEDIA-RECIENTE", "2022-2025", "personas/año (media)",
     lambda c: f"{n(c('V19-P9-FLUJO-MEDIA-RECIENTE') / 1000)} mil",
     "Media de los años completos del ciclo actual; la misma en la página de ciclos y en la de horizonte.", "—", []),
    ("prod_10a", "Producción necesaria para cerrar el déficit en 10 años", "V17-D3-PROD-NECESARIA-10A", "2026-2035", "viviendas/año",
     lambda c: f"{mil(c('V17-D3-PROD-NECESARIA-10A'))}",
     "Objetivo distinto del de cierre en 2041; ambos se rotulan.", "Rango por déficit inicial: 205.000-241.000.", []),
    ("prod_2041", "Producción constante que cierra la brecha central en 2041", "V19-P1-PROD-CIERRE-2041", "2026-2040", "viviendas/año",
     lambda c: f"(central: {mil(c('V19-P1-PROD-CIERRE-2041'))})",
     "Escenario migratorio central del INE.", "174.000-275.000 según el escenario migratorio del INE.", []),
    ("brecha_ritmo", "Brecha en 2041 al ritmo actual", "V19-P1-BRECHA-2041-RITMO-ACTUAL", "1-1-2041", "viviendas",
     lambda c: f"{mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} millones de viviendas en 2041",
     "Ritmo 2024-2025 mantenido.", "1,9-2,4 millones por supuestos.", []),
    ("escenario_central", "Brecha en 2041 con el triple gradual (escenario central)", "V19-P1-BRECHA-2041-X3-RAMPA", "1-1-2041", "viviendas",
     lambda c: f"unas {mil(c('V19-P1-BRECHA-2041-X3-RAMPA'))}",
     "El escenario central es el triple gradual (lo ya visado no se adelanta); el triple desde 2026 es la cota optimista.",
     "De 0 a 440.000; no cierra en el 78 % de los supuestos.", [r"escenario (?:central|base)[^.]{0,40}(?:se cierra|cierra la brecha)[^.]{0,30}2038"]),
    ("cierre_x3", "Año de cierre con el triple desde 2026 (cota optimista)", "V19-P1-CIERRE-X3", "2026-2041", "año",
     lambda c: f"a lo largo de {int(c('V19-P1-CIERRE-X3'))}",
     "Se presenta como cota optimista, no como escenario central.", "2037-2040.", []),
    ("cierre_vacias", "Año de cierre con el triple desde 2026 y las vacías", "V19-P1-CIERRE-X3-VACIAS", "2026-2041", "año",
     lambda c: f"adelantan el cierre a {int(c('V19-P1-CIERRE-X3-VACIAS'))}, frente a {int(c('V19-P1-CIERRE-X3'))}",
     "Misma producción (triple desde 2026) con y sin vacías, para que la comparación sea limpia.", "—", []),
    ("credito_actual", "Crédito para vivienda sobre el PIB (último dato)", "V17-B5-CREDITO-PIB", "2026-06", "% del PIB",
     lambda c: f"{n(c('V17-B5-CREDITO-PIB'))} % del PIB",
     "Último dato publicado.", "—", []),
    ("credito_pico", "Máximo del crédito para vivienda sobre el PIB", "V19-P7-CREDITO-PIB-PICO", "2010T2", "% del PIB",
     lambda c: f"{n(c('V19-P7-CREDITO-PIB-PICO'))} % en 2010",
     "El máximo de la serie, con su fecha; a final de 2007 era el 58 %.", "—",
     [r"62 % en 2007", r"m[aá]ximo[^.]{0,25}(?:de|en) 2007\)"]),
    ("jovenes", "Personas de 30 a 34 años que viven con sus padres", "V10-ATL-A11", "2025", "%",
     lambda c: f"{n(c('V10-ATL-A11'), 1)} %", "Último año de la ECV.", "IC 95 %: 30,8-32,5.", []),
    ("sobrecarga", "Inquilinos de mercado en sobrecarga (más del 40 % de la renta)", "V10-ATL-A1", "2025", "%",
     lambda c: f"{n(c('V10-ATL-A1'), 1)} %",
     "Indicador oficial por hogar (ECV/Eurostat); sustituye al alquiler de un contrato nuevo sobre la renta de una persona.",
     "IC 95 %: 24,4-29,2.", [r"\b42 %[^.]{0,60}(?:renta|ingres)[^.]{0,30}(?:una persona|individual)"]),
    ("esfuerzo_joven", "Esfuerzo mediano de alquiler, 18-29 años", "V10-ATL-A8", "2025", "% de la renta del hogar",
     lambda c: f"{n(c('V10-ATL-A8'), 1)} %", "Mediana por hogar (ECV).", "IC 95 %: 19,8-23,2.", []),
    ("vt_real_2008", "Valor tasado real frente a 2008", "V19-P7-VT-REAL-FRENTE-2008", "2008T1-2026T2", "% (deflactor del PIB)",
     lambda c: f"real un {n(-c('V19-P7-VT-REAL-FRENTE-2008'))} % por debajo de 2008", "Deflactor del PIB.", "—", []),
    ("cuota_pob_6areas", "Parte del aumento de población en las seis mayores áreas urbanas", "V19-P5-CUOTA-POB-6AREAS", "2015-2025", "%",
     lambda c: f"{n(c('V19-P5-CUOTA-POB-6AREAS'))} %",
     "Regla fijada: las seis áreas con más población (AUDES), todas las provincias. Con las 10 provincias reservadas abiertas entra Asturias central en lugar de Alicante-Elche.",
     "Con Alicante-Elche en lugar de Asturias central: 55 %.",
     [r"\b69 % de la poblaci[oó]n nueva", r"69,5 %", r"Seis [aá]reas: 6\d %"]),
    ("cuota_viv_6areas", "Parte de las viviendas nuevas en las seis mayores áreas urbanas", "V19-P5-CUOTA-VIV-6AREAS", "2015-2025", "%",
     lambda c: f"{n(c('V19-P5-CUOTA-VIV-6AREAS'))} %", "Misma regla y periodo que la población.", "—", [r"44 % de las viviendas nuevas"]),
    ("provincias_q_alto", "Provincias con la vivienda reciente por encima de 1,25 veces el coste de reposición", "V19-P6-PROV-Q-SOBRE-GG-OBRA-NUEVA; V19-P6-PROV-Q-N-OBRA-NUEVA", "2024", "provincias",
     lambda c: f"{int(c('V19-P6-PROV-Q-SOBRE-GG-OBRA-NUEVA'))} de {int(c('V19-P6-PROV-Q-N-OBRA-NUEVA'))}",
     "Medida principal: precio de la vivienda de hasta 5 años (lo que compite con la obra nueva). El valor tasado de todo el parque, como sensibilidad.",
     "Valor tasado: 5 de 50 por encima de 1,25 y 34 por debajo de 0,75 (41 % del déficit).", [r"\b4 de 40\b"]),
    ("atraso_alto", "Parte del déficit en provincias con precio > 1,25 × coste", "V19-P6-ATRASO-CUOTA-Q-ALTO-OBRA-NUEVA", "2024", "% del déficit",
     lambda c: f"{n(c('V19-P6-ATRASO-CUOTA-Q-ALTO-OBRA-NUEVA'))} % del déficit", "Misma medida principal.", "—", [r"\b35 % del déficit"]),
    ("atraso_medio", "Parte del déficit en provincias con precio en torno al coste", "V19-P6-ATRASO-CUOTA-Q-MEDIO-OBRA-NUEVA", "2024", "% del déficit",
     lambda c: f"{n(c('V19-P6-ATRASO-CUOTA-Q-MEDIO-OBRA-NUEVA'))} % del déficit", "Misma medida principal.", "—", [r"\b23 % del déficit"]),
    ("atraso_bajo", "Parte del déficit en provincias con precio < 0,75 × coste", "V19-P6-ATRASO-CUOTA-Q-BAJO-OBRA-NUEVA", "2024", "% del déficit",
     lambda c: f"{n(c('V19-P6-ATRASO-CUOTA-Q-BAJO-OBRA-NUEVA'))} % del déficit", "Misma medida principal.", "—", [r"\b42 % del déficit"]),
    ("precio_ciclo_1", "Precio real, expansión", "V18-C5-1995T1-2007T4-00-NOEXPL-P", "1995T1-2007T4", "% real (deflactor del PIB), 100×(e^Δ−1)",
     lambda c: f"{signo(pct_real(c('V18-C5-1995T1-2007T4-00-NOEXPL-P')))} %",
     "Una unidad y unas ventanas para todos los ciclos: las de la contabilidad de la subida y el gráfico del precio.",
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
     "Intervalo: de −20 a 42 % de la subida.", []),
    ("parte_tipos", "Parte de la subida real desde 2022 asociada a los tipos de interés", "V18-C5I-2022T3-2026T2-00-E7-P / V18-C5-2022T3-2026T2-00-NOEXPL-P", "2022T3-2026T2", "% de la subida (log)",
     lambda c: f"un {n(100 * c('V18-C5I-2022T3-2026T2-00-E7-P') / c('V18-C5-2022T3-2026T2-00-NOEXPL-P'))} % a los tipos de interés",
     "Ídem.", "Intervalo: de 12 a 27 %. Ventana desde 2021T4: pendiente (no reproducible desde el repositorio).", []),
    ("parte_sin_reparto", "Parte de la subida real desde 2022 sin reparto fiable", "V18-AUX-JE-NOEXPL-2022T3-2026T2-P / V18-C5-2022T3-2026T2-00-NOEXPL-P", "2022T3-2026T2", "% de la subida (log)",
     lambda c: f"el {n(100 * c('V18-AUX-JE-NOEXPL-2022T3-2026T2-P') / c('V18-C5-2022T3-2026T2-00-NOEXPL-P'))} % restante",
     "Ídem; sustituye a la cifra en puntos (10,2 frente a 9,5 del SVAR, que es otro método).", "—", []),
    ("siu_espana", "Viviendas pendientes en el suelo en desarrollo (SIU)", "V19-P5-SIU-PENDIENTES-ESPANA", "SIU 2026", "viviendas",
     lambda c: f"{mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} millones de viviendas pendientes",
     "Todos los municipios del SIU, incluidas las provincias antes reservadas.", "—", [r"4,6 millones de viviendas pendientes"]),
    ("siu_6areas", "Viviendas pendientes en el SIU por hogar nuevo, seis mayores áreas", "V19-P5-SIU-PENDIENTES-6AREAS", "SIU 2026; hogares 2026-2040", "viviendas por hogar nuevo",
     lambda c: f"{n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} por hogar nuevo",
     "El agregado oculta áreas por debajo de 1 (Madrid, Barcelona, Valencia y Alicante-Elche) y otras holgadas (Sevilla 4,15).",
     "Con un 50 % más de densidad: valor máximo de la ficha.", [r"1,04 por hogar nuevo"]),
]


def leer_ck() -> pd.DataFrame:
    return pd.read_csv(CK_RUTA, dtype={"id": str}).set_index("id")


def tabla(ck: pd.DataFrame) -> list[dict]:
    def c(id_: str, campo: str = "valor") -> float:
        return float(ck.loc[id_, campo])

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
