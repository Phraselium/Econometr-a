"""V19 · Informe ejecutivo de vivienda (pieza 1 de 3): respuesta primero, estructura piramidal, un mensaje y un gráfico por página.

Divulgación de cifras ya publicadas en cifras_clave y de tablas de detalle de output/v19 (sin análisis nuevo, capa C4 donde aplica).
Escribe output/v19/informe_ejecutivo/index.html. Sin red.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

import pandas as pd

ALCANCE_TERRITORIAL = "sin lectura de datos"   # solo lee cifras_clave y salidas ya generadas (guarda de fuga v6 de check_v17)
RAIZ = Path(__file__).resolve().parents[2]
OUT = RAIZ / "output" / "v19" / "informe_ejecutivo"
CK = pd.read_csv(RAIZ / "output" / "v5" / "cifras_clave.csv").set_index("id")
V19 = RAIZ / "output" / "v19"


def c(id_: str, campo: str = "valor") -> float:
    return float(CK.loc[id_, campo])


def n(x: float, d: int = 0) -> str:
    s = f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s


def mil(x: float) -> str:
    """Miles redondeados: 83.700 -> «84.000»."""
    return n(round(x, -3))


def e(x) -> str:
    return html.escape(str(x))


# ------------------------------------------------------------------ datos
PROD = c("V17-D3-PROD-ACTUAL")
BOOM = c("V17-D3-PROD-BOOM")
HOG_ANUAL = c("V17-D3-HOGARES-CAMBIO-2021-2026") / 5
NEC10, NEC10_MIN, NEC10_MAX = c("V17-D3-PROD-NECESARIA-10A"), c("V17-D3-PROD-NECESARIA-10A", "min"), c("V17-D3-PROD-NECESARIA-10A", "max")
DEF_MIN, DEF_MAX = c("L3-DEF-2124-SINBAJAS", "min"), c("L3-DEF-2124-SINBAJAS", "max")
TRAY = pd.read_csv(V19 / "p1_trayectorias.csv")
PROV = pd.read_csv(V19 / "p1_umbral_provincial.csv", dtype={"cod_prov": str})
AREAS = pd.read_csv(V19 / "p5_areas.csv")
MIG = pd.read_csv(V19 / "p6_escenarios_migratorios.csv")
SEIS = ["Área de Madrid", "Área de Barcelona", "Área de Sevilla", "Área de Málaga", "Área de Valencia", "Área de Alicante - Elche"]
con = PROV[PROV.q_central.notna() & (PROV.atraso_central > 0)]
banda = pd.cut(con.q_central, [0, 0.75, 1.25, 99], labels=["bajo", "medio", "alto"])
ATRASO_BANDA = (100 * con.groupby(banda, observed=False).atraso_central.sum() / con.atraso_central.sum()).to_dict()
N_BANDA = con.groupby(banda, observed=False).size().to_dict()
N_PROV = int(PROV.q_central.notna().sum())


# ------------------------------------------------------------------ piezas de maquetación
def barras(filas, maximo, fmt=lambda v: n(v), marca=None, marca_txt=""):
    """Barras horizontales en HTML. filas: (etiqueta, valor, clase)."""
    out = ['<div class="bars">']
    for et, v, cl in filas:
        w = max(0.0, min(82.0, 82 * v / maximo))   # el 18 % restante deja sitio a la etiqueta
        out.append(f'<div class="br"><span class="bl">{e(et)}</span><span class="bt"><i class="{cl}" style="width:{w:.1f}%"></i>'
                   f'<b>{e(fmt(v))}</b></span></div>')
    if marca is not None:
        out.append(f'<div class="mk" style="--x:{82 * marca / maximo:.1f}%"><span>{e(marca_txt)}</span></div>')
    out.append("</div>")
    return "".join(out)


def pagina(num, seccion, titulo, cuerpo, fuente, ancla=""):
    a = f' id="{ancla}"' if ancla else ""
    return (f'<section class="pg"{a}><header class="ph"><span>{e(seccion)}</span><span>{num}</span></header>'
            f'<h2>{titulo}</h2>{cuerpo}<footer class="pf">{fuente}</footer></section>')


def lado(grafico, puntos):
    li = "".join(f"<li>{p}</li>" for p in puntos)
    return f'<div class="two"><div class="ex">{grafico}</div><ul class="so">{li}</ul></div>'


# ------------------------------------------------------------------ páginas
P = []
# 2. Respuesta (pirámide)
msgs = [
    ("Cuánto", f"Se termina una vivienda por cada tres hogares nuevos",
     [f"{mil(PROD)} viviendas al año (2024-2025) frente a {mil(HOG_ANUAL)} hogares nuevos al año (2021-2025)",
      f"Déficit acumulado 2021-2024: de {mil(DEF_MIN)} a {mil(DEF_MAX)} viviendas"]),
    ("Dónde", "La demanda se concentra en seis áreas urbanas que han construido y tienen suelo en menor proporción",
     [f"{n(c('V19-P5-CUOTA-POB-6AREAS'))} % del aumento de la población, {n(c('V19-P5-CUOTA-VIV-6AREAS'))} % de las viviendas nuevas y {n(c('V19-P5-CUOTA-SOLARES-6AREAS'))} % de los solares",
      f"Suelo en desarrollo: {n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} viviendas pendientes por hogar nuevo, sin contar el atraso"]),
    ("A qué precio", "Construir a precio de mercado solo cubre el coste en pocos mercados",
     [f"{int(N_BANDA['alto'])} de {N_PROV} provincias con precio por encima de 1,25 veces el coste mínimo; reúnen el {n(ATRASO_BANDA['alto'])} % del atraso",
      f"{int(N_BANDA['bajo'])} provincias por debajo de 0,75 veces, con el {n(ATRASO_BANDA['bajo'])} % del atraso"]),
    ("Cuándo", "Cerrar la brecha antes de 2041 exige triplicar la producción, y la migración mueve la meta",
     [f"Con el triple desde 2026, cierre en {int(c('V19-P1-CIERRE-X3'))}; con una subida gradual quedan unas {mil(c('V19-P1-BRECHA-2041-X3-RAMPA'))} en 2041",
      f"Producción que cierra en 2041: de {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'min'))} a {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'max'))} al año según el saldo migratorio"]),
]
caj = "".join(f'<div class="pk"><span class="k">{e(k)}</span><h3>{e(t)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>' for k, t, xs in msgs)
P.append(pagina(2, "La respuesta",
                "España necesita más vivienda sobre todo donde se concentra el empleo; allí, construir cierra la brecha hacia el final de la década de 2030 solo si la producción se triplica y el suelo se ejecuta",
                f'<div class="pyr"><div class="gt">Idea central: el problema de cantidad es nacional, pero el de precio es local. Donde el precio supera el coste, la palanca es producir más y antes; donde no lo supera, la producción a precio de mercado no llega y la necesidad pide otros instrumentos.</div><div class="kl">{caj}</div></div>',
                "Fuentes: cifras_clave del proyecto (V17-D3, L3, V19-P1, P5 y P6); detalle en las páginas siguientes. Todo lo que sigue es descriptivo o calibración (capa C4): asociaciones y cuentas, no efectos.", "respuesta"))

# 3. Producción frente a hogares
g = barras([("Viviendas terminadas, media 2005-2007", BOOM, "c2"), ("Hogares nuevos al año, 2021-2025", HOG_ANUAL, "c1"),
            ("Producción necesaria para cerrar el déficit en 10 años", NEC10, "c1 h"), ("Viviendas terminadas, media 2024-2025", PROD, "c3")],
           600_000, fmt=mil)
P.append(pagina(3, "1. Cuánto falta", f"Se termina una vivienda por cada tres hogares que se forman: harían falta unas {mil(NEC10)} al año durante diez años, casi el triple de hoy",
                lado(g, [f"La producción actual ({mil(PROD)} al año) es un séptimo de la del auge de 2005-2007.",
                         f"Para cerrar el déficit en diez años y absorber los hogares nuevos harían falta de {mil(NEC10_MIN)} a {mil(NEC10_MAX)} viviendas al año.",
                         f"El déficit acumulado 2021-2024 va de {mil(DEF_MIN)} a {mil(DEF_MAX)} viviendas según la corrección de la EPA y de las terminadas."]),
                "Fuentes: MIVAU (viviendas terminadas), INE (Estadística Continua de Población, hogares), cálculo del proyecto (V17-D3-PROD-ACTUAL, -PROD-BOOM, -HOGARES-CAMBIO-2021-2026, -PROD-NECESARIA-10A; L3-DEF-2124-SINBAJAS).", "cuanto"))

# 4. Calendario (gráfico de líneas en JS)
tr = {k: [round(v / 1e3) for v in TRAY[k]] for k in TRAY.columns if k != "a_1_de_enero"}
datos_lineas = {"anios": TRAY.a_1_de_enero.tolist(), "series": [
    {"k": "Ritmo actual", "v": tr["ritmo_actual_constante"], "c": "var(--g2)"},
    {"k": "El doble", "v": tr["x2_constante"], "c": "var(--g1)"},
    {"k": "El triple, subida gradual", "v": tr["x3_rampa"], "c": "var(--navy)", "d": 1},
    {"k": "El triple desde 2026", "v": tr["x3_constante"], "c": "var(--cyan)"}]}
hog = barras([("2026-2030", c("V19-P1-HOGARES-2026-2030"), "c1"), ("2036-2040", c("V19-P1-HOGARES-2036-2040"), "c1")], 1_100_000, fmt=mil)
P.append(pagina(4, "1. Cuánto falta", f"Al ritmo actual la brecha crece hasta unos {n(c('V19-P1-BRECHA-2041-RITMO-ACTUAL') / 1e6, 1)} millones en 2041; solo el triple la cierra antes, hacia {int(c('V19-P1-CIERRE-X3'))}",
                '<div class="two"><div class="ex"><div class="fig" id="lineas" role="img" aria-label="Brecha de vivienda 2026-2041 según la producción"></div>'
                '<p class="cap">Brecha de vivienda a 1 de enero, miles de viviendas (atraso central; negativa = superávit contable)</p></div>'
                f'<div class="so"><ul><li>La formación de hogares proyectada por el INE cae a menos de la mitad entre quinquenios:</li></ul>{hog}<ul>'
                f'<li>Aun así, el doble de la producción deja unas {mil(c("V19-P1-BRECHA-2041-X2"))} viviendas sin cubrir en 2041.</li>'
                f'<li>En la rejilla de incertidumbre, el triple no cierra antes de 2041 en el {n(c("V19-P1-CIERRE-X3-NO-CIERRA"))} % de las combinaciones, y en el {n(c("V19-P1-CIERRE-X3-RAMPA-NO-CIERRA"))} % si la subida es gradual.</li></ul></div></div>',
                "Fuentes: INE, Proyección de Hogares 2026-2041; v5.1 (atraso y reposición); V17 (producción). Calendario contable de la brecha de stock (capa C4, calibración). V19-P1-BRECHA-2041-*, V19-P1-CIERRE-X3*, V19-P1-HOGARES-*; trayectorias en output/v19/p1_trayectorias.csv.", "calendario"))

# 5. Concentración por áreas
g = barras([("Aumento de la población, 2015-2025", c("V19-P5-CUOTA-POB-6AREAS"), "c1"), ("Aumento de los afiliados, 2015-2024", c("V19-P5-CUOTA-EMP-6AREAS"), "c1"),
            ("Hogares nuevos proyectados, 2026-2040", c("V19-P5-CUOTA-HOGARES-6AREAS"), "c1"), ("Aumento de las viviendas, 2015-2025", c("V19-P5-CUOTA-VIV-6AREAS"), "c3"),
            ("Solares (suelo urbano vacante), 2026", c("V19-P5-CUOTA-SOLARES-6AREAS"), "c3")], 100, fmt=lambda v: n(v) + " %")
P.append(pagina(5, "2. Dónde falta", f"Seis áreas urbanas absorbieron el {n(c('V19-P5-CUOTA-POB-6AREAS'))} % de la población nueva, pero solo el {n(c('V19-P5-CUOTA-VIV-6AREAS'))} % de las viviendas nuevas y tienen el {n(c('V19-P5-CUOTA-SOLARES-6AREAS'))} % de los solares",
                lado(g, ["Las seis mayores áreas urbanas analizadas: Madrid, Barcelona, Sevilla, Málaga, Valencia y Alicante-Elche.",
                         f"Allí se añadieron {n(c('V19-P5-VIV-POR-100-HAB-6AREAS'))} viviendas por cada 100 habitantes nuevos; en el resto, {n(c('V19-P5-VIV-POR-100-HAB-RESTO'))}.",
                         "Cuotas sobre el territorio analizado: sin diez provincias reservadas para la validación del proyecto ni municipios de bloques sellados (Valencia pierde el 44 % de su área)."]),
                "Fuentes: MIVAU, Atlas Digital de las Áreas Urbanas 2026; INE, padrón; Seguridad Social, afiliados por municipio; Catastro. V19-P5-CUOTA-*; detalle en output/v19/p5_areas.csv.", "donde"))

# 6. Viviendas por 100 habitantes nuevos, por área
a = AREAS.set_index("area")
filas = [(x.replace("Área de ", ""), float(a.loc[x, "viv_por_100_hab_nuevos"]), "c1" if x != "Área de Sevilla" else "c2") for x in SEIS]
filas.append(("Fuera de las grandes áreas", float(a.loc["Fuera de las grandes áreas urbanas", "viv_por_100_hab_nuevos"]), "c3"))
g = barras(filas, 150, fmt=lambda v: n(v), marca=c("V19-P5-VIV-POR-100-HAB-RESTO"), marca_txt="Resto del territorio analizado")
P.append(pagina(6, "2. Dónde falta", "En las grandes áreas que más crecen se ha construido una vivienda por cada cuatro o cinco habitantes nuevos",
                lado(g, ["Madrid, Barcelona, Valencia, Málaga y Alicante-Elche están entre 18 y 26 viviendas por 100 habitantes nuevos.",
                         "Sevilla es la excepción porque su población analizada apenas creció en 2015-2025: el cociente es alto por el denominador.",
                         "Fuera de las grandes áreas el cociente supera 100: pesan las segundas residencias y los municipios que pierden población. No indica sobreoferta útil."]),
                "Fuentes: Catastro (unidades urbanas residenciales, territorio común), INE padrón, MIVAU áreas urbanas. Descriptivo; output/v19/p5_areas.csv (viv_por_100_hab_nuevos); V19-P5-VIV-POR-100-HAB-*.", ""))

# 7. Empleo
g = barras([("2002-2007", c("V19-P2-CUOTA-TOP5-CREC-2002-2007"), "c2"), ("2014-2019", c("V19-P2-CUOTA-TOP5-CREC-2014-2019"), "c1"),
            ("2019-2024", c("V19-P2-CUOTA-TOP5-CREC-2019-2024"), "c1 h")], 60, fmt=lambda v: n(v, 1) + " %",
           marca=c("V19-P2-CUOTA-TOP5-EMPLEO"), marca_txt="Su peso en el empleo")
P.append(pagina(7, "2. Dónde falta", f"Las cinco provincias con más empleo se llevaron la mitad del empleo nuevo de 2019-2024, más que su peso",
                lado(g, [f"Su peso en el empleo total es del {n(c('V19-P2-CUOTA-TOP5-EMPLEO'), 1)} %: en 2014-2019 y 2019-2024 se llevaron más empleo nuevo que ese peso; en el auge de 2002-2007, algo menos.",
                         f"En 2014-2024 las provincias grandes crecieron más que las pequeñas (pendiente de Gibrat {n(c('V19-P2-GIBRAT-2014-2024'), 2)}, distinta de cero).",
                         "La proyección del INE mantiene el reparto territorial de la inmigración de 2021-2024, de modo que la concentración futura es en parte un supuesto."]),
                "Fuentes: INE, EPA (ocupados por provincia, medias anuales hasta 2024). V19-P2-CUOTA-TOP5-*, V19-P2-GIBRAT-2014-2024. Asociación descriptiva (C4).", ""))

# 8. Suelo en desarrollo por área
filas = []
for x in SEIS:
    v = a.loc[x, "siu_pendientes_sobre_hogares"]
    if pd.notna(v):
        filas.append((x.replace("Área de ", ""), float(v), "c1" if v >= 1 else "c4"))
g = barras(filas, 4.5, fmt=lambda v: n(v, 2), marca=1.0, marca_txt="1 vivienda por hogar nuevo")
P.append(pagina(8, "2. Dónde falta", f"El suelo en desarrollo de las grandes áreas da para los hogares nuevos y poco más: {n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} viviendas por hogar, sin contar el atraso",
                lado(g, [f"Si solo se ejecuta el 75 % de lo previsto, {n(c('V19-P5-SIU-PENDIENTES-6AREAS', 'min'), 2)}; con un 50 % más de densidad, {n(c('V19-P5-SIU-PENDIENTES-6AREAS', 'max'), 2)}.",
                         "Barcelona, Alicante-Elche y la parte analizada de Valencia no llegan a una vivienda por hogar nuevo; Sevilla y Málaga la superan.",
                         f"A escala nacional el suelo no se agota: unos 7 millones de viviendas planificadas (Banco de España) frente a {n(c('V19-P1-NECESIDAD-ACUM-2041') / 1e6, 2)} millones necesarias a 2041.",
                         f"Las zonas inundables cubren al menos el {n(c('V19-P5-INUNDABLE-6AREAS'), 1)} % de esas áreas y la Red Natura 2000 el {n(c('V19-P5-NATURA-6AREAS'), 1)} %."]),
                "Fuentes: MIVAU, Sistema de Información Urbana (viviendas previstas pendientes, datos de 26-11-2026); MITECO (SNCZI, Red Natura 2000); Banco de España, Informe Anual 2025, cap. 2. V19-P5-SIU-*, -INUNDABLE-, -NATURA-; V19-P1-NECESIDAD-ACUM-2041.", ""))

# 9. Precio frente a coste por provincia
q = PROV[PROV.q_central.notna()].sort_values("q_central", ascending=False)
filas = "".join(
    f'<div class="dr"><span>{e(r.provincia)}</span><span class="dt"><i style="--x:{min(100, 100 * r.q_central / 2):.1f}%" class="{"hi" if r.q_central > 1.25 else "lo" if r.q_central < 0.75 else "md"}"></i></span><b>{n(r.q_central, 2)}</b></div>'
    for r in q.itertuples())
dots = (f'<div class="dots"><div class="band" style="--a:37.5%;--b:62.5%"></div><div class="axl" style="--x:37.5%">0,75</div><div class="axl" style="--x:62.5%">1,25</div>{filas}</div>'
        '<p class="cap">Valor tasado de la vivienda libre 2024 sobre el coste mínimo de producir con suelo y margen (coste central); escala de 0 a 2</p>')
P.append(pagina(9, "3. A qué precio", f"Solo en {int(N_BANDA['alto'])} de {N_PROV} provincias el precio supera con holgura el coste de producir; en {int(N_BANDA['bajo'])} queda claramente por debajo",
                lado(dots, ["Coste mínimo: construcción por contrata de 1.375 €/m² (1.100-1.645), más suelo (20 %) y margen (17 %), según Glaeser y Gyourko (2018).",
                            "Por encima de 1,25: Madrid, Gipuzkoa, Barcelona y Bizkaia. Málaga queda justo por debajo y pasa por encima con el precio de la vivienda de hasta 5 años.",
                            f"Con el valor tasado nacional el cociente es {n(c('V19-P1-Q-NACIONAL'), 2)}: el promedio esconde mercados muy distintos.",
                            "El valor tasado medio mezcla obra nueva y usada y municipios pequeños con capitales: es una foto de 2024, no una prueba de que no haya escasez."]),
                "Fuentes: MIVAU, valor tasado de la vivienda libre 2024; UVE, IVE y APCE (costes, juicio experto); Glaeser y Gyourko (2018). V19-P1-PROV-Q-*, V19-P1-Q-NACIONAL, V19-P6-PROV-Q-SOBRE-GG-OBRA-NUEVA; detalle en output/v19/p1_umbral_provincial.csv.", "precio"))

# 10. Atraso por banda
st = "".join(f'<i class="{k}" style="width:{ATRASO_BANDA[b]:.1f}%"><span>{n(ATRASO_BANDA[b])} %</span></i>' for b, k in (("alto", "hi"), ("medio", "md"), ("bajo", "lo")))
leg = (f'<div class="lg"><span class="hi">Precio por encima de 1,25 veces el coste ({int(N_BANDA["alto"])} provincias)</span>'
       f'<span class="md">Entre 0,75 y 1,25 ({int(N_BANDA["medio"])})</span><span class="lo">Por debajo de 0,75 ({int(N_BANDA["bajo"])})</span></div>')
P.append(pagina(10, "3. A qué precio", f"El atraso se reparte en dos mundos: un {n(ATRASO_BANDA['alto'])} % en cuatro provincias donde construir es rentable y un {n(ATRASO_BANDA['bajo'])} % donde el precio no cubre el coste",
                lado(f'<div class="stk">{st}</div>{leg}<p class="cap">Reparto del atraso de vivienda de las {len(con)} provincias analizadas con dato, según el cociente precio/coste</p>',
                     ["En las cuatro provincias caras (Madrid, Barcelona, Gipuzkoa, Bizkaia) más producción tiene comprador al precio que la paga.",
                      "Donde el precio no cubre el coste, la promoción a precio de mercado no se financia: la necesidad que mide el atraso pide parque existente, vivienda protegida o ayudas a la renta.",
                      "La franja intermedia es la más sensible al coste de construir y a la financiación."]),
                "Fuentes: v5.1 (atraso provincial), MIVAU (valor tasado), calibración de costes. V19-P1-ATRASO-CUOTA-Q-BAJO; reparto por banda calculado sobre output/v19/p1_umbral_provincial.csv.", ""))

# 11. Migración
m = MIG[(MIG.fuente == "INE 2026-2075") & (MIG.forma == "constante")].set_index("escenario")
orden = ["Saldo migratorio nulo", "Fecundidad y saldo migratorio bajos", "Saldo migratorio bajo", "Central", "Saldo migratorio alto", "Fecundidad y saldo migratorio altos"]
g = barras([(x, float(m.loc[x, "prod_cierre_2041"]), "c1 h" if x == "Central" else "c1" if x != "Saldo migratorio nulo" else "c3") for x in orden], 300_000, fmt=mil,
           marca=PROD * 3, marca_txt="El triple de la producción actual")
P.append(pagina(11, "4. Hasta cuándo", f"La meta depende sobre todo de la migración: cerrar la brecha en 2041 exige de {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'min'))} a {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'max'))} viviendas al año según el escenario del INE",
                lado(g, [f"Con saldo migratorio bajo, el triple cierra la brecha en {int(c('V19-P6-CIERRE-X3-SALDO-BAJO'))}; con saldo alto quedan unas {mil(c('V19-P6-BRECHA-2041-X3-SALDO-ALTO'))} viviendas en 2041.",
                         f"Hogares nuevos 2026-2040: de {n(c('V19-P6-HOGARES-2026-2040-MIGR', 'min') / 1e6, 2)} a {n(c('V19-P6-HOGARES-2026-2040-MIGR', 'max') / 1e6, 2)} millones (central {n(c('V19-P6-HOGARES-2026-2040-MIGR') / 1e6, 2)}).",
                         "Sin migración la población caería y la brecha se cerraría pronto: es un escenario de referencia, no una previsión.",
                         "Las variantes de Eurostat (EUROPOP2023) dan un intervalo parecido."]),
                "Fuentes: INE, Proyecciones de Población 2026-2075 y Proyección de Hogares; Eurostat, EUROPOP2023. Hogares escalados por la población de cada escenario (calibración, C4). V19-P6-*; output/v19/p6_escenarios_migratorios.csv.", "cuando"))

# 12. Implicaciones (matriz)
cel = [("Polos con precio por encima del coste", "Madrid, Barcelona, Gipuzkoa, Bizkaia; Málaga en el límite",
        ["Producir más y antes: suelo ya urbanizado, ejecución del planeamiento y plazos", "Densidad y regeneración donde el suelo en desarrollo no llega (Barcelona, Valencia, Alicante-Elche)", "Transporte que amplíe el mercado de cada polo a su corona"]),
       ("Mercados en torno al coste", f"{int(N_BANDA['medio'])} provincias entre 0,75 y 1,25",
        ["Coste de construir y financiación del promotor deciden si la producción llega", "Seguimiento anual del cociente precio/coste"]),
       ("Mercados con precio por debajo del coste", f"{int(N_BANDA['bajo'])} provincias, con el {n(ATRASO_BANDA['bajo'])} % del atraso",
        ["La producción a precio de mercado no cubre el coste con estos supuestos", "Encajan mejor el parque existente (vacías, rehabilitación), la vivienda protegida y las ayudas a la renta", "Atención a la infravivienda y el hacinamiento, que el cociente no ve"]),
       ("En todo el territorio", "Lo que mueve la meta nacional",
        ["El saldo migratorio y la formación de hogares", "La capacidad del sector: empleo en construcción y productividad", "Las medidas auditadas de la parte VII del documento final, con su nivel de evidencia"])]
mat = "".join(f'<div class="cell c{i}"><h3>{e(t)}</h3><p class="sub">{e(s)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>' for i, (t, s, xs) in enumerate(cel))
P.append(pagina(12, "5. Qué implica", "No hay una sola política de vivienda que encaje en todo el país: el instrumento depende de si el precio cubre el coste de producir",
                f'<div class="mat">{mat}</div>',
                "Lectura del proyecto a partir de las páginas anteriores: qué instrumentos son compatibles con los datos en cada tipo de mercado. No es una evaluación de efectos ni una recomendación de partido; la parte VII del documento final audita cada medida con su evidencia.", "implica"))

# 13. Confianza
filas = [("La producción no cubre la formación de hogares", "Dos fuentes oficiales; rango por corrección de la EPA", "Alta (C1-C2)"),
         ("La demanda se concentra en las grandes áreas", "Padrón, afiliación y Catastro; áreas oficiales del MIVAU", "Alta (descriptivo)"),
         ("El suelo en desarrollo es escaso en los polos", "SIU con cobertura parcial; no localiza los sectores", "Media"),
         ("El precio supera el coste en pocos mercados", "Coste calibrado con fuentes sectoriales; valor tasado medio", "Media (calibración)"),
         ("Año de cierre de la brecha", "Calendario contable; depende de hogares, reposición y migración", "Baja-media (rejilla amplia)"),
         ("Efecto de construir sobre el precio o el alquiler", "Ningún diseño propio supera las pruebas; literatura de otros países", "No medido en España")]
tb = "".join(f"<tr><td>{e(a_)}</td><td>{e(b_)}</td><td>{e(c_)}</td></tr>" for a_, b_, c_ in filas)
P.append(pagina(13, "Confianza", "Las cantidades y la concentración son sólidas; el precio frente al coste y el calendario son calibraciones; el efecto de construir sobre los precios no está medido",
                f'<table class="stack"><thead><tr><th>Afirmación</th><th>Base</th><th>Confianza</th></tr></thead><tbody>{tb}</tbody></table>',
                "Escala del proyecto: C1 hecho, C2 cota, C3 efecto, C4 exploratorio. Nada de este informe es C3. Diez provincias están reservadas para una validación posterior y no entran en las cuentas provinciales ni de áreas (Madrid sí, por decisión del autor).", "confianza"))

# 14. Método y piezas
P.append(pagina(14, "Método y fuentes", "Este informe es la pieza ejecutiva; el detalle técnico y la reproducción están en el documento final y en el repositorio",
                '<div class="three"><div><h3>1. Informe ejecutivo</h3><p>Este documento: la respuesta, el hilo conductor y un gráfico por mensaje.</p></div>'
                '<div><h3>2. Documento técnico</h3><p>Documento final del proyecto: métodos, réplicas, auditoría de medidas y de discurso público, fe de erratas.</p></div>'
                '<div><h3>3. Anexo y repositorio</h3><p>Cada cifra tiene un identificador en cifras_clave y se reproduce sin red con make. Método de esta ampliación: docs/v19/metodologia.md.</p></div></div>'
                '<p class="note">Fuentes por autoridad: INE, MIVAU, Catastro, Seguridad Social, MITECO, Eurostat, Banco de España; literatura revisada (Glaeser y Gyourko, 2018; Hsieh y Moretti, 2019; Saiz, 2010); fuentes sectoriales para los costes (UVE, IVE, APCE).</p>',
                "Autor: Borja Romero, economista (firma individual, independiente). Generado por src/v19/informe_ejecutivo.py desde output/v5/cifras_clave.csv y output/v19. Versión preliminar del 5 de diciembre de 2026.", "metodo"))

nav = [("respuesta", "Respuesta"), ("cuanto", "Cuánto"), ("donde", "Dónde"), ("precio", "A qué precio"), ("cuando", "Hasta cuándo"), ("implica", "Qué implica"), ("confianza", "Confianza"), ("metodo", "Método")]
NAV = "".join(f'<a href="#{a_}">{t}</a>' for a_, t in nav)

CSS = """
/* VOICE: consultancy executive report, answer first, calm and exact
   IDEA: a strategy deck printed as a bound report, one message per page
   PICTURE: each page's exhibit; the pyramid of messages on page 2
   COLOUR and TYPE: navy field with one cyan accent and greys; IBM Plex Sans
   LAYOUT: stacked landscape pages, action title, exhibit left, so-what right */
:root{color-scheme:light dark;--navy:#0A2240;--cyan:#0096D6;--g1:#5E6B7A;--g2:#A9B3BF;--g3:light-dark(#E7EBF0,#26313F);
--bg:light-dark(#EEF1F5,#0B111A);--pg:light-dark(#FFFFFF,#121B27);--ink:light-dark(#14202E,#E6EAF0);--mut:light-dark(#5E6B7A,#9AA6B4);--ln:light-dark(#DCE1E8,#2A3646);--nv:light-dark(#0A2240,#8DB3E0)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "IBM Plex Sans",system-ui,sans-serif;overflow-x:clip}
.cover{background:var(--navy);color:#fff;padding:clamp(40px,7vw,96px) max(5vw,16px) clamp(32px,5vw,64px)}
.cover .in{max-width:1180px;margin:0 auto}
.cover small{font-size:14px;color:#9FC3E8}
.cover h1{font-size:clamp(30px,4.4vw,50px);line-height:1.06;margin:.35em 0 .4em;max-width:24ch;text-wrap:balance;font-weight:600}
.cover p{max-width:62ch;color:#D5E2F0;margin:.3em 0}
.cover .kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:36px;border-top:1px solid #2C4A70;padding-top:20px}
.kpis b{display:block;font-size:clamp(26px,3.2vw,38px);font-weight:600;color:#fff;line-height:1.1}
.kpis span{font-size:14px;color:#B9CCE0}
nav.toc{position:relative;z-index:2;background:var(--pg);border-bottom:1px solid var(--ln)}
nav.toc .scroll{display:flex;gap:4px;max-width:1180px;margin:0 auto;padding:0 max(2vw,8px);overflow-x:auto}
nav.toc a{flex:none;padding:13px 12px;color:var(--ink);text-decoration:none;font-size:14px;border-bottom:3px solid transparent}
nav.toc a:hover,nav.toc a:focus-visible{border-color:var(--cyan);outline:none}
@media(min-width:900px){nav.toc{position:sticky;top:0}}
main{padding:28px max(3vw,10px) 64px}
.pg{max-width:1180px;margin:0 auto 28px;background:var(--pg);border:1px solid var(--ln);padding:clamp(20px,3.4vw,44px) clamp(18px,3.6vw,52px) 22px;scroll-margin-top:64px}
.ph{display:flex;justify-content:space-between;font-size:13px;color:var(--mut);border-bottom:2px solid var(--nv);padding-bottom:8px;margin-bottom:18px}
.ph span:first-child{color:var(--nv);font-weight:600}
.pg h2{font-size:clamp(21px,2.3vw,28px);line-height:1.2;margin:0 0 22px;color:var(--nv);font-weight:600;text-wrap:balance;max-width:60ch}
.pf{margin-top:24px;border-top:1px solid var(--ln);padding-top:10px;font-size:13px;color:var(--mut)}
.two{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:clamp(20px,3vw,44px);align-items:start}
.so{margin:0;padding:0}.so ul{margin:0;padding:0}
.so li,.so>li{list-style:none;padding:0 0 12px 18px;position:relative}
.so li::before{content:"";position:absolute;left:0;top:.62em;width:8px;height:8px;background:var(--cyan)}
.cap{font-size:13px;color:var(--mut);margin:8px 0 0}
.bars{position:relative;display:grid;gap:12px;padding-top:4px;padding-bottom:0}.bars:has(.mk){padding-bottom:26px}
.br{display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr);gap:12px;align-items:center}
.bl{font-size:14px;line-height:1.25}
.bt{position:relative;display:flex;align-items:center;gap:8px;height:30px}
.bt i{display:block;height:100%;background:var(--navy);flex:none}
.bt b{font-weight:600;font-size:14px;white-space:nowrap}
:root:not([data-theme=light]) .bt i.c1{background:light-dark(var(--navy),#5D8FCC)}
.bt i.c2{background:var(--g2)}.bt i.c3{background:var(--cyan)}.bt i.c4{background:#C8553D}.bt i.h{box-shadow:inset 0 0 0 2px var(--cyan)}
.mk{position:absolute;top:0;bottom:0;left:calc(15em + 12px);width:calc(100% - 15em - 12px);pointer-events:none}
.mk::before{content:"";position:absolute;top:0;bottom:24px;left:var(--x);border-left:2px dashed var(--g1)}
.mk span{position:absolute;bottom:0;left:var(--x);transform:translateX(-50%);font-size:13px;color:var(--mut);white-space:nowrap}
.fig{position:relative;min-height:360px}.fig>svg{position:absolute;inset:0;width:100%;height:100%}
.pyr .gt{background:var(--navy);color:#fff;padding:18px 22px;font-size:17px;line-height:1.45}
.kl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:12px}
.pk{border:1px solid var(--ln);border-top:4px solid var(--cyan);padding:14px 16px}
.pk .k{font-size:13px;color:var(--mut)}.pk h3{font-size:17px;line-height:1.25;margin:4px 0 8px;color:var(--nv)}
.pk ul{margin:0;padding-left:18px;font-size:14px}.pk li{margin-bottom:6px}
.dots{position:relative;display:grid;gap:2px;padding-top:22px;font-size:13px}
.dr{display:grid;grid-template-columns:8.5em minmax(0,1fr) 3em;gap:10px;align-items:center;font-size:13px;height:17px;position:relative;z-index:1}
.dr b{font-weight:500;text-align:right}
.dt{position:relative;height:100%;border-bottom:1px solid var(--g3)}
.dt i{position:absolute;left:var(--x);top:50%;width:10px;height:10px;border-radius:50%;transform:translate(-50%,-50%);background:var(--navy)}
.dt i.hi{background:var(--cyan)}.dt i.lo{background:var(--g2)}
:root:not([data-theme=light]) .dt i.md{background:light-dark(var(--navy),#5D8FCC)}
.dots .band{position:absolute;top:0;bottom:0;left:calc(8.5em + 10px + (100% - 8.5em - 3em - 20px) * .375);width:calc((100% - 8.5em - 3em - 20px) * .25);background:var(--g3)}
.axl{position:absolute;top:0;font-size:12px;color:var(--mut);transform:translateX(-50%)}
.axl{left:calc(8.5em + 10px + (100% - 8.5em - 3em - 20px) * var(--p))}
.stk{display:flex;height:64px;margin-top:8px}.stk i{display:flex;align-items:center;justify-content:center;color:#fff;font-style:normal;font-weight:600;font-size:16px}
.stk .hi,.lg .hi::before{background:var(--cyan)}.stk .md,.lg .md::before{background:var(--navy)}.stk .lo,.lg .lo::before{background:#7E8A98}
.lg{display:grid;gap:6px;margin-top:14px;font-size:14px}.lg span::before{content:"";display:inline-block;width:12px;height:12px;margin-right:8px;vertical-align:-1px}
.mat{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.cell{border:1px solid var(--ln);padding:16px 18px}.cell h3{margin:0;font-size:18px;color:var(--nv)}
.cell .sub{margin:2px 0 10px;font-size:14px;color:var(--mut)}.cell ul{margin:0;padding-left:18px}.cell li{margin-bottom:6px}
.cell.c0{border-top:5px solid var(--cyan)}.cell.c1{border-top:5px solid var(--navy)}.cell.c2{border-top:5px solid #7E8A98}.cell.c3{border-top:5px solid var(--g2)}
table{width:100%;border-collapse:collapse;font-size:15px}th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--ln);vertical-align:top}
th{border-bottom:2px solid var(--nv);color:var(--nv);font-weight:600}td:last-child{white-space:nowrap;font-weight:500}
.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.three>div{border-top:4px solid var(--cyan);padding-top:10px}
.three h3{margin:0 0 6px;font-size:18px;color:var(--nv)}.note{font-size:14px;color:var(--mut);margin-top:18px}
html{scroll-padding-top:64px}
@media(max-width:900px){.two{grid-template-columns:minmax(0,1fr)}.kl{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.kl,.mat,.three,.cover .kpis{grid-template-columns:minmax(0,1fr)}.br{grid-template-columns:minmax(0,1fr)}.bl{font-size:13px}
.mk{left:0;width:100%}.dr{grid-template-columns:7em minmax(0,1fr) 2.6em}
.dots .band{left:calc(7em + 10px + (100% - 7em - 2.6em - 20px) * .375);width:calc((100% - 7em - 2.6em - 20px) * .25)}
.axl{left:calc(7em + 10px + (100% - 7em - 2.6em - 20px) * var(--p))}
table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--ln)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7em;text-align:start;white-space:normal}
.stack td::before{content:attr(data-l);float:inline-start;width:6.5em;margin-inline-start:-7em;color:var(--mut)}}
@page{size:297mm 210mm;margin:0}
@media print{:root{color-scheme:light}body{background:#fff;font-size:16px;-webkit-print-color-adjust:exact;print-color-adjust:exact}nav.toc{display:none}main{padding:0}
.cover{height:210mm;padding:30mm 18mm 0;break-after:page}.cover h1{font-size:52px}.cover p{font-size:17px}.kpis b{font-size:44px!important}.kpis span{font-size:15px}
.pg{width:297mm;height:210mm;max-width:none;margin:0;border:0;padding:12mm 15mm 8mm;break-after:page;break-inside:avoid;overflow:hidden;display:flex;flex-direction:column}
.pg:last-child{break-after:auto}.two{grid-template-columns:minmax(0,1.45fr) minmax(0,1fr)!important}.kl{grid-template-columns:repeat(4,minmax(0,1fr))!important}.mat{grid-template-columns:repeat(2,minmax(0,1fr))!important}.three,.cover .kpis{grid-template-columns:repeat(3,minmax(0,1fr))!important}.cover .kpis{grid-template-columns:repeat(4,minmax(0,1fr))!important}.br{grid-template-columns:minmax(0,13em) minmax(0,1fr)!important}.mk{left:calc(13em + 12px)!important;width:calc(100% - 13em - 12px)!important}.dr{grid-template-columns:8.5em minmax(0,1fr) 3em!important}.dots .band{left:calc(8.5em + 10px + (100% - 8.5em - 3em - 20px) * .375)!important;width:calc((100% - 8.5em - 3em - 20px) * .25)!important}.axl{left:calc(8.5em + 10px + (100% - 8.5em - 3em - 20px) * var(--p))!important}.stack thead{display:table-header-group!important}.stack tr{display:table-row!important}.stack td{display:table-cell!important;padding:6px 10px!important;border-bottom:1px solid var(--ln)!important}.stack td::before{content:none!important}.pg h2{font-size:28px;margin-bottom:18px}.pf{margin-top:auto;font-size:12px}.ph{font-size:13px}.ph{margin-bottom:10px}
.so li{padding-bottom:8px}.bars{gap:9px}.bt{height:30px}.bl,.bt b{font-size:14.5px}.fig{min-height:400px}
.dots{padding-top:14px;font-size:10.5px}.dr{height:10.4px;font-size:10.5px}.dt i{width:9px;height:9px}
.pk h3{font-size:19px}.pk ul{font-size:15px}.pyr .gt{font-size:18px;padding:16px 20px}.cell h3{font-size:19px}.cell li{font-size:15.5px}.cell .sub{font-size:14.5px}table{font-size:15.5px}.three p{font-size:16px}th,td{padding:6px 10px}}
"""

JS = """<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>"""

JS_LINEAS = """<script>{
const D=__DATOS__;
const s=document.getElementById('lineas');
const f=v=>v.toLocaleString('es-ES');
const draw=()=>{const W=s.clientWidth,H=s.clientHeight;if(!W)return;const narrow=W<520;
const m={l:narrow?44:56,r:narrow?12:150,t:14,b:30};
const A=D.anios,x0=A[0],x1=A[A.length-1];const all=D.series.flatMap(z=>z.v);const lo=Math.min(-500,Math.floor(Math.min(...all)/500)*500),hi=Math.ceil(Math.max(...all)/500)*500;
const X=a=>m.l+(a-x0)/(x1-x0)*(W-m.l-m.r),Y=v=>m.t+(hi-v)/(hi-lo)*(H-m.t-m.b);
let g='';for(let v=lo;v<=hi;v+=500){g+=`<line x1="${m.l}" x2="${W-m.r}" y1="${Y(v)}" y2="${Y(v)}" stroke="${v===0?'var(--ink)':'var(--g3)'}" stroke-width="${v===0?1.5:1}"/><text x="${m.l-8}" y="${Y(v)+4}" text-anchor="end" font-size="12" fill="var(--mut)">${f(v)}</text>`}
for(const a of A){if((a-x0)%(narrow?5:3)===0||a===x1)g+=`<text x="${X(a)}" y="${H-8}" text-anchor="${a===x1?'end':a===x0?'start':'middle'}" font-size="12" fill="var(--mut)">${a}</text>`}
let ys=[];for(const z of D.series){const p=z.v.map((v,i)=>`${i?'L':'M'}${X(A[i]).toFixed(1)},${Y(v).toFixed(1)}`).join('');
g+=`<path d="${p}" fill="none" stroke="${z.c}" stroke-width="3" ${z.d?'stroke-dasharray="7 5"':''}/>`;ys.push([Y(z.v[z.v.length-1]),z])}
if(!narrow){ys.sort((a,b)=>a[0]-b[0]);let last=-99;for(const [y,z] of ys){const yy=Math.max(y,last+30);last=yy;g+=`<text x="${W-m.r+8}" y="${yy+4}" font-size="13" fill="var(--ink)"><tspan font-weight="600">${f(z.v[z.v.length-1])}</tspan><tspan x="${W-m.r+8}" dy="15" fill="var(--mut)">${z.k}</tspan></text>`}}
s.innerHTML=`<svg viewBox="0 0 ${W} ${H}" aria-hidden="true">${g}</svg>`+(narrow?`<div style="position:absolute;left:0;right:0;bottom:-${D.series.length*20+6}px;font-size:13px">${D.series.map(z=>`<div><span style="display:inline-block;width:14px;height:3px;background:${z.c};vertical-align:middle;margin-right:6px"></span>${z.k}: ${f(z.v[z.v.length-1])}</div>`).join('')}</div>`:'');
s.style.marginBottom=narrow?(D.series.length*20+14)+'px':'0'};
const ro=new ResizeObserver(draw);ro.observe(s);draw();
}</script>"""


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    kp = [(mil(PROD), "viviendas terminadas al año (2024-2025)"), (mil(HOG_ANUAL), "hogares nuevos al año (2021-2025)"),
          (f"{n(c('V19-P5-CUOTA-POB-6AREAS'))} %", "de la población nueva en seis áreas urbanas"), (f"{int(N_BANDA['alto'])} de {N_PROV}", "provincias donde el precio supera con holgura el coste")]
    kpis = "".join(f"<div><b>{e(v)}</b><span>{e(t)}</span></div>" for v, t in kp)
    cuerpo = "".join(P).replace('class="axl" style="--x:37.5%"', 'class="axl" style="--p:.375"').replace('class="axl" style="--x:62.5%"', 'class="axl" style="--p:.625"')
    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vivienda en España: informe ejecutivo</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>{JS}</head><body>
<header class="cover"><div class="in"><small>Informe ejecutivo · Vivienda en España · diciembre de 2026</small>
<h1>Falta vivienda donde se concentra el empleo, y construir solo resuelve allí donde el precio cubre el coste</h1>
<p>Cuánto falta, dónde, a qué precio y hasta cuándo. Respuesta primero, con un mensaje y un gráfico por página.</p>
<p>Borja Romero, economista. Versión preliminar; todas las cifras tienen identificador en el repositorio del proyecto.</p>
<div class="kpis">{kpis}</div></div></header>
<nav class="toc" aria-label="Secciones"><div class="scroll">{NAV}</div></nav>
<main>{cuerpo}</main>
{JS_LINEAS.replace("__DATOS__", json.dumps(datos_lineas, ensure_ascii=False))}
</body></html>
"""
    (OUT / "index.html").write_text(doc, encoding="utf-8")
    print(f"informe ejecutivo: {len(P)} páginas -> {(OUT / 'index.html').relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
