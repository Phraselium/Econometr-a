"""V19 · Informe ejecutivo de vivienda, versión 2 (pieza 1 de 3).

Respuesta primero y estructura piramidal: una idea central, cinco preguntas (qué ha pasado, por qué, dónde, qué funciona y hasta
cuándo), un mensaje y un gráfico por página, el debate público contrastado afirmación por afirmación, las medidas con su evidencia,
el contraste con las estimaciones de las instituciones y un anexo de fuentes numeradas con enlace.

Divulgación de cifras ya publicadas en cifras_clave (cada número del texto lleva su identificador en el pie de página) y de tablas de
detalle de output/v19 y output/v18 (sin análisis nuevo; capa C4 donde aplica). Los veredictos son los de la auditoría de V17 sobre
afirmaciones e instrumentos, nunca sobre quien los formula; los marcados «lectura de este informe» se dicen como tales.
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
PROYECTO = json.loads((RAIZ / "proyecto.json").read_text(encoding="utf-8"))


def c(id_: str, campo: str = "valor") -> float:
    return float(CK.loc[id_, campo])


def n(x: float, d: int = 0) -> str:
    return f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def mil(x: float) -> str:
    return n(round(x, -3))


def mill(x: float, d: int = 2) -> str:
    return n(x / 1e6, d)


def e(x) -> str:
    return html.escape(str(x))


# ================================================================== fuentes numeradas (anexo)
REFS = [
    ("A. Estadística oficial", [
        ("ine_ecp", "INE. Estadística Continua de Población: población residente (serie ECP320) y hogares (tabla 60131).", "https://www.ine.es/jaxiT3/Tabla.htm?t=60131"),
        ("ine_proh", "INE (2026). Proyección de Hogares 2026-2041. Nota de prensa de 17-06-2026; tabla 54562.", "https://www.ine.es/dyngs/Prensa/es/PROH20262041.htm"),
        ("ine_prop", "INE (2026). Proyecciones de Población 2026-2075: escenarios de sensibilidad (tabla 36652).", "https://www.ine.es/jaxiT3/Tabla.htm?t=36652"),
        ("ine_cnt", "INE. Contabilidad Nacional Trimestral: PIB nominal, renta de los hogares y deflactor (tabla 67823).", "https://www.ine.es/jaxiT3/Tabla.htm?t=67823"),
        ("ine_ipv", "INE. Índice de Precios de Vivienda (tabla 80270).", "https://www.ine.es/jaxiT3/Tabla.htm?t=80270"),
        ("ine_epa", "INE. Encuesta de Población Activa: ocupados por provincia (tabla 65345).", "https://www.ine.es/jaxiT3/Tabla.htm?t=65345"),
        ("ine_censo", "INE. Censo de Población y Viviendas 2021: tenencia del hogar y viviendas vacías por consumo eléctrico (tabla 59531).", "https://www.ine.es/jaxiT3/Tabla.htm?t=59531"),
        ("ine_ecv", "INE. Encuesta de Condiciones de Vida 2025 (microdatos); contraste con Eurostat ilc_lvho07c.", "https://ec.europa.eu/eurostat/databrowser/view/ilc_lvho07c/default/table"),
        ("ine_vut", "INE. Medición del número de viviendas turísticas (estadística experimental; tabla 39365).", "https://www.ine.es/jaxiT3/Tabla.htm?t=39365"),
        ("mivau_vt", "MIVAU. Valor tasado medio de la vivienda libre, total y de hasta cinco años (Boletín Online, tablas 35101000 y 35103500).", "https://cdn.transportes.gob.es/estadistica/BoletinOnline2/35101000.xls"),
        ("mivau_fo", "MIVAU. Viviendas terminadas: certificados de fin de obra (Boletín Online, tabla 32101000).", "https://apps.fomento.gob.es/BoletinOnline2/sedal/32101000.XLS"),
        ("mivau_tx", "MIVAU. Transacciones inmobiliarias de vivienda por residencia del comprador (Boletín Online).", "https://apps.fomento.gob.es/BoletinOnline2/sedal/340101i0.XLS"),
        ("mivau_au", "MIVAU (2026). Atlas Digital de las Áreas Urbanas: grandes áreas urbanas y municipios.", "https://atlasau.mitma.gob.es/documentos/listado_municipios_categoria_urbana_2026.xlsx"),
        ("mivau_siu", "MIVAU. Sistema de Información Urbana: datos alfanuméricos del planeamiento (edición de 26-11-2026).",
         "https://cdn.mivau.gob.es/portal-web-mivau/urbanismo-suelo/planeamiento-urbanistico/Datos%20alfanumericos%20SIU%20-%20Excel%20-%2020261126.zip"),
        ("catastro", "Dirección General del Catastro. Estadística de bienes inmuebles urbanos 2026 y estadística de titularidad.", "https://www.catastro.hacienda.gob.es/documentos/estadisticas/URBANA2026.xls"),
        ("segsoc", "Seguridad Social. Afiliados por municipio (estadísticas).", "https://www.seg-social.es/wps/portal/wss/internet/EstadisticasPresupuestosEstudios/Estadisticas"),
        ("miteco", "MITECO. Sistema Nacional de Cartografía de Zonas Inundables (SNCZI) y Red Natura 2000 (capas de 2024-2026).",
         "https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/servicios/banco-datos-naturaleza/3-rn2000/rn2000-shp.zip"),
        ("eu_hpi", "Eurostat. House Price Index, trimestral (prc_hpi_q), índice 2015=100.", "https://ec.europa.eu/eurostat/databrowser/view/prc_hpi_q/default/table"),
        ("eu_pop", "Eurostat. EUROPOP2023, proyecciones de población (proj_23np).", "https://ec.europa.eu/eurostat/databrowser/view/proj_23np/default/table"),
    ]),
    ("B. Banco de España y Banco Central Europeo", [
        ("bde_si", "Banco de España. Síntesis de indicadores del mercado de la vivienda (SI_1_5): precio sobre renta, esfuerzo, rentabilidad, crédito, LTV y dudosidad.",
         "https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/si_1_5.csv"),
        ("bde_ia25", "Banco de España (2026). Informe Anual 2025, cap. 2: «Retos del mercado de la vivienda: problemas de acceso y restricciones de oferta», y recuadro 2.1.",
         "https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesAnuales/InformesAnuales/25/InfAnual_2025.pdf"),
        ("bde_ia23", "Banco de España (2024). Informe Anual 2023, cap. 4 (vivienda).", "https://repositorio.bde.es/bitstream/123456789/36492/1/InfAnual_2023_Cap4.pdf"),
        ("bde_nunez", "Núñez, S. (2026). Intervención pública del subgobernador del Banco de España, 3-07-2026.",
         "https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/IntervencionesPublicas/Subgobernador/Arc/IIPP-2026-07-03-nunez-es-or.pdf"),
        ("bde_do", "Khametshin, D., López Rodríguez, D. y Pérez García, L. (2024). El mercado del alquiler de vivienda residencial en España. Banco de España, Documentos Ocasionales 2432.",
         "https://repositorio.bde.es/bitstream/123456789/37872/1/do2432.pdf"),
        ("ecb_bsi", "Banco Central Europeo. Balance Sheet Items (BSI): saldo de préstamos a hogares para vivienda, España.", "https://data.ecb.europa.eu/data/datasets/BSI"),
    ]),
    ("C. Organismos internacionales y europeos", [
        ("imf", "Biljanovska, N. y Valderrama, L. (2026). The Case for Borrower-Based Macroprudential Measures in Spain. FMI, Selected Issues Paper SIP/2026/055.",
         "https://www.imf.org/-/media/files/publications/selected-issues-papers/2026/english/sipea2026055.pdf"),
        ("oecd_bbb", "OCDE (2023). Brick by Brick (Volume 2): Better Housing Policies in the Post-COVID-19 Era. DOI 10.1787/e91cb19d-en.",
         "https://www.oecd.org/en/publications/brick-by-brick-volume-2_e91cb19d-en.html"),
        ("oecd_ahd", "OCDE. Affordable Housing Database, indicador PH4.2: parque de vivienda social de alquiler.",
         "https://webfs.oecd.org/Els-com/Affordable_Housing_Database/PH4-2-Social-rental-housing-stock.xlsx"),
        ("ec", "Comisión Europea (2025 y 2026). Informes sobre España del Semestre Europeo (2026: SWD(2026) 209) y recomendaciones del Consejo.",
         "https://reforms-investments.ec.europa.eu/european-semester-your-country/european-semester-documents-spain_en"),
        ("ec_plan", "Comisión Europea (2025). European Affordable Housing Plan, COM(2025) 1025, y JRC (2025), Housing investment needs in the EU.",
         "https://housing.ec.europa.eu/european-affordable-housing-plan/housing-european-semester_en"),
    ]),
    ("D. Instituciones españolas", [
        ("cnmc", "CNMC (2026). Estudio sobre el suelo y la vivienda, E/CNMC/001/25.", "https://www.cnmc.es/sites/default/files/6658260.pdf"),
        ("miteco_pa", "MITECO (2018). Perfil Ambiental de España 2017, capítulo de suelo.",
         "https://www.miteco.gob.es/es/calidad-y-evaluacion-ambiental/publicaciones/02_05_suelo_pae2017_tcm30-498085.pdf"),
    ]),
    ("E. Literatura revisada por pares (DOI comprobado en Crossref; cuartil SJR)", [
        ("gg2018", "Glaeser, E. y Gyourko, J. (2018). The Economic Implications of Housing Supply. Journal of Economic Perspectives 32(1), 3-30. Q1.", "https://doi.org/10.1257/jep.32.1.3"),
        ("saiz2010", "Saiz, A. (2010). The Geographic Determinants of Housing Supply. Quarterly Journal of Economics 125(3), 1253-1296. Q1.", "https://doi.org/10.1162/qjec.2010.125.3.1253"),
        ("hm2019", "Hsieh, C.-T. y Moretti, E. (2019). Housing Constraints and Spatial Misallocation. American Economic Journal: Macroeconomics 11(2), 1-39. Q1.", "https://doi.org/10.1257/mac.20170388"),
        ("mense", "Mense, A. (2025). The Impact of New Housing Supply on the Distribution of Rents. Journal of Political Economy Macroeconomics.", "https://doi.org/10.1086/733977"),
        ("hv2016", "Hilber, C. y Vermeulen, W. (2016). The Impact of Supply Constraints on House Prices in England. Economic Journal 126(591), 358-405. Q1.", "https://doi.org/10.1111/ecoj.12213"),
        ("sj2013", "Sánchez, A. C. y Johansson, Å. (2013). The price responsiveness of housing supply in OECD countries. Journal of Housing Economics. Q2.", "https://doi.org/10.1016/j.jhe.2013.05.002"),
        ("go2013", "González, L. y Ortega, F. (2013). Immigration and Housing Booms: Evidence from Spain. Journal of Regional Science 53(1), 37-59. Q1.", "https://doi.org/10.1111/jors.12010"),
        ("saiz2007", "Saiz, A. (2007). Immigration and housing rents in American cities. Journal of Urban Economics 61(2). Q1.", "https://doi.org/10.1016/j.jue.2006.07.004"),
        ("glo2020", "Garcia-López, M.-À., Jofre-Monseny, J., Martínez-Mazza, R. y Segú, M. (2020). Do short-term rental platforms affect housing markets? Evidence from Airbnb in Barcelona. Journal of Urban Economics 119. Q1.",
         "https://doi.org/10.1016/j.jue.2020.103278"),
        ("br2018", "Badarinza, C. y Ramadorai, T. (2018). Home away from home? Foreign demand and London house prices. Journal of Financial Economics 130(3), 532-555. Q1.", "https://doi.org/10.1016/j.jfineco.2018.07.010"),
        ("dmq2019", "Diamond, R., McQuade, T. y Qian, F. (2019). The Effects of Rent Control Expansion on Tenants, Landlords, and Inequality. American Economic Review 109(9), 3365-3394. Q1.",
         "https://doi.org/10.1257/aer.20181289"),
        ("jms2023", "Jofre-Monseny, J., Martínez-Mazza, R. y Segú, M. (2023). Effectiveness and supply effects of high-coverage rent control policies. Regional Science and Urban Economics 101. Q1.",
         "https://doi.org/10.1016/j.regsciurbeco.2023.103916"),
        ("khol2024", "Kholodilin, K. (2024). Rent control effects through the lens of empirical research: An almost complete review of the literature. Journal of Housing Economics 63. Q2.",
         "https://doi.org/10.1016/j.jhe.2024.101983"),
        ("kang2010", "Kangasharju, A. (2010). Housing Allowance and the Rent of Low-income Households. Scandinavian Journal of Economics. Q1 (aproximación SJR 2025).",
         "https://doi.org/10.1111/j.1467-9442.2010.01615.x"),
    ]),
    ("F. Documentos de trabajo", [
        ("gg2017", "Glaeser, E. y Gyourko, J. (2017). The Economic Implications of Housing Supply. NBER Working Paper 23833 (fórmula del coste mínimo de producción).", "https://www.nber.org/papers/w23833.pdf"),
        ("mgm2023", "Monràs, J. y García-Montalvo, J. (2023). The Effect of Second-Generation Rent Controls: New Evidence from Catalonia. FRBSF Working Paper 2023-28.", "https://doi.org/10.24148/wp2023-28"),
    ]),
    ("G. Este proyecto", [
        ("repo", "Romero, B. Vivienda en España: base de evidencia reproducible. Cada cifra de este informe tiene un identificador en cifras_clave.csv y se reproduce sin red con make.",
         PROYECTO["repositorio"]),
        ("docfinal", "Documento final 2.0 del proyecto: métodos, réplicas (anexo B), auditoría de medidas (parte VII) y del discurso público (parte VIII), fe de erratas.",
         PROYECTO["web"]),
    ]),
]
NUM: dict[str, int] = {}
for _g, items in REFS:
    for k, _t, _u in items:
        NUM[k] = len(NUM) + 1


CORTO = {
    "ine_ecp": "INE, Estadística Continua de Población", "ine_proh": "INE, Proyección de Hogares 2026-2041", "ine_prop": "INE, Proyecciones de Población 2026-2075",
    "ine_cnt": "INE, Contabilidad Nacional Trimestral", "ine_ipv": "INE, Índice de Precios de Vivienda", "ine_epa": "INE, EPA", "ine_censo": "INE, Censo 2021",
    "ine_ecv": "INE, Encuesta de Condiciones de Vida 2025", "ine_vut": "INE, viviendas turísticas", "mivau_vt": "MIVAU, valor tasado",
    "mivau_fo": "MIVAU, certificados de fin de obra", "mivau_tx": "MIVAU, transacciones por residencia del comprador", "mivau_au": "MIVAU, Atlas de las Áreas Urbanas 2026",
    "mivau_siu": "MIVAU, Sistema de Información Urbana", "catastro": "Catastro", "segsoc": "Seguridad Social, afiliados", "miteco": "MITECO, SNCZI y Red Natura 2000",
    "eu_hpi": "Eurostat, House Price Index", "eu_pop": "Eurostat, EUROPOP2023", "bde_si": "Banco de España, indicadores del mercado de la vivienda",
    "bde_ia25": "Banco de España, Informe Anual 2025", "bde_ia23": "Banco de España, Informe Anual 2023", "bde_nunez": "Núñez (Banco de España, 2026)",
    "bde_do": "Khametshin et al. (Banco de España, 2024)", "ecb_bsi": "BCE, BSI", "imf": "FMI (2026)", "oecd_bbb": "OCDE, Brick by Brick (2023)",
    "oecd_ahd": "OCDE, Affordable Housing Database", "ec": "Comisión Europea, Semestre Europeo", "ec_plan": "Comisión Europea y JRC (2025)", "cnmc": "CNMC (2026)",
    "miteco_pa": "MITECO (2018)", "gg2018": "Glaeser y Gyourko (2018)", "saiz2010": "Saiz (2010)", "hm2019": "Hsieh y Moretti (2019)", "mense": "Mense (2025)",
    "hv2016": "Hilber y Vermeulen (2016)", "sj2013": "Sánchez y Johansson (2013)", "go2013": "González y Ortega (2013)", "saiz2007": "Saiz (2007)",
    "glo2020": "Garcia-López et al. (2020)", "br2018": "Badarinza y Ramadorai (2018)", "dmq2019": "Diamond, McQuade y Qian (2019)",
    "jms2023": "Jofre-Monseny et al. (2023)", "khol2024": "Kholodilin (2024)", "kang2010": "Kangasharju (2010)", "gg2017": "Glaeser y Gyourko (2017)",
    "mgm2023": "Monràs y García-Montalvo (2023)", "repo": "repositorio del proyecto", "docfinal": "documento final 2.0",
}


def corta(k: str) -> str:
    return CORTO[k]


def F(refs: list[str], ids: str = "", nota: str = "") -> str:
    fs = "; ".join(f'<a href="#r{NUM[k]}">[{NUM[k]}]</a> {e(corta(k))}' for k in refs)
    out = f"<b>Fuentes:</b> {fs}."
    if ids:
        out += f" <b>Cifras:</b> {e(ids)}."
    if nota:
        out += f" {nota}"
    return out


# ================================================================== datos
PROD = c("V17-D3-PROD-ACTUAL")
BOOM = c("V17-D3-PROD-BOOM")
HOG_ANUAL = c("V17-D3-HOGARES-CAMBIO-2021-2026") / 5
NEC10 = c("V17-D3-PROD-NECESARIA-10A")
TRAY = pd.read_csv(V19 / "p1_trayectorias.csv")
PROV = pd.read_csv(V19 / "p1_umbral_provincial.csv", dtype={"cod_prov": str})
AREAS = pd.read_csv(V19 / "p5_areas.csv")
MIG = pd.read_csv(V19 / "p6_escenarios_migratorios.csv")
A7 = pd.read_csv(V19 / "p7_series_anuales.csv").set_index("anio")
T7 = pd.read_csv(V19 / "p7_series_trimestrales.csv").set_index("periodo")
HP = pd.read_csv(V19 / "p7_hpi_paises.csv").set_index("periodo")
CONT = pd.read_csv(RAIZ / "output" / "v18" / "f5" / "contabilidad_ilustracion.csv")
SEIS = ["Área de Madrid", "Área de Barcelona", "Área de Sevilla", "Área de Málaga", "Área de Valencia", "Área de Alicante - Elche"]
con = PROV[PROV.q_central.notna() & (PROV.atraso_central > 0)]
banda = pd.cut(con.q_central, [0, 0.75, 1.25, 99], labels=["bajo", "medio", "alto"])
ATRASO_BANDA = (100 * con.groupby(banda, observed=False).atraso_central.sum() / con.atraso_central.sum()).to_dict()
N_BANDA = con.groupby(banda, observed=False).size().to_dict()
N_PROV = int(PROV.q_central.notna().sum())


def xq(p: str) -> float:
    return int(p[:4]) + (int(p[-1]) - 1) / 4


def serie(df: pd.DataFrame, col: str, desde: str = "", dec: int = 1):
    s = df[col].dropna()
    s = s[s.index >= desde] if desde else s
    return [round(xq(i), 2) for i in s.index], [round(float(v), dec) for v in s.values]


# ================================================================== piezas de maquetación
SECCIONES = [("I", "Qué ha pasado"), ("II", "Por qué"), ("III", "Dónde"), ("IV", "Qué funciona"), ("V", "Hasta cuándo")]


def tracker(activa: str) -> str:
    return '<ol class="trk">' + "".join(f'<li class="{"on" if r == activa else ""}"><b>{r}</b> {t}</li>' for r, t in SECCIONES) + "</ol>"


def barras(filas, maximo, fmt=lambda v: n(v), marca=None, marca_txt="", minimo=0.0):
    """Barras horizontales en HTML. filas: (etiqueta, valor, clase). Admite negativos si minimo < 0."""
    rng = maximo - minimo
    z = 82 * (0 - minimo) / rng
    out = ['<div class="bars">']
    for et, v, cl in filas:
        w = 82 * abs(v) / rng
        izq = z if v >= 0 else z - w
        out.append(f'<div class="br"><span class="bl">{e(et)}</span><span class="bt"><i class="{cl}" style="margin-left:{izq:.1f}%;width:{w:.1f}%"></i>'
                   f'<b>{e(fmt(v))}</b></span></div>')
    if marca is not None:
        out.append(f'<div class="mk" style="--x:{82 * (marca - minimo) / rng:.1f}%"><span>{e(marca_txt)}</span></div>')
    out.append("</div>")
    return "".join(out)


P: list[str] = []


def pagina(seccion_rom, seccion, titulo, cuerpo, pie, ancla=""):
    num = len(P) + 2
    a = f' id="{ancla}"' if ancla else ""
    trk = tracker(seccion_rom) if seccion_rom else ""
    P.append(f'<section class="pg"{a}><header class="ph"><span class="sec">{e(seccion)}</span>{trk}<span class="num">{num}</span></header>'
             f'<h2>{titulo}</h2>{cuerpo}<footer class="pf">{pie}</footer></section>')
    return num


def lado(grafico, puntos, cap=""):
    li = "".join(f"<li>{p}</li>" for p in puntos)
    cp = f'<p class="cap">{cap}</p>' if cap else ""
    return f'<div class="two"><div class="ex">{grafico}{cp}</div><ul class="so">{li}</ul></div>'


GRAF: dict[str, dict] = {}


def linea(id_, cfg, alto=360, aria=""):
    GRAF[id_] = cfg
    return f'<div class="fig" style="min-height:{alto}px" id="{id_}" role="img" aria-label="{e(aria)}"></div>'


def rango(filas):
    """Indicadores frente a su media histórica y su máximo. filas: (etiqueta, actual, media, maximo, unidad, dec)."""
    out = ['<div class="rg"><div class="rgl"><span><i class="d"></i>Último dato</span><span><i class="m"></i>Media histórica</span><span><i class="x"></i>Máximo</span></div>']
    for et, v, m, x, u, d in filas:
        top = max(v, m, x) * 1.12
        p = lambda q: f"{100 * q / top:.1f}%"
        out.append(f'<div class="rr"><span class="rn">{e(et)}</span><span class="rt"><i class="bar" style="width:{p(v)}"></i><i class="m" style="left:{p(m)}"></i>'
                   f'<i class="x" style="left:{p(x)}"></i></span><b>{n(v, d)}{e(u)}</b><small>media {n(m, d)} · máx. {n(x, d)}</small></div>')
    out.append("</div>")
    return "".join(out)


def chip(v: str) -> str:
    cl = {"incorrecta": "inc", "engañosa": "eng", "se sostiene con matices": "mat", "se sostiene": "ok"}[v]
    return f'<span class="vd {cl}">{e(v[0].upper() + v[1:])}</span>'


# ================================================================== 2. Resumen ejecutivo
MENSAJES = [
    ("I", "Qué ha pasado", "El precio está en máximos nominales y el acceso se ha encarecido, pero no es una burbuja de crédito como la de 2007",
     [f"Valor tasado: {n(c('V19-P7-VT-NOMINAL'))} €/m², un {n(c('V19-P7-VT-NOMINAL-FRENTE-2008'))} % sobre 2008 en nominal y un {n(-c('V19-P7-VT-REAL-FRENTE-2008'))} % por debajo en real",
      f"Crédito para vivienda: {n(c('V17-B5-CREDITO-PIB'))} % del PIB, frente a un máximo del {n(c('V19-P7-CREDITO-PIB-PICO'))} %"], "historia"),
    ("II", "Por qué", "Se forman tres hogares por cada vivienda que se termina, y la subida es sobre todo común a todo el país",
     [f"{mil(HOG_ANUAL)} hogares nuevos al año (2021-2025) frente a {mil(PROD)} viviendas terminadas",
      f"Ningún factor por sí solo explica la subida: inmigración, turísticos o grandes tenedores no la explican a escala nacional"], "porque"),
    ("III", "Dónde", "El desajuste se concentra en seis grandes áreas urbanas, que atraen el empleo y tienen poco suelo",
     [f"{n(c('V19-P5-CUOTA-POB-6AREAS'))} % de la población nueva, {n(c('V19-P5-CUOTA-VIV-6AREAS'))} % de las viviendas nuevas y {n(c('V19-P5-CUOTA-SOLARES-6AREAS'))} % de los solares",
      f"Las cinco provincias con más empleo se llevaron el {n(c('V19-P2-CUOTA-TOP5-CREC-2019-2024'))} % del empleo nuevo de 2019-2024"], "donde"),
    ("IV", "Qué funciona", "Construir es la palanca principal donde el precio supera el coste; en el resto, y para casi todas las medidas, la evidencia es escasa",
     [f"Solo {int(c('V19-P1-PROV-Q-SOBRE-GG'))} de {N_PROV} provincias tienen el precio claramente por encima del coste de producir",
      "Ayudas a la demanda: incorrecta como solución; topes al alquiler: engañosa; más oferta donde hay presión: se sostiene con matices"], "funciona"),
    ("V", "Hasta cuándo", "Cerrar la brecha antes de 2041 exige casi triplicar la producción; la migración mueve la meta",
     [f"Al triple desde 2026, cierre hacia {int(c('V19-P1-CIERRE-X3'))}; al ritmo actual, {mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} millones sin cubrir en 2041",
      f"Producción que cierra en 2041: de {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'min'))} a {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'max'))} al año según la migración"], "cuando"),
]
caj = "".join(f'<a class="pk" href="#{a_}"><span class="k">{r}. {e(k)}</span><h3>{e(t)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></a>'
              for r, k, t, xs, a_ in MENSAJES)
scr = ('<div class="scr"><div><span>Situación</span><p>El acceso a la vivienda es la primera preocupación económica de muchos hogares: el precio de compra está en máximos nominales y uno de cada cuatro inquilinos a precio de mercado dedica más del 40 % de su renta a la vivienda.</p></div>'
       '<div><span>Complicación</span><p>El debate ofrece explicaciones únicas (la inmigración, los pisos turísticos, los fondos, una burbuja) y soluciones únicas (topes, ayudas, construir). Los datos no sostienen ninguna explicación única ni una solución válida para todo el país.</p></div>'
       '<div><span>Resolución</span><p>El problema central es de cantidad y de lugar: faltan viviendas donde se concentra el empleo. Construir lo resuelve allí donde el precio cubre el coste, y solo si la producción casi se triplica; en el resto pesan otros instrumentos.</p></div></div>')
pagina("", "Resumen ejecutivo",
       "Faltan viviendas donde se concentra el empleo: el precio sube con un país que forma tres hogares por cada vivienda que termina, y no hay un culpable único ni una solución única",
       f'{scr}<div class="kl">{caj}</div>',
       F(["mivau_vt", "ine_ecp", "mivau_fo", "bde_si", "mivau_au", "ine_epa"],
         "V19-P7-VT-*, V17-B5-CREDITO-PIB, V19-P7-CREDITO-PIB-PICO, V17-D3-PROD-ACTUAL, V17-D3-HOGARES-CAMBIO-2021-2026, V19-P5-CUOTA-*, V19-P2-CUOTA-TOP5-CREC-2019-2024, V19-P1-*, V19-P6-PROD-CIERRE-2041-MIGR, V10-ATL-A1",
         "Todas las cifras son descriptivas, cotas o calibraciones (capas C1, C2 y C4): asociaciones y cuentas, no efectos causales medidos."), "resumen")

# ================================================================== 3. Encuadre: árbol de preguntas
ramas = [
    ("I", "¿Qué ha pasado con el precio y el acceso?", ["¿Es el precio un máximo histórico?", "¿Cuánto esfuerzo exige?", "¿Es una burbuja de crédito?", "¿Es un caso español?"], "historia"),
    ("II", "¿Por qué ha subido?", ["¿Cuántos hogares se forman y cuántas viviendas se terminan?", "¿De dónde sale la población nueva?", "¿Es un problema general o local?", "¿Qué pesa cada factor?"], "porque"),
    ("III", "¿Dónde falta vivienda?", ["¿Dónde se concentran la población y el empleo?", "¿Se ha construido allí?", "¿Queda suelo?"], "donde"),
    ("IV", "¿Qué funciona?", ["¿Dónde cubre el precio el coste de construir?", "¿Qué dicen los datos sobre las afirmaciones del debate?", "¿Qué evidencia tiene cada medida?"], "funciona"),
    ("V", "¿Hasta cuándo?", ["¿Cuánto hay que producir y durante cuánto tiempo?", "¿Cuánto mueve la migración la meta?"], "cuando"),
]
arbol = "".join(f'<a class="rama" href="#{a_}"><span class="rn">{r}</span><h3>{e(q)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></a>' for r, q, xs, a_ in ramas)
escala = ('<div class="esc"><h3>Cómo leer cada cifra</h3><dl>'
          '<dt>Hecho</dt><dd>Dato oficial; dos fuentes coinciden (capa C1).</dd>'
          '<dt>Cota</dt><dd>Rango con supuestos explícitos (C2).</dd>'
          '<dt>Calibración</dt><dd>Cuenta con supuestos de fuentes sectoriales o de la literatura (C4).</dd>'
          '<dt>Efecto</dt><dd>Diseño que supera pruebas (C3). <b>Ninguna cifra de este informe es un efecto medido en España.</b></dd></dl>'
          '<p>Los veredictos del debate y de las medidas son los de la auditoría del proyecto: se evalúan afirmaciones e instrumentos, nunca a quien los propone.</p></div>')
pagina("", "Encuadre",
       "Una pregunta, cinco respuestas encadenadas: qué ha pasado, por qué, dónde, qué funciona y hasta cuándo",
       f'<div class="tree"><div class="raiz">¿Por qué es tan difícil acceder a una vivienda en España, y qué lo resolvería, dónde y en cuánto tiempo?</div><div class="ramas">{arbol}</div></div>{escala}',
       F(["repo", "docfinal"], nota="Las cinco preguntas son mutuamente excluyentes y cubren el problema completo: hechos, causas, territorio, soluciones y calendario."), "encuadre")

# ================================================================== I. Qué ha pasado
x1, y1 = serie(T7, "p_tasado", "1995T1", 0)
_, y2 = serie(T7, "vt_real", "1995T1", 0)
g = linea("precio", {"x": x1, "s": [{"k": "Nominal", "v": y1, "c": "var(--cyan)"}, {"k": "Real (euros de 2025)", "v": y2, "c": "var(--nv)"}],
                     "y": {"min": 0, "max": 3000, "step": 500}, "xt": [1995, 2000, 2005, 2008, 2013, 2019, 2026],
                     "marks": [{"x": 2008.0, "t": "Máximo 2008"}, {"x": 2014.5, "t": "Mínimo 2014"}]}, 380, "Valor tasado de la vivienda libre, 1995-2026, nominal y real")
pagina("I", "I. Qué ha pasado",
       f"El precio tasado supera en nominal el máximo de 2008, un {n(c('V19-P7-VT-NOMINAL-FRENTE-2008'))} %, pero en términos reales sigue un {n(-c('V19-P7-VT-REAL-FRENTE-2008'))} % por debajo",
       lado(g, [f"Valor tasado medio de la vivienda libre: {n(c('V19-P7-VT-NOMINAL'))} €/m² en el segundo trimestre de 2026, un {n(c('V19-P7-VT-NOMINAL-DESDE-MINIMO'))} % más que en el mínimo de 2014.",
                f"Con el índice de Eurostat, que mide transacciones e incluye la obra nueva, la subida sobre el máximo previo es del {n(c('V19-P7-HPI-ES-FRENTE-2007'))} %.",
                "La cifra depende de la medida: nominal o real, tasación o transacción, media o índice de calidad constante. Quien elige la cifra elige el mensaje.",
                f"Entre 2015 y 2025 el precio de compra subió un {n(c('A23-P2'), 1)} % según el Ministerio, el Notariado y los Registradores (tres fuentes que coinciden)."],
            "Valor tasado de la vivienda libre, €/m², trimestral. Real: deflactado con el deflactor del PIB, en euros de 2025"),
       F(["mivau_vt", "ine_cnt", "eu_hpi"], "V19-P7-VT-NOMINAL, V19-P7-VT-NOMINAL-FRENTE-2008, V19-P7-VT-REAL-FRENTE-2008, V19-P7-VT-NOMINAL-DESDE-MINIMO, V19-P7-HPI-ES-FRENTE-2007, A23-P2"),
       "historia")

r = rango([("Precio sobre renta bruta por hogar", c("V17-B5-PRECIO-RENTA"), c("V17-B5-PRECIO-RENTA", "min"), c("V17-B5-PRECIO-RENTA", "max"), " años", 1),
           ("Esfuerzo teórico anual (con tipos)", c("V17-B5-ESFUERZO-TEORICO"), c("V17-B5-ESFUERZO-TEORICO", "min"), c("V17-B5-ESFUERZO-TEORICO", "max"), " %", 1),
           ("Rentabilidad bruta del alquiler", c("V17-B5-RENTABILIDAD-ALQUILER"), c("V17-B5-RENTABILIDAD-ALQUILER", "min"), c("V17-B5-RENTABILIDAD-ALQUILER", "max"), " %", 1)])
alq = barras([("Contratos nuevos, Comunitat Valenciana, 2021-2024", c("A23-A10"), "c3"), ("Contratos nuevos, Cataluña, 2021-2024", c("A23-A9"), "c3"),
              ("Todos los contratos (IPC de alquiler), 2021-2024", c("V19-P7-IPC-ALQ-2021-2024"), "c2")], 35, fmt=lambda v: n(v, 1) + " %")
pagina("I", "I. Qué ha pasado",
       f"El acceso se ha encarecido sobre todo para quien entra ahora: el precio equivale a {n(c('V17-B5-PRECIO-RENTA'), 1)} años de renta y uno de cada cuatro inquilinos a precio de mercado está en sobrecarga",
       f'<div class="two"><div class="ex"><h4>Indicadores del Banco de España frente a su historia</h4>{r}<h4 style="margin-top:22px">Subida del alquiler, 2021-2024: contratos nuevos frente a todos los contratos</h4>{alq}</div>'
       f'<ul class="so"><li>El precio sobre la renta está por encima de su media histórica y un {n(-c("V17-AUD-DP-BUR-PRECIO-RENTA-FRENTE-2007"), 1)} % por debajo de 2007.</li>'
       f'<li>El esfuerzo teórico, que incorpora los tipos de interés, está cerca de su media: quien compra con hipoteca no paga más que de media, pero necesita más ahorro previo.</li>'
       f'<li>El {n(c("V10-ATL-A1"), 1)} % de quienes alquilan a precio de mercado destina más del 40 % de su renta a la vivienda (umbral de sobrecarga, 2025).</li>'
       f'<li>Los contratos nuevos suben más que los vigentes: el IPC de alquiler, que mide todos los contratos, infravalora lo que paga quien se muda.</li>'
       f'<li>La rentabilidad bruta del alquiler ({n(c("V17-B5-RENTABILIDAD-ALQUILER"), 1)} %) es menor que su media: el precio de compra ha subido más que las rentas.</li></ul></div>',
       F(["bde_si", "ine_ecv", "ine_ipv", "bde_nunez"], "V17-B5-PRECIO-RENTA, V17-B5-ESFUERZO-TEORICO, V17-B5-RENTABILIDAD-ALQUILER, V17-AUD-DP-BUR-PRECIO-RENTA-FRENTE-2007, V10-ATL-A1, A23-A10, A23-A9, V19-P7-IPC-ALQ-2021-2024",
         "Contratos nuevos: IPVA del INE (AEAT) y fianzas de la Generalitat Valenciana; Incasòl en Cataluña."))

x3, y3 = serie(T7, "credito_pib", "2003T4", 1)
g = linea("credito", {"x": x3, "s": [{"k": "Crédito para vivienda / PIB", "v": y3, "c": "var(--nv)"}], "y": {"min": 0, "max": 70, "step": 10, "suf": " %"},
                      "xt": [2004, 2008, 2012, 2016, 2020, 2026], "marks": [{"x": 2010.25, "t": f"Máximo {n(c('V19-P7-CREDITO-PIB-PICO'))} %"}]}, 300,
          "Saldo del crédito para vivienda sobre el PIB, 2003-2026")
r = rango([("Crédito para vivienda, tasa interanual", c("V17-B5-CREDITO-TASA"), c("V17-B5-CREDITO-TASA", "min"), c("V17-B5-CREDITO-TASA", "max"), " %", 1),
           ("Préstamos con LTV > 80 %", c("V17-B5-LTV80"), c("V17-B5-LTV80", "min"), c("V17-B5-LTV80", "max"), " %", 1),
           ("Dudosidad del crédito para vivienda", c("V17-B5-DUDOSIDAD"), c("V17-B5-DUDOSIDAD", "min"), c("V17-B5-DUDOSIDAD", "max"), " %", 2)])
pagina("I", "I. Qué ha pasado",
       f"No es 2007: el crédito para vivienda ha bajado del {n(c('V19-P7-CREDITO-PIB-PICO'))} % al {n(c('V17-B5-CREDITO-PIB'))} % del PIB, y el precio sube sin un auge del crédito",
       f'<div class="two"><div class="ex">{g}<p class="cap">Saldo del crédito a hogares para vivienda sobre el PIB de cuatro trimestres, %</p><div style="margin-top:14px">{r}</div></div>'
       f'<ul class="so"><li>El crédito crece a un {n(c("V17-B5-CREDITO-TASA"), 1)} % anual, por debajo de su media ({n(c("V17-B5-CREDITO-TASA", "min"), 1)} %); en 2005-2007 crecía a más del 20 %.</li>'
       f'<li>Al menos un {n(c("V17-B5-SIN-HIPOTECA-MIN"))} % de las compraventas de 2025 se hicieron sin hipoteca: la demanda se apoya en ahorro, no en deuda.</li>'
       f'<li>Ninguno de los cuatro cocientes nacionales muestra exuberancia estadística (contraste GSADF con ajuste), aunque la potencia del contraste es baja.</li>'
       f'<li>Por eso «hay burbuja» y «no hay ningún desequilibrio» son afirmaciones engañosas: el nivel del precio es alto y el crédito, contenido.</li></ul></div>',
       F(["ecb_bsi", "ine_cnt", "bde_si", "imf"], "V19-P7-CREDITO-PIB-PICO, V17-B5-CREDITO-PIB, V17-B5-CREDITO-TASA, V17-B5-LTV80, V17-B5-DUDOSIDAD, V17-B5-SIN-HIPOTECA-MIN, V72-GSADF-ratios-bh",
         "Media histórica y máximo según el Banco de España. El FMI recomienda vigilar los préstamos con LTV alto en las zonas de oferta rígida."))

PAIS = {"ES": ("España", "var(--cyan)", 0), "EA20": ("Zona del euro", "var(--nv)", 1), "PT": ("Portugal", "var(--g1)", 0), "NL": ("Países Bajos", "var(--g1)", 1),
        "DE": ("Alemania", "var(--g2)", 0), "FR": ("Francia", "var(--g2)", 1), "IT": ("Italia", "var(--g2)", 2)}
hp = HP[HP.index >= "2015T1"]
HPV = {k: float(hp[k].dropna().iloc[-1] - 100) for k in PAIS}   # la variación de cada país figura en la nota de V19-P7-HPI-ES-DESDE-2015
xs = [round(xq(i), 2) for i in hp.index]
g = linea("paises", {"x": xs, "s": [{"k": v[0], "v": [round(float(z), 0) if pd.notna(z) else None for z in hp[k]], "c": v[1], "d": v[2], "w": 4 if k == "ES" else 2}
                                    for k, v in PAIS.items()], "y": {"min": 80, "max": 320, "step": 40}, "xt": [2015, 2018, 2020, 2022, 2024, 2026]}, 380,
          "Índice de precios de vivienda de Eurostat, 2015=100, España y referencias")
pagina("I", "I. Qué ha pasado",
       f"España ha duplicado su precio desde 2015 (+{n(c('V19-P7-HPI-ES-DESDE-2015'))} %), más que la zona del euro (+{n(c('V19-P7-HPI-EA20-DESDE-2015'))} %), en una subida que comparten Portugal y los Países Bajos",
       lado(g, [f"La subida es europea en su dirección y española en su intensidad: entre las referencias, de +{n(c('V19-P7-HPI-ES-DESDE-2015', 'min'))} % a +{n(c('V19-P7-HPI-ES-DESDE-2015', 'max'))} %.",
                f"Las mayores subidas son las de Portugal (+{n(HPV['PT'])} %) y los Países Bajos (+{n(HPV['NL'])} %); las menores, Italia (+{n(HPV['IT'])} %) y Francia (+{n(HPV['FR'])} %).",
                "Alemania y Francia bajaron en 2022-2023, cuando subieron los tipos de interés; en España el precio siguió subiendo, sin un auge del crédito (página anterior).",
                "La OCDE y la Comisión Europea sitúan la falta de oferta en las áreas urbanas entre los problemas comunes a la UE."],
            "Índice de precios de vivienda (transacciones), media de 2015 = 100, trimestral, nominal"),
       F(["eu_hpi", "oecd_bbb", "ec_plan"], "V19-P7-HPI-ES-DESDE-2015, V19-P7-HPI-EA20-DESDE-2015"))

# ================================================================== II. Por qué
an = A7.loc[1995:2025]
cols = "".join(f'<div class="col" title="{a_}: {n(v)}"><i style="height:{100 * v / 620000:.1f}%"></i><span>{a_ if a_ % 5 == 0 else ""}</span></div>'
               for a_, v in an.terminadas.items())
refs = (f'<div class="hl" style="bottom:{100 * HOG_ANUAL / 620000:.2f}%"><span>Hogares nuevos al año, 2021-2025: {mil(HOG_ANUAL)}</span></div>'
        f'<div class="hl h2" style="bottom:{100 * NEC10 / 620000:.2f}%"><span>Necesaria para cerrar el déficit en 10 años: {mil(NEC10)}</span></div>')
g = f'<div class="cols">{refs}{cols}</div>'
pagina("II", "II. Por qué",
       f"Se forman tres hogares por cada vivienda que se termina: la producción actual es una séptima parte de la de 2006",
       lado(g, [f"Desde 2021 se terminan unas {mil(PROD)} viviendas al año y se forman unos {mil(HOG_ANUAL)} hogares: {n(c('V19-P7-HOGARES-POR-VIVIENDA-2021-2025'), 1)} hogares por vivienda.",
                f"La producción cayó de {n(BOOM)} viviendas al año en 2005-2007 a {n(c('V19-P7-TERMINADAS-MIN'))} en 2014 y no se ha recuperado.",
                f"El déficit acumulado de 2021 a 2024 va de {mil(c('L3-DEF-2124-SINBAJAS', 'min'))} a {mil(c('L3-DEF-2124-SINBAJAS', 'max'))} viviendas (cota con supuestos explícitos).",
                f"La capacidad del sector es un límite: {n(c('V17-D3-OCUPADOS-CONSTRUCCION'))} mil ocupados en construcción en 2025, frente a {n(c('V17-D3-OCUPADOS-CONSTRUCCION', 'max'))} mil en 2007."],
            "Viviendas terminadas al año (certificados de fin de obra), 1995-2025, con dos referencias de demanda"),
       F(["mivau_fo", "ine_ecp", "ine_epa", "bde_ia25"], "V17-D3-PROD-ACTUAL, V17-D3-PROD-BOOM, V17-D3-HOGARES-CAMBIO-2021-2026, V19-P7-HOGARES-POR-VIVIENDA-2021-2025, V19-P7-TERMINADAS-MIN, V17-D3-PROD-NECESARIA-10A, L3-DEF-2124-SINBAJAS, V17-D3-OCUPADOS-CONSTRUCCION",
         "Hogares nuevos según la Estadística Continua de Población; los terminados no restan la reposición del parque ni la vivienda secundaria."), "porque")

w1 = barras([("Saldo vegetativo (nacimientos menos defunciones)", c("V17-D3-SV-ACUMULADO"), "c4"), ("Saldo migratorio y ajustes estadísticos", c("V17-D3-RESIDUO-MIGRACION"), "c1"),
             ("Crecimiento de la población", c("V17-D3-POB-CRECIMIENTO"), "c3")], 4_400_000, fmt=lambda v: ("+" if v > 0 else "") + mill(v) + " M", minimo=-1_200_000)
w2 = barras([("Más población", c("V17-D3-HOGARES-MOTOR-POBLACION"), "c1"), ("Envejecimiento (estructura por edad)", c("V17-D3-HOGARES-MOTOR-EDAD"), "c1"),
             ("Cambios en la formación de hogares (jefatura)", c("V17-D3-HOGARES-MOTOR-JEFATURA"), "c2")], 1_000_000, fmt=lambda v: ("+" if v > 0 else "") + mil(v), minimo=-100_000)
pagina("II", "II. Por qué",
       f"La población crece solo por la migración, y el envejecimiento añade hogares: {mill(c('V17-D3-HOGARES-CAMBIO-2021-2026'))} millones de hogares más en cinco años",
       f'<div class="two"><div class="ex"><h4>Población residente, 1-1-2015 a 1-1-2026</h4>{w1}<h4 style="margin-top:22px">Hogares nuevos 2021-2026 por componente (descomposición contable)</h4>{w2}</div>'
       f'<ul class="so"><li>Desde 2017 mueren más personas de las que nacen; toda la población nueva procede del saldo migratorio.</li>'
       f'<li>El envejecimiento añade hogares aunque la población no crezca: las personas mayores viven en hogares más pequeños.</li>'
       f'<li>Viven de alquiler el {n(c("V17-D3-TENENCIA-ALQUILER-EXTR"))} % de los hogares cuya persona de referencia nació en el extranjero y el {n(c("V17-D3-TENENCIA-ALQUILER-ESP"))} % del resto: la demanda de quien llega se dirige sobre todo al alquiler.</li>'
       f'<li>Es contabilidad, no un efecto: cualquier aumento de población añade hogares sea cual sea su origen, y no hay evidencia de que un hogar inmigrante presione más que otro equivalente.</li></ul></div>',
       F(["ine_ecp", "ine_censo"], "V17-D3-POB-CRECIMIENTO, V17-D3-SV-ACUMULADO, V17-D3-RESIDUO-MIGRACION, V17-D3-HOGARES-CAMBIO-2021-2026, V17-D3-HOGARES-MOTOR-*, V17-D3-TENENCIA-*",
         "Descomposición de Shapley anual (V16): sus componentes no tienen por qué sumar exactamente el cambio observado de la Estadística Continua de Población."))

vc = [("Índice de precios de vivienda (INE), por comunidad", "V17-D3-VARIANZA-COMUN-IPV-CCAA"), ("Índice de precios de vivienda (INE), por provincia", "V17-D3-VARIANZA-COMUN-IPVA"),
      ("Alquiler mediano (SERPAVI), por provincia", "V17-D3-VARIANZA-COMUN-SERPAVI"), ("IPC de alquiler, por provincia", "V17-D3-VARIANZA-COMUN-IPC-ALQUILER"),
      ("Valor tasado (MIVAU), por provincia", "V17-D3-VARIANZA-COMUN-VALOR-TASADO")]
ic = "".join(f'<div class="ci"><span>{e(t)}</span><span class="ct"><i class="cib" style="left:{c(i, "min"):.1f}%;width:{c(i, "max") - c(i, "min"):.1f}%"></i>'
             f'<i class="cip" style="left:{c(i):.1f}%"></i></span><b>{n(c(i))} %</b></div>' for t, i in vc)
ic = f'<div class="cis"><div class="cia"><span></span><span class="ct"><em style="left:0">0 %</em><em style="left:50%">50 %</em><em style="left:100%">100 %</em></span><b></b></div>{ic}</div>'
pagina("II", "II. Por qué",
       f"La subida es sobre todo nacional: entre el {n(c('V17-D3-VARIANZA-COMUN-VALOR-TASADO'))} % y el {n(c('V17-D3-VARIANZA-COMUN-IPV-CCAA'))} % de la variación del precio es común a todo el territorio",
       lado(ic, ["Lo común a todas las provincias (renta, tipos de interés, demografía, crédito) explica la mayor parte de la variación anual de los precios de compra.",
                 f"Desde 2020 el componente común domina en la compra: {n(c('V18-AUX-D3-IPV-CCAA-2020-2025'))} % en el IPV por comunidad, frente a {n(c('V18-AUX-D3-IPV-CCAA-2015-2019'))} % en 2015-2019.",
                 "En el alquiler el resultado es mixto: el componente local pesa más y ha ganado peso desde 2020.",
                 "Implicación: un factor local (turísticos en un barrio, un gran propietario en una ciudad) no puede explicar una subida que comparten casi todas las provincias."],
            "Cuota de la varianza de la variación anual debida al componente común (año); punto: estimación; barra: intervalo de confianza al 95 % por bootstrap de provincias"),
       F(["ine_ipv", "mivau_vt", "ine_ecp"], "V17-D3-VARIANZA-COMUN-*, V18-AUX-D3-IPV-CCAA-2015-2019, V18-AUX-D3-IPV-CCAA-2020-2025",
         "Provincias selladas para la validación del proyecto excluidas; cuotas descriptivas (C4)."))

per = ["1995T1-2007T4", "2008T1-2013T4", "2014T1-2019T4", "2022T3-2026T2"]
etq = {"1995T1-2007T4": "1995-2007", "2008T1-2013T4": "2008-2013", "2014T1-2019T4": "2014-2019", "2022T3-2026T2": "2022-2026"}
filas_c = []
for p_ in per:
    ob = c(f"V18-C5-{p_}-00-NOEXPL-P")
    e3 = c(f"V18-C5I-{p_}-00-E3-P")
    e7 = c(f"V18-C5I-{p_}-00-E7-P") if f"V18-C5I-{p_}-00-E7-P" in CK.index else 0.0
    ne = c(f"V18-AUX-JE-NOEXPL-{p_}-P")
    filas_c.append((etq[p_], ob, e3, e7, ne))
IZQ, DER = 45, 75   # escala del gráfico: de -45 a +75 puntos


def seg(v, cl):
    return f'<i class="{cl}" style="width:{100 * abs(v) / (IZQ if v < 0 else DER):.2f}%"></i>'
acc = '<div class="acc"><div class="acl"><span><i class="c1"></i>Inmigración (magnitud de la literatura)</span><span><i class="c3"></i>Tipos de interés (literatura)</span><span><i class="c2"></i>Sin explicar por estos factores</span></div>'
for et, ob, e3, e7, ne in filas_c:
    pos = [(v, cl) for v, cl in ((e3, "c1"), (e7, "c3"), (ne, "c2")) if v > 0]
    neg = [(v, cl) for v, cl in ((e3, "c1"), (e7, "c3"), (ne, "c2")) if v < 0]
    acc += (f'<div class="ar"><span class="an">{et}<small>observada {("+" if ob > 0 else "") + n(ob, 1)} pp</small></span><span class="at">'
            f'<span class="neg" style="width:{100 * IZQ / (IZQ + DER):.2f}%">{"".join(seg(v, cl) for v, cl in neg)}</span><span class="pos" style="width:{100 * DER / (IZQ + DER):.2f}%">{"".join(seg(v, cl) for v, cl in pos)}</span></span></div>')
acc += (f'<div class="aax"><span></span><span class="at" style="--z:{100 * IZQ / (IZQ + DER):.2f}%"><em style="left:0">−{IZQ}</em><em style="left:var(--z)">0</em>'
        f'<em style="left:100%">+{DER} pp</em></span></div></div>')
f22 = filas_c[-1]
pagina("II", "II. Por qué",
       f"Con las magnitudes de la literatura, la inmigración y los tipos de interés dan cuenta de una parte pequeña de la subida: desde 2022, unos {n(f22[2] + f22[3], 1)} de {n(f22[1], 1)} puntos",
       lado(acc, [f"Subida real de 2022 a 2026: {n(f22[1], 1)} puntos. Inmigración: {n(f22[2], 1)} (de {n(c('V18-C5I-2022T3-2026T2-00-E3-P', 'min'), 1)} a {n(c('V18-C5I-2022T3-2026T2-00-E3-P', 'max'), 1)}); tipos: {n(f22[3], 1)}.",
                  f"Quedan sin explicar {n(f22[4], 1)} puntos (de {n(c('V18-AUX-JE-NOEXPL-2022T3-2026T2-P', 'min'), 1)} a {n(c('V18-AUX-JE-NOEXPL-2022T3-2026T2-P', 'max'), 1)}): oferta, renta, expectativas y demanda que la literatura no permite cifrar por separado.",
                  f"En el auge de 1995-2007 la inmigración da cuenta de {n(filas_c[0][2], 1)} de {n(filas_c[0][1], 1)} puntos, menos que la cuarta parte que estimaron González y Ortega para 2000-2010.",
                  "Es contabilidad con elasticidades de otros estudios, rotulada como juicio experto: no es una atribución causal ni una estimación propia."],
            "Variación del precio real de compra por periodo, puntos porcentuales (100 × Δln), y parte asociada a cada factor con su magnitud de la literatura"),
       F(["go2013", "saiz2007", "mivau_vt", "ine_cnt"], "V18-C5-*-00-NOEXPL-P, V18-C5I-*-00-E3-P, V18-C5I-*-00-E7-P, V18-AUX-JE-NOEXPL-*-P, V18-AUX-LIT-GO2013-FRACCION",
         "La versión con solo estimaciones propias deja el 100 % sin explicar: ningún diseño español supera las pruebas (documento final, parte V)."))

fact = [
    ("Formación de hogares (población y envejecimiento)", f"{mill(c('V17-D3-HOGARES-CAMBIO-2021-2026'))} millones de hogares nuevos en 2021-2026", "Alto", "Hecho contable", "a"),
    ("Producción de viviendas", f"{mil(PROD)} al año frente a {mil(HOG_ANUAL)} hogares", "Alto", "Hecho y cota", "a"),
    ("Factores nacionales: renta, tipos, crédito", f"{n(c('V17-D3-VARIANZA-COMUN-IPV-CCAA'))} % de la variación es común", "Alto", "Descriptivo", "a"),
    ("Tipos de interés", f"Literatura: de {n(c('V18-B5-E7', 'min'))} a {n(c('V18-B5-E7', 'max'))} % del precio por +100 pb", "Medio", "Literatura; no medido en España", "m"),
    ("Compradores no residentes", f"{n(c('V16-Q8-1'), 1)} % de las compras; literatura: +{n(c('V18-B5-E9', 'min'), 1)} a +{n(c('V18-B5-E9', 'max'), 1)} % por punto", "Medio, local", "Literatura", "m"),
    ("Inmigración como grupo", "Mismo efecto que cualquier aumento de población; sin magnitud propia", "No separable", "Engañosa como causa única", "b"),
    ("Viviendas turísticas", f"{n(c('V17-AUD-DP-TUR-NAC-AUMENTO-2020-2024'), 1)} % del parque de alquiler (aumento 2020-2024)", "Bajo nacional; alto en barrios", "Asociación local", "b"),
    ("Grandes tenedores", f"{n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'min'), 1)}-{n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'max'), 1)} % del alquiler habitual", "Bajo nacional", "Sin diseño", "b"),
]
tb = "".join(f'<tr><td>{e(a_)}</td><td>{e(b_)}</td><td><span class="hb {k}"></span>{e(p_)}</td><td>{e(d_)}</td></tr>' for a_, b_, p_, d_, k in fact)
pagina("II", "II. Por qué",
       "Ningún factor por sí solo explica la subida: pesan la falta de viviendas frente a los hogares y los factores nacionales; los culpables habituales pesan poco a escala nacional",
       f'<table class="stack"><thead><tr><th>Factor</th><th>Qué muestran los datos</th><th>Peso en la subida nacional</th><th>Solidez de la evidencia</th></tr></thead><tbody>{tb}</tbody></table>'
       '<p class="note">El peso es una lectura de este informe a partir de las páginas anteriores y de la literatura (juicio experto), no una estimación. Los factores no son independientes: más empleo atrae población y eleva la renta a la vez.</p>',
       F(["ine_ecp", "mivau_fo", "mivau_tx", "ine_vut", "catastro", "br2018", "glo2020"],
         "V17-D3-*, V18-B5-E7, V18-B5-E9, V16-Q8-1, V17-AUD-DP-TUR-NAC-AUMENTO-2020-2024, V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS"))

# ================================================================== III. Dónde
g = barras([("Aumento de la población, 2015-2025", c("V19-P5-CUOTA-POB-6AREAS"), "c1"), ("Aumento de los afiliados, 2015-2024", c("V19-P5-CUOTA-EMP-6AREAS"), "c1"),
            ("Hogares nuevos proyectados, 2026-2040", c("V19-P5-CUOTA-HOGARES-6AREAS"), "c1"), ("Aumento de las viviendas, 2015-2025", c("V19-P5-CUOTA-VIV-6AREAS"), "c3"),
            ("Solares (suelo urbano vacante), 2026", c("V19-P5-CUOTA-SOLARES-6AREAS"), "c3")], 100, fmt=lambda v: n(v) + " %")
pagina("III", "III. Dónde",
       f"Seis áreas urbanas absorbieron el {n(c('V19-P5-CUOTA-POB-6AREAS'))} % de la población nueva, pero solo el {n(c('V19-P5-CUOTA-VIV-6AREAS'))} % de las viviendas nuevas, y tienen el {n(c('V19-P5-CUOTA-SOLARES-6AREAS'))} % de los solares",
       lado(g, ["Madrid, Barcelona, Sevilla, Málaga, Valencia y Alicante-Elche: las seis mayores grandes áreas urbanas analizadas.",
                f"Allí se añadieron {n(c('V19-P5-VIV-POR-100-HAB-6AREAS'))} viviendas por cada 100 habitantes nuevos; en el resto, {n(c('V19-P5-VIV-POR-100-HAB-RESTO'))}.",
                f"Las cinco provincias con más déficit reúnen la mitad del déficit 2021-2025; catorce reúnen el 80 %.",
                "El Joint Research Centre de la Comisión sitúa casi el 70 % de la escasez española en cinco áreas metropolitanas: la misma conclusión con otro método."],
            "Cuota de las seis áreas sobre el territorio analizado, %"),
       F(["mivau_au", "ine_ecp", "segsoc", "catastro", "ec_plan"], "V19-P5-CUOTA-*, V19-P5-VIV-POR-100-HAB-*, V17-D3-DEFICIT-CONCENTRACION-50, V17-D3-DEFICIT-CONCENTRACION-80",
         "Sin diez provincias reservadas para la validación del proyecto ni municipios de bloques sellados (Valencia pierde el 44 % de su área)."), "donde")

a = AREAS.set_index("area")
filas = [(x.replace("Área de ", ""), float(a.loc[x, "viv_por_100_hab_nuevos"]), "c1" if x != "Área de Sevilla" else "c2") for x in SEIS]
filas.append(("Fuera de las grandes áreas", float(a.loc["Fuera de las grandes áreas urbanas", "viv_por_100_hab_nuevos"]), "c3"))
g = barras(filas, 150, fmt=lambda v: n(v), marca=c("V19-P5-VIV-POR-100-HAB-RESTO"), marca_txt="Resto del territorio analizado")
pagina("III", "III. Dónde", "En las grandes áreas que más crecen se ha construido una vivienda por cada cuatro o cinco habitantes nuevos",
       lado(g, ["Madrid, Barcelona, Valencia, Málaga y Alicante-Elche están entre 18 y 26 viviendas por 100 habitantes nuevos (con 2,5 personas por hogar, harían falta unas 40).",
                "Sevilla es la excepción porque su población analizada apenas creció en 2015-2025: el cociente es alto por el denominador.",
                "Fuera de las grandes áreas el cociente supera 100: pesan las segundas residencias y los municipios que pierden población; no indica oferta útil donde hay empleo."],
            "Viviendas añadidas por cada 100 habitantes nuevos, 2015-2025"),
       F(["catastro", "ine_ecp", "mivau_au"], "V19-P5-VIV-POR-100-HAB-*; detalle en output/v19/p5_areas.csv"))

g = barras([("2002-2007", c("V19-P2-CUOTA-TOP5-CREC-2002-2007"), "c2"), ("2014-2019", c("V19-P2-CUOTA-TOP5-CREC-2014-2019"), "c1"),
            ("2019-2024", c("V19-P2-CUOTA-TOP5-CREC-2019-2024"), "c1 h")], 60, fmt=lambda v: n(v, 1) + " %",
           marca=c("V19-P2-CUOTA-TOP5-EMPLEO"), marca_txt="Su peso en el empleo")
pagina("III", "III. Dónde", f"El empleo se concentra: las cinco provincias con más empleo se llevaron la mitad del empleo nuevo de 2019-2024, más que su peso",
       lado(g, [f"Su peso en el empleo total es del {n(c('V19-P2-CUOTA-TOP5-EMPLEO'), 1)} %; desde 2014 se llevan más empleo nuevo que ese peso.",
                f"En 2014-2024 las provincias grandes crecieron más que las pequeñas (pendiente de Gibrat {n(c('V19-P2-GIBRAT-2014-2024'), 2)}, distinta de cero).",
                "La literatura lo explica: las restricciones de vivienda en las ciudades más productivas frenan la llegada de trabajadores y reducen el crecimiento de todo el país.",
                "La concentración no se corrige sola: desde 1980 los pesos de población de las grandes regiones españolas apenas cambian."],
            "Cuota de las cinco provincias con más empleo en el aumento del empleo de cada periodo, %"),
       F(["ine_epa", "hm2019", "bde_do"], "V19-P2-CUOTA-TOP5-*, V19-P2-GIBRAT-2014-2024", "Asociación descriptiva (C4)."))

filas = []
for x in SEIS:
    v = a.loc[x, "siu_pendientes_sobre_hogares"]
    if pd.notna(v):
        filas.append((x.replace("Área de ", ""), float(v), "c1" if v >= 1 else "c4"))
g = barras(filas, 4.5, fmt=lambda v: n(v, 2), marca=1.0, marca_txt="1 vivienda por hogar nuevo")
pagina("III", "III. Dónde",
       f"El suelo no se agota en España, pero escasea donde hace falta: en las grandes áreas, el suelo en desarrollo da {n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} viviendas por hogar nuevo, sin contar el atraso",
       lado(g, [f"En toda España el planeamiento prevé {mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} millones de viviendas pendientes, más que los {mill(c('V19-P1-NECESIDAD-ACUM-2041'), 2)} millones necesarios hasta 2041.",
                f"En las seis grandes áreas, con ejecución del 75 %, {n(c('V19-P5-SIU-PENDIENTES-6AREAS', 'min'), 2)}; con un 50 % más de densidad, {n(c('V19-P5-SIU-PENDIENTES-6AREAS', 'max'), 2)}.",
                f"Zonas inundables: al menos el {n(c('V19-P5-INUNDABLE-6AREAS'), 1)} % de esas áreas; Red Natura 2000: el {n(c('V19-P5-NATURA-6AREAS'), 1)} %.",
                "El cuello de botella es el tiempo: la CNMC estima de 10 a 15 años para urbanizar y edificar, con frecuentes anulaciones de planes."],
            "Viviendas previstas pendientes en el planeamiento por hogar nuevo proyectado 2026-2040"),
       F(["mivau_siu", "miteco", "bde_ia25", "cnmc", "ine_proh"], "V19-P5-SIU-*, V19-P5-INUNDABLE-6AREAS, V19-P5-NATURA-6AREAS, V19-P1-NECESIDAD-ACUM-2041",
         "El Banco de España cifra unos 7 millones de viviendas potenciales en el planeamiento y 1,1 millones en las seis grandes áreas."))

# ================================================================== IV. Qué funciona
q = PROV[PROV.q_central.notna()].sort_values("q_central", ascending=False)
filas = "".join(
    f'<div class="dr"><span>{e(r.provincia)}</span><span class="dt"><i style="--x:{min(100, 100 * r.q_central / 2):.1f}%" class="{"hi" if r.q_central > 1.25 else "lo" if r.q_central < 0.75 else "md"}"></i></span><b>{n(r.q_central, 2)}</b></div>'
    for r in q.itertuples())
dots = (f'<div class="dots"><div class="band"></div><div class="axl" style="--p:.375">0,75</div><div class="axl" style="--p:.625">1,25</div>{filas}</div>')
pagina("IV", "IV. Qué funciona",
       f"Construir a precio de mercado solo cubre con holgura el coste en {int(N_BANDA['alto'])} de {N_PROV} provincias; en {int(N_BANDA['bajo'])} el precio queda claramente por debajo",
       lado(dots, ["Coste mínimo: construcción por contrata de 1.375 €/m² (1.100-1.645), más suelo (20 %) y margen (17 %), según la regla de Glaeser y Gyourko.",
                   "Por encima de 1,25 veces el coste: Madrid, Gipuzkoa, Barcelona y Bizkaia. Málaga queda justo debajo y pasa por encima con el precio de la vivienda de hasta 5 años.",
                   f"Con el valor tasado nacional el cociente es {n(c('V19-P1-Q-NACIONAL'), 2)}: el promedio esconde mercados muy distintos.",
                   f"Con el precio de la vivienda reciente, {int(c('V19-P6-PROV-Q-SOBRE-GG-OBRA-NUEVA'))} provincias superan 1,25 y {int(c('V19-P6-PROV-Q-BAJO-075-OBRA-NUEVA'))} quedan por debajo de 0,75."],
            "Valor tasado de la vivienda libre 2024 sobre el coste mínimo de producir con suelo y margen; banda gris: precio no distinto del coste (0,75-1,25)"),
       F(["mivau_vt", "gg2018", "gg2017"], "V19-P1-PROV-Q-*, V19-P1-Q-NACIONAL, V19-P6-PROV-Q-*",
         "Costes de construcción: UVE, IVE y APCE (juicio experto, rotulado). Detalle en output/v19/p1_umbral_provincial.csv."), "funciona")

st = "".join(f'<i class="{k}" style="width:{ATRASO_BANDA[b]:.1f}%"><span>{n(ATRASO_BANDA[b])} %</span></i>' for b, k in (("alto", "hi"), ("medio", "md"), ("bajo", "lo")))
leg = (f'<div class="lg"><span class="hi">Precio por encima de 1,25 veces el coste ({int(N_BANDA["alto"])} provincias)</span>'
       f'<span class="md">Entre 0,75 y 1,25 ({int(N_BANDA["medio"])})</span><span class="lo">Por debajo de 0,75 ({int(N_BANDA["bajo"])})</span></div>')
pagina("IV", "IV. Qué funciona",
       f"El atraso se reparte en dos mundos: un {n(ATRASO_BANDA['alto'])} % donde construir es rentable y un {n(ATRASO_BANDA['bajo'])} % donde el precio no cubre el coste",
       lado(f'<div class="stk">{st}</div>{leg}',
            ["En las provincias caras (Madrid, Barcelona, Gipuzkoa, Bizkaia) más producción tiene comprador al precio que la paga: la palanca es producir más y antes.",
             "Donde el precio no cubre el coste, la promoción a precio de mercado no se financia: la necesidad pide parque existente, vivienda protegida o ayudas a la renta.",
             "La franja intermedia es la más sensible al coste de construir y a la financiación del promotor.",
             f"La literatura más reciente estima que cada 1 % de oferta nueva cercana reduce el alquiler en torno a un {n(-c('V18-B5-E6'), 2)} % (un estudio, con datos de Alemania): construir alivia, pero despacio."],
            f"Reparto del atraso de vivienda de las {len(con)} provincias analizadas con dato, según el cociente precio/coste"),
       F(["mivau_vt", "gg2018", "mense", "bde_ia25"], "V19-P1-ATRASO-CUOTA-Q-BAJO, V18-B5-E6; reparto por banda calculado sobre output/v19/p1_umbral_provincial.csv"))

# ---------------- el debate público
DEBATE = [
    ("«Es una burbuja como la de 2007»", "engañosa", "Auditoría del proyecto",
     f"El crédito está en el {n(c('V17-B5-CREDITO-PIB'))} % del PIB (máximo: {n(c('V19-P7-CREDITO-PIB-PICO'))} %), crece por debajo de su media y la dudosidad es del {n(c('V17-B5-DUDOSIDAD'), 2)} %. "
     f"El precio sobre la renta está un {n(-c('V17-AUD-DP-BUR-PRECIO-RENTA-FRENTE-2007'), 1)} % por debajo de 2007. Ninguna serie muestra exuberancia estadística. Lo contrario, «no hay ningún desequilibrio», también es engañoso: el nivel es alto frente a la renta."),
    ("«La culpa es de la inmigración»", "engañosa", "Auditoría del proyecto",
     f"La población crece por la migración ({mill(c('V17-D3-RESIDUO-MIGRACION'), 2)} millones en 2015-2025) y eso añade hogares, como cualquier aumento de población. "
     f"Con las magnitudes de la literatura, la inmigración da cuenta de {n(c('V18-C5I-2022T3-2026T2-00-E3-P'), 1)} de {n(c('V18-C5-2022T3-2026T2-00-NOEXPL-P'), 1)} puntos de la subida desde 2022; la estimación propia no es concluyente. Atribuir la subida a un grupo no tiene base."),
    ("«La culpa es de los pisos turísticos»", "engañosa", "Auditoría del proyecto",
     f"A escala nacional, su aumento de 2020-2024 equivale al {n(c('V17-AUD-DP-TUR-NAC-AUMENTO-2020-2024'), 1)} % del parque de alquiler. En el 10 % de las secciones censales más expuestas superan el {n(c('V17-AUD-DP-TUR-SEC-P90'))} % del alquiler: "
     f"el efecto es local (en Barcelona, en torno a un {n(c('V17-AUD-RA-TUR-BCN-TRASLACION'), 1)} % del alquiler medio), no nacional."),
    ("«Los fondos y grandes tenedores controlan el mercado»", "incorrecta", "Auditoría del proyecto",
     f"Los titulares de más de diez viviendas tienen el {n(c('V17-AUD-OT-CAT-GT-PARQUE-2026'), 1)} % del parque y, con supuestos, entre el {n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'min'), 1)} y el {n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'max'), 1)} % del alquiler habitual privado. "
     f"La concentración es local: en Barcelona ciudad, el {n(c('V17-AUD-OT-OHB-BCN-GT-SIN-ADMINISTRACIONES'), 1)} % del alquiler sin contar las administraciones (2021)."),
    ("«Hay millones de viviendas vacías: no falta vivienda»", "engañosa", "Lectura de este informe",
     f"El Censo 2021 cuenta hasta {mill(c('V17-AUD-OT-VAC-COBERTURA', 'max'), 1)} millones de viviendas vacías por consumo eléctrico, pero el {n(c('V17-AUD-OT-VAC-CUOTA-MUN-PEQUENOS'))} % está en municipios pequeños y hay menos vacías donde hay más presión. "
     f"Movilizables en zonas con presión: unas {mil(c('B1-H6'))} en diez años. Con ellas y el triple de producción, la brecha se cerraría hacia {int(c('V19-P1-CIERRE-X3-VACIAS'))}: ayudan, no sustituyen a construir."),
    ("«El suelo se ha agotado»", "engañosa", "Lectura de este informe",
     f"El planeamiento prevé {mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} millones de viviendas pendientes en España, más que lo necesario hasta 2041. Escasea en los polos de empleo ({n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} por hogar nuevo en las seis grandes áreas) "
     "y tarda de 10 a 15 años en convertirse en viviendas. El problema es de lugar y de plazo, no de cantidad física."),
    ("«Construir más no baja los precios»", "engañosa", "Lectura de este informe",
     f"La literatura internacional estima una elasticidad del alquiler a la oferta nueva cercana de {n(c('V18-B5-E6'), 2)} y el Banco de España una elasticidad de la oferta en torno a 0,45: construir alivia, despacio y sobre todo donde el precio supera el coste. "
     "En España no se ha medido con un diseño que supere las pruebas."),
    ("«Con tipos altos bajarán los precios»", "se sostiene con matices", "Auditoría del proyecto",
     f"La literatura estima de {n(c('V18-B5-E7', 'min'))} a {n(c('V18-B5-E7', 'max'))} % del precio por cada 100 puntos básicos a dos años. Pero entre 2021 y 2024 los tipos subieron 4,5 puntos y el IPV subió un {n(c('V17-AUD-DP-TIP-IPV-2022-2024'), 1)} %: "
     "con oferta escasa y compras sin hipoteca, los tipos frenan sin invertir la tendencia."),
    ("«El precio (o el alquiler) ha subido un X %»", "se sostiene con matices", "Auditoría del proyecto",
     f"Depende de la medida. De 2019 a 2025, deflactado por la renta por hogar, el IPV subió un {n(c('V17-AUD-DP-PRE-IPV-REAL-RENTA'), 1)} % y el IPC de alquiler bajó un {n(-c('V17-AUD-DP-ALQ-IPC-REAL-RENTA'), 1)} %, "
     "mientras los contratos nuevos subían más. Una cifra sin su medida no es un dato."),
]
tarjetas = [f'<div class="cl"><div class="ch">{chip(v)}<small>{e(o)}</small></div><h3>{e(t)}</h3><p>{e(txt)}</p></div>' for t, v, o, txt in DEBATE]
pagina("IV", "IV. Qué funciona · El debate",
       "Las explicaciones únicas del debate no resisten los datos: no hay burbuja de crédito, ningún grupo explica la subida nacional y las vacías no sustituyen a construir",
       f'<div class="cls">{"".join(tarjetas[:5])}</div>',
       F(["bde_si", "ine_ecp", "ine_vut", "glo2020", "catastro", "ine_censo", "mivau_siu"],
         "V17-B5-*, V17-AUD-DP-*, V17-D3-RESIDUO-MIGRACION, V18-C5I-2022T3-2026T2-00-E3-P, V17-AUD-OT-*, V17-AUD-RA-TUR-BCN-TRASLACION, B1-H6, V19-P1-CIERRE-X3-VACIAS",
         "Veredictos sobre la afirmación, nunca sobre quien la formula. «Auditoría del proyecto»: veredicto de V17, que V18 no cambia (documento final, parte VIII)."), "debate")
pagina("IV", "IV. Qué funciona · El debate",
       "Tampoco las respuestas simples: el suelo no se ha agotado pero tarda en llegar, construir alivia despacio, los tipos frenan sin invertir la tendencia y toda cifra depende de su medida",
       f'<div class="cls">{"".join(tarjetas[5:])}</div>',
       F(["mense", "bde_ia25", "ine_ipv", "bde_si", "mivau_siu", "cnmc"], "V18-B5-E6, V18-B5-E7, V17-AUD-DP-TIP-IPV-2022-2024, V17-AUD-DP-PRE-IPV-REAL-RENTA, V17-AUD-DP-ALQ-IPC-REAL-RENTA, V19-P5-SIU-*",
         "«Lectura de este informe»: conclusión de V19 sobre datos ya publicados; no es un veredicto de la auditoría de V17."))

MED = [
    ("Más oferta donde hay presión", "se sostiene con matices", f"Elasticidad del alquiler a la oferta nueva: {n(c('V18-B5-E6'), 2)} (un estudio); tarda años", "Polos con precio > coste"),
    ("Movilizar vivienda vacía", "se sostiene con matices", f"Unas {mil(c('B1-H6'))} movilizables en zonas con presión en diez años; sin evidencia de que baje precios", "Todos, sobre todo intermedios"),
    ("Vivienda pública o social", "se sostiene con matices", f"Parque social de España muy por debajo del {n(c('V17-AUD-OT-PUB-UE-MEDIA-SIMPLE'), 1)} % de la UE; {mil(c('V17-AUD-OT-PUB-CALIF-MEDIA-2021-2025'))} calificaciones al año", "Mercados bajo el coste y rentas bajas"),
    ("Regular la vivienda turística", "se sostiene con matices", "Prometedora en la literatura; efecto agregado acotado, local no medido en España", "Barrios muy expuestos"),
    ("Rebajar el ITP", "se sostiene con matices", f"Literatura: de {n(c('V18-B5-E8', 'min'), 1)} a {n(c('V18-B5-E8', 'max'), 1)} % del precio por punto; en España no medido con diseño", "Neutral por territorio"),
    ("Topes a la renta de los contratos nuevos", "engañosa", f"Renta de los contratos regulados un {n(-100 * c('V18-E2-R1'), 1)} % menor en Cataluña, con diferencia que se reduce; efecto sobre la oferta en disputa", "Ayuda al inquilino con contrato; no crea vivienda"),
    ("Ayudas a la demanda (bono joven, avales)", "incorrecta", f"Traslación mediana a la renta del {n(c('V17-AUD-RA-AYU-TRASLACION-MEDIANA'))} % de la ayuda (de {n(c('V17-AUD-RA-AYU-TRASLACION-MEDIANA', 'min'), 1)} a {n(c('V17-AUD-RA-AYU-TRASLACION-MEDIANA', 'max'))})", "Peor donde la oferta es rígida"),
    ("«Los grandes tenedores controlan el mercado» (base de medidas sobre ellos)", "incorrecta", f"{n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'min'), 1)}-{n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'max'), 1)} % del alquiler habitual privado", "Local (Barcelona)"),
]
tb = "".join(f"<tr><td>{e(a_)}</td><td>{chip(v)}</td><td>{e(b_)}</td><td>{e(d_)}</td></tr>" for a_, v, b_, d_ in MED)
pagina("IV", "IV. Qué funciona · Las medidas",
       "Solo la oferta donde hay presión tiene un mecanismo claro y evidencia internacional; para casi todas las medidas, la evidencia española con diseño es escasa o nula",
       f'<table class="stack"><thead><tr><th>Medida</th><th>Veredicto</th><th>Evidencia y magnitud</th><th>Dónde encaja</th></tr></thead><tbody>{tb}</tbody></table>'
       '<p class="note">Veredictos de la auditoría del proyecto (V17, sin cambios en V18) sobre el enunciado de cada medida tal como se defiende en el debate. «Se sostiene con matices» no es una recomendación; '
       '«incorrecta» o «engañosa» es un juicio sobre la afirmación de eficacia, no sobre quien la propone ni sobre su conveniencia social.</p>',
       F(["mense", "khol2024", "jms2023", "mgm2023", "dmq2019", "kang2010", "oecd_ahd", "ine_censo"],
         "V18-B5-E6, V18-B5-E8, V18-E2-R1, V17-AUD-RA-AYU-TRASLACION-MEDIANA, V17-AUD-OT-PUB-*, B1-H6, V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS",
         "Detalle por fila en el documento final, parte VII."), "medidas")

cel = [("Polos con precio por encima del coste", "Madrid, Barcelona, Gipuzkoa, Bizkaia; Málaga en el límite",
        ["Producir más y antes: suelo ya urbanizado, ejecución del planeamiento y plazos", "Densidad y regeneración donde el suelo en desarrollo no llega (Barcelona, Valencia, Alicante-Elche)", "Transporte que amplíe el mercado de cada polo a su corona"]),
       ("Mercados en torno al coste", f"{int(N_BANDA['medio'])} provincias entre 0,75 y 1,25",
        ["Coste de construir y financiación del promotor deciden si la producción llega", "Productividad y mano de obra del sector", "Seguimiento anual del cociente precio/coste"]),
       ("Mercados con precio por debajo del coste", f"{int(N_BANDA['bajo'])} provincias, con el {n(ATRASO_BANDA['bajo'])} % del atraso",
        ["La producción a precio de mercado no cubre el coste con estos supuestos", "Encajan mejor el parque existente (vacías, rehabilitación), la vivienda protegida y las ayudas a la renta", "Atención a la infravivienda y el hacinamiento, que el cociente no ve"]),
       ("En todo el territorio", "Lo que mueve la meta nacional",
        ["El saldo migratorio y la formación de hogares", "La capacidad del sector: empleo en construcción y productividad", "Evaluar cada medida con un diseño antes de extenderla"])]
mat = "".join(f'<div class="cell c{i}"><h3>{e(t)}</h3><p class="sub">{e(s)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>' for i, (t, s, xs) in enumerate(cel))
pagina("IV", "IV. Qué funciona", "No hay una sola política de vivienda que encaje en todo el país: el instrumento depende de si el precio cubre el coste de producir",
       f'<div class="mat">{mat}</div>',
       F(["bde_ia25", "bde_nunez", "cnmc", "oecd_bbb"], nota="Lectura del proyecto a partir de las páginas anteriores: qué instrumentos son compatibles con los datos en cada tipo de mercado. No es una evaluación de efectos ni una recomendación de partido. "
         "El Banco de España recomienda reformar la regulación del suelo, agilizar el planeamiento, rehabilitar, movilizar vacías y mejorar el transporte metropolitano, con medidas de demanda temporales donde la oferta es inelástica."))

# ================================================================== V. Hasta cuándo
tr = {k: [round(v / 1e3) for v in TRAY[k]] for k in TRAY.columns if k != "a_1_de_enero"}
g = linea("lineas", {"x": TRAY.a_1_de_enero.tolist(), "s": [
    {"k": "Ritmo actual", "v": tr["ritmo_actual_constante"], "c": "var(--g2)"}, {"k": "El doble", "v": tr["x2_constante"], "c": "var(--g1)"},
    {"k": "El triple, subida gradual", "v": tr["x3_rampa"], "c": "var(--nv)", "d": 1}, {"k": "El triple desde 2026", "v": tr["x3_constante"], "c": "var(--cyan)"}],
    "y": {"step": 500, "auto": 1}, "xt": [2026, 2029, 2032, 2035, 2038, 2041], "zero": 1}, 360, "Brecha de vivienda 2026-2041 según la producción")
hog = barras([("2026-2030", c("V19-P1-HOGARES-2026-2030"), "c1"), ("2036-2040", c("V19-P1-HOGARES-2036-2040"), "c1")], 1_100_000, fmt=mil)
pagina("V", "V. Hasta cuándo",
       f"Al ritmo actual la brecha crece hasta unos {mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} millones en 2041; solo el triple de la producción la cierra antes, hacia {int(c('V19-P1-CIERRE-X3'))}",
       f'<div class="two"><div class="ex">{g}<p class="cap">Brecha de vivienda a 1 de enero, miles de viviendas (atraso central; negativa = superávit contable)</p></div>'
       f'<div class="so"><ul><li>La formación de hogares proyectada por el INE cae a menos de la mitad entre quinquenios:</li></ul>{hog}<ul>'
       f'<li>Aun así, el doble de la producción deja unas {mil(c("V19-P1-BRECHA-2041-X2"))} viviendas sin cubrir en 2041.</li>'
       f'<li>En la rejilla de incertidumbre, el triple no cierra antes de 2041 en el {n(c("V19-P1-CIERRE-X3-NO-CIERRA"))} % de las combinaciones, y en el {n(c("V19-P1-CIERRE-X3-RAMPA-NO-CIERRA"))} % si la subida es gradual.</li>'
       f'<li>Producir el triple exige recuperar cerca de un millón de ocupados en construcción o mucha más productividad.</li></ul></div></div>',
       F(["ine_proh", "mivau_fo", "ine_epa"], "V19-P1-BRECHA-2041-*, V19-P1-CIERRE-X3*, V19-P1-HOGARES-*, V17-AUD-OT-OFERTA-EMPLEO-INCREMENTO",
         "Calendario contable de la brecha de stock (calibración, C4); trayectorias en output/v19/p1_trayectorias.csv."), "cuando")

m = MIG[(MIG.fuente == "INE 2026-2075") & (MIG.forma == "constante")].set_index("escenario")
orden = ["Saldo migratorio nulo", "Fecundidad y saldo migratorio bajos", "Saldo migratorio bajo", "Central", "Saldo migratorio alto", "Fecundidad y saldo migratorio altos"]
g = barras([(x, float(m.loc[x, "prod_cierre_2041"]), "c1 h" if x == "Central" else "c1" if x != "Saldo migratorio nulo" else "c3") for x in orden], 300_000, fmt=mil,
           marca=PROD * 3, marca_txt="El triple de la producción actual")
pagina("V", "V. Hasta cuándo",
       f"La meta depende de la migración: cerrar la brecha en 2041 exige de {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'min'))} a {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'max'))} viviendas al año según el escenario del INE",
       lado(g, [f"Con saldo migratorio bajo, el triple cierra la brecha en {int(c('V19-P6-CIERRE-X3-SALDO-BAJO'))}; con saldo alto quedan unas {mil(c('V19-P6-BRECHA-2041-X3-SALDO-ALTO'))} viviendas en 2041.",
                f"Hogares nuevos 2026-2040: de {mill(c('V19-P6-HOGARES-2026-2040-MIGR', 'min'))} a {mill(c('V19-P6-HOGARES-2026-2040-MIGR', 'max'))} millones (central {mill(c('V19-P6-HOGARES-2026-2040-MIGR'))}).",
                "Sin migración la población caería y la brecha se cerraría pronto: es un escenario de referencia, no una previsión.",
                "Las variantes de Eurostat (EUROPOP2023) dan un intervalo parecido."],
            "Producción anual constante que cierra la brecha central a 1-1-2041, por escenario de población del INE"),
       F(["ine_prop", "ine_proh", "eu_pop"], "V19-P6-*; output/v19/p6_escenarios_migratorios.csv", "Hogares escalados por la población de cada escenario (calibración, C4)."))

# ================================================================== Contraste, confianza y fuentes
inst = [
    ("Déficit acumulado reciente", f"{mil(c('L3-DEF-2125', 'min'))}-{mil(c('L3-DEF-2125', 'max'))} (2021-2025; central {mil(c('L3-DEF-2125'))})", "Banco de España: unas 750.000 (2021-2025); Comisión Europea: unas 600.000", "Coherente", "bde_ia25"),
    ("Dónde se concentra la escasez", "Seis áreas: 69 % de la población nueva; cinco provincias, la mitad del déficit", "JRC: casi el 70 % en cinco áreas metropolitanas; FMI: grandes áreas y zonas turísticas", "Coherente", "ec_plan"),
    ("Respuesta de la oferta", "Producción 7 veces menor que en 2006; triplicarla no basta en el 41 % de los casos", "Banco de España: elasticidad a largo plazo en torno a 0,45; oferta «sistemáticamente por debajo de la demanda»", "Coherente", "bde_ia25"),
    ("Suelo", "4,6 millones de viviendas pendientes en el SIU; 1,04 por hogar nuevo en las seis áreas", "Banco de España: unos 7 millones en el planeamiento y 1,1 en las seis áreas; CNMC: 10-15 años de proceso", "Coherente; el proyecto usa la parte pendiente", "cnmc"),
    ("Sobrevaloración", "No se publica medida propia (sin cointegración)", "Banco de España: rango de indicadores con incertidumbre alta", "El proyecto es más prudente", "bde_si"),
    ("Esfuerzo del inquilino", "26,8 % de los inquilinos de mercado en sobrecarga (más del 40 %)", "Banco de España: esfuerzo medio por encima del 25 %; un tercio en sobresfuerzo", "Coherente (umbrales distintos)", "bde_nunez"),
]
tb = "".join(f'<tr><td>{e(a_)}</td><td>{e(b_)}</td><td>{e(c_)} <a href="#r{NUM[k]}">[{NUM[k]}]</a></td><td>{e(d_)}</td></tr>' for a_, b_, c_, d_, k in inst)
pagina("", "Contraste con las instituciones",
       "Las conclusiones coinciden con las del Banco de España, la Comisión Europea y el FMI cuando miden lo mismo; donde difieren, este informe es más prudente",
       f'<table class="stack"><thead><tr><th>Pregunta</th><th>Este informe</th><th>Instituciones</th><th>Lectura</th></tr></thead><tbody>{tb}</tbody></table>',
       F(["bde_ia25", "bde_ia23", "ec", "ec_plan", "imf", "cnmc", "bde_nunez"], "L3-DEF-2125, V19-P5-*, V19-P1-*, V10-ATL-A1",
         "Las cifras de las instituciones se citan como las publican; las del Banco de España de 2024 y de la Comisión de 2025 se tomaron del original o de su resumen, según consta en el anexo de bibliografía del proyecto."), "contraste")

conf = [("La producción no cubre la formación de hogares", "Dos fuentes oficiales; rango por corrección de la EPA", "Alta", "Una revisión de la Estadística Continua de Población o de los certificados de fin de obra"),
        ("No hay un auge del crédito como el de 2007", "Indicadores del Banco de España; serie BCE", "Alta", "Un repunte sostenido del crédito y de los préstamos con LTV alto"),
        ("La demanda se concentra en las grandes áreas", "Padrón, afiliación y Catastro; áreas oficiales", "Alta", "Un cambio en el reparto territorial de la migración"),
        ("La subida es sobre todo común a todo el país", "Varianza con intervalo por bootstrap", "Media-alta", "Series locales más largas o con otro método"),
        ("El suelo en desarrollo escasea en los polos", "SIU con cobertura parcial", "Media", "Localización de los sectores y su ejecución real"),
        ("El precio supera el coste en pocos mercados", "Coste calibrado; valor tasado medio", "Media", "Precios de obra nueva por municipio y costes auditados"),
        ("Año de cierre de la brecha", "Calendario contable; rejilla amplia", "Baja-media", "Migración, reposición y formación de hogares distintas de las del INE"),
        ("Efecto de construir o de cada medida en España", "Ningún diseño propio supera las pruebas", "No medido", "Un diseño con variación exógena (pre-registrado)")]
tb = "".join(f"<tr><td>{e(a_)}</td><td>{e(b_)}</td><td><b>{e(c_)}</b></td><td>{e(d_)}</td></tr>" for a_, b_, c_, d_ in conf)
pagina("", "Confianza y límites",
       "Las cantidades, el crédito y la concentración son sólidos; el precio frente al coste y el calendario son calibraciones; el efecto de cada medida en España no está medido",
       f'<table class="stack"><thead><tr><th>Afirmación</th><th>Base</th><th>Confianza</th><th>Qué la cambiaría</th></tr></thead><tbody>{tb}</tbody></table>',
       F(["repo", "docfinal"], nota="Escala del proyecto: C1 hecho, C2 cota, C3 efecto, C4 exploratorio o calibración. Nada de este informe es C3. Diez provincias están reservadas para una validación posterior y no entran en las cuentas provinciales ni de áreas (Madrid sí, por decisión del autor)."),
       "confianza")

grupos = []
for gtit, items in REFS:
    li = "".join(f'<li id="r{NUM[k]}" value="{NUM[k]}">{e(t)} <a href="{e(u)}">{e(u if len(u) < 90 else u[:87] + "…")}</a></li>' for k, t, u in items)
    grupos.append(f"<h3>{e(gtit)}</h3><ol>{li}</ol>")
mitad = 3
pagina("", "Fuentes", "Fuentes numeradas, ordenadas por autoridad: estadística oficial, bancos centrales, organismos internacionales, instituciones y literatura revisada",
       f'<div class="refs">{"".join(grupos[:mitad])}</div>',
       "Cada número entre corchetes de los pies de página enlaza aquí. Las referencias académicas tienen el DOI comprobado en Crossref y el cuartil de Scimago (en su caso, SJR 2025 como aproximación rotulada).", "fuentes")
pagina("", "Fuentes", "Fuentes (continuación) y método",
       f'<div class="refs">{"".join(grupos[mitad:])}</div>'
       '<div class="three"><div><h3>1. Este informe ejecutivo</h3><p>La respuesta, el hilo conductor y un gráfico por mensaje, con la fuente y el identificador de cada cifra.</p></div>'
       '<div><h3>2. Documento técnico</h3><p>Documento final del proyecto: métodos, réplicas, auditoría de medidas y del discurso público, fe de erratas.</p></div>'
       '<div><h3>3. Anexo y repositorio</h3><p>Cada cifra se reproduce sin red con make desde datos oficiales. Método de esta ampliación: docs/v19/metodologia.md.</p></div></div>',
       "Autor: Borja Romero, economista (firma individual, independiente). Generado por src/v19/informe_ejecutivo.py desde output/v5/cifras_clave.csv, output/v19 y output/v18. Versión preliminar del 5 de diciembre de 2026.",
       "metodo")

nav = [("resumen", "Resumen"), ("encuadre", "Encuadre"), ("historia", "I. Qué ha pasado"), ("porque", "II. Por qué"), ("donde", "III. Dónde"),
       ("funciona", "IV. Qué funciona"), ("debate", "Debate"), ("medidas", "Medidas"), ("cuando", "V. Hasta cuándo"), ("contraste", "Instituciones"),
       ("confianza", "Confianza"), ("fuentes", "Fuentes")]
NAV = "".join(f'<a href="#{a_}">{t}</a>' for a_, t in nav)

CSS = """
/* VOICE: strategy-consultancy executive report, answer first, calm and exact
   IDEA: a printed strategy deck; one governing thought, five questions, a tracker on every page
   PICTURE: each page's exhibit; the issue tree on page 3
   COLOUR and TYPE: navy field, one cyan accent, greys; semantic verdict colours only on chips; IBM Plex Sans
   LAYOUT: stacked landscape pages, action title, exhibit left, so-what right, numbered sources in the footer */
:root{color-scheme:light dark;--navy:#0A2240;--cyan:#0096D6;--g1:#5E6B7A;--g2:#A9B3BF;--g3:light-dark(#E7EBF0,#26313F);
--bg:light-dark(#EEF1F5,#0B111A);--pg:light-dark(#FFFFFF,#121B27);--ink:light-dark(#14202E,#E6EAF0);--mut:light-dark(#5E6B7A,#9AA6B4);--ln:light-dark(#DCE1E8,#2A3646);--nv:light-dark(#0A2240,#8DB3E0);
--inc:light-dark(#A8322A,#E58A80);--eng:light-dark(#9A6A10,#E2B65C);--mat:light-dark(#1F6E8C,#7CC3DE)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "IBM Plex Sans",system-ui,sans-serif;overflow-x:clip}
a{color:inherit}
.cover{background:var(--navy);color:#fff;padding:clamp(40px,7vw,96px) max(5vw,16px) clamp(32px,5vw,64px)}
.cover .in{max-width:1180px;margin:0 auto}
.cover small{font-size:14px;color:#9FC3E8}
.cover h1{font-size:clamp(30px,4.4vw,50px);line-height:1.06;margin:.35em 0 .4em;max-width:26ch;text-wrap:balance;font-weight:600}
.cover p{max-width:66ch;color:#D5E2F0;margin:.3em 0}
.cover .kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:36px;border-top:1px solid #2C4A70;padding-top:20px}
.kpis b{display:block;font-size:clamp(26px,3.2vw,38px);font-weight:600;color:#fff;line-height:1.1}
.kpis span{font-size:14px;color:#B9CCE0}
nav.toc{position:relative;z-index:2;background:var(--pg);border-bottom:1px solid var(--ln)}
nav.toc .scroll{display:flex;gap:2px;max-width:1180px;margin:0 auto;padding:0 max(2vw,8px);overflow-x:auto}
nav.toc a{flex:none;padding:13px 10px;color:var(--ink);text-decoration:none;font-size:14px;border-bottom:3px solid transparent}
nav.toc a:hover,nav.toc a:focus-visible{border-color:var(--cyan);outline:none}
@media(min-width:900px){nav.toc{position:sticky;top:0}}
main{padding:28px max(3vw,10px) 64px}
.pg{max-width:1180px;margin:0 auto 28px;background:var(--pg);border:1px solid var(--ln);padding:clamp(20px,3.4vw,40px) clamp(18px,3.6vw,52px) 20px;scroll-margin-top:64px}
.ph{display:flex;align-items:center;gap:16px;font-size:13px;color:var(--mut);border-bottom:2px solid var(--nv);padding-bottom:8px;margin-bottom:16px}
.ph .sec{color:var(--nv);font-weight:600;flex:none}.ph .num{margin-left:auto;flex:none}
.trk{display:flex;gap:4px;margin:0 0 0 auto;padding:0;list-style:none;overflow:hidden}
.trk li{font-size:12px;padding:2px 8px;border:1px solid var(--ln);color:var(--mut);white-space:nowrap}
.trk li b{font-weight:600}.trk li.on{background:var(--navy);border-color:var(--navy);color:#fff}
:root:not([data-theme=light]) .trk li.on{background:light-dark(var(--navy),#2F5A8F)}
.trk+.num{margin-left:12px}
.pg h2{font-size:clamp(21px,2.3vw,27px);line-height:1.22;margin:0 0 20px;color:var(--nv);font-weight:600;text-wrap:balance;max-width:62ch}
.pg h4{margin:0 0 10px;font-size:14px;font-weight:600;color:var(--mut)}
.pf{margin-top:22px;border-top:1px solid var(--ln);padding-top:10px;font-size:12.5px;color:var(--mut);line-height:1.45}
.pf b{font-weight:600}.pf a{color:var(--nv);text-decoration:none}.pf a:hover{text-decoration:underline}
.two{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:clamp(20px,3vw,44px);align-items:start}
.so{margin:0;padding:0}.so ul{margin:0;padding:0}
.so li,.so>li{list-style:none;padding:0 0 12px 18px;position:relative}
.so li::before{content:"";position:absolute;left:0;top:.62em;width:8px;height:8px;background:var(--cyan)}
.cap{font-size:13px;color:var(--mut);margin:8px 0 0}
.bars{position:relative;display:grid;gap:12px;padding-top:4px}.bars:has(.mk){padding-bottom:26px}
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
.fig{position:relative}.fig>svg{position:absolute;inset:0;width:100%;height:100%}
.scr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;background:var(--navy);color:#fff}
.scr>div{padding:14px 18px;border-left:1px solid #2C4A70}.scr>div:first-child{border-left:0}
.scr span{font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:#7FC6EE;font-weight:600}.scr p{margin:4px 0 0;font-size:14.5px;line-height:1.45;color:#E3ECF5}
.kl{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;margin-top:12px}
.pk{display:block;border:1px solid var(--ln);border-top:4px solid var(--cyan);padding:12px 14px;text-decoration:none;color:inherit}
.pk:hover{border-color:var(--cyan)}
.pk .k{font-size:12.5px;color:var(--mut);font-weight:600}.pk h3{font-size:15.5px;line-height:1.25;margin:4px 0 8px;color:var(--nv)}
.pk ul{margin:0;padding-left:16px;font-size:13.5px}.pk li{margin-bottom:5px}
.tree{display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr);gap:0 26px;align-items:stretch;position:relative}
.raiz{background:var(--navy);color:#fff;padding:18px;font-size:17px;font-weight:600;line-height:1.35;align-self:center}
.ramas{display:grid;gap:8px;border-left:2px solid var(--g2);padding-left:18px}
.rama{display:grid;grid-template-columns:2.2em minmax(0,16em) minmax(0,1fr);gap:12px;align-items:center;border:1px solid var(--ln);padding:8px 12px;text-decoration:none;color:inherit;position:relative}
.rama::before{content:"";position:absolute;left:-20px;top:50%;width:18px;border-top:2px solid var(--g2)}
.rama:hover{border-color:var(--cyan)}
.rama .rn{font-weight:600;color:var(--cyan);font-size:18px}.rama h3{margin:0;font-size:15.5px;color:var(--nv)}
.rama ul{margin:0;padding:0;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:13px;color:var(--mut);list-style:none}
.esc{margin-top:16px;border-top:1px solid var(--ln);padding-top:12px}.esc h3{margin:0 0 6px;font-size:15px;color:var(--nv)}
.esc dl{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px 16px;margin:0;font-size:13.5px}.esc dt{font-weight:600}.esc dd{margin:0 0 4px}
.esc dl{grid-auto-flow:column;grid-template-rows:auto auto}.esc p{margin:8px 0 0;font-size:13.5px;color:var(--mut)}
.rg{display:grid;gap:10px}.rgl{display:flex;gap:16px;font-size:12.5px;color:var(--mut)}.rgl i{display:inline-block;width:12px;height:12px;margin-right:6px;vertical-align:-1px}
.rgl i.d{background:var(--cyan)}.rgl i.m{border-left:3px solid var(--ink);width:3px}.rgl i.x{border-left:3px dashed var(--g1);width:3px}
.rr{display:grid;grid-template-columns:minmax(0,13em) minmax(0,1fr) 5.5em;grid-template-rows:auto auto;gap:2px 12px;align-items:center}
.rr .rn{font-size:14px;grid-row:span 2}.rr b{font-size:15px;font-weight:600;text-align:right}.rr small{grid-column:2/4;font-size:12px;color:var(--mut)}
.rt{position:relative;height:18px;background:var(--g3)}.rt .bar{position:absolute;left:0;top:0;bottom:0;background:var(--cyan)}
.rt .m{position:absolute;top:-4px;bottom:-4px;border-left:3px solid var(--ink)}.rt .x{position:absolute;top:-4px;bottom:-4px;border-left:3px dashed var(--g1)}
.cols{position:relative;display:flex;align-items:flex-end;gap:2px;height:340px;border-bottom:1px solid var(--ink);margin-top:8px;padding-bottom:0}
.col{flex:1;position:relative;height:100%;display:flex;align-items:flex-end}.col i{display:block;width:100%;background:var(--nv)}
.col span{position:absolute;top:100%;left:50%;transform:translateX(-50%);font-size:11.5px;color:var(--mut);padding-top:4px}
.cols{margin-bottom:22px}
.hl{position:absolute;left:0;right:0;border-top:2px dashed var(--cyan);z-index:1}.hl span{position:absolute;right:0;bottom:2px;font-size:12.5px;background:var(--pg);padding:0 4px;color:var(--ink)}
.hl.h2{border-color:var(--g1)}.hl.h2 span{bottom:auto;top:2px}
.cis{display:grid;gap:14px}.ci,.cia{display:grid;grid-template-columns:minmax(0,15em) minmax(0,1fr) 4em;gap:12px;align-items:center;font-size:14px}
.ct{position:relative;height:22px;border-left:1px solid var(--g2);border-right:1px solid var(--g2)}.ct::after{content:"";position:absolute;left:50%;top:0;bottom:0;border-left:1px dashed var(--g2)}
.cib{position:absolute;top:8px;height:6px;background:var(--g2)}.cip{position:absolute;top:4px;width:14px;height:14px;border-radius:50%;background:var(--cyan);transform:translateX(-50%)}
.ci b{font-weight:600;text-align:right}.cia .ct{border:0;height:16px}.cia .ct::after{display:none}.cia em{position:absolute;white-space:nowrap;font-style:normal;font-size:12px;color:var(--mut);transform:translateX(-50%)}
.acc{display:grid;gap:12px}.acl{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:12.5px;color:var(--mut)}.acl i{display:inline-block;width:12px;height:12px;margin-right:6px;vertical-align:-1px}
.acl i.c1,.at i.c1{background:var(--nv)}.acl i.c3,.at i.c3{background:var(--cyan)}.acl i.c2,.at i.c2{background:var(--g2)}
.ar,.aax{display:grid;grid-template-columns:8.5em minmax(0,1fr);gap:12px;align-items:center}
.an{font-size:14px;font-weight:600}.an small{display:block;font-weight:400;font-size:12px;color:var(--mut)}
.at{position:relative;display:flex;height:28px}.at .neg{display:flex;justify-content:flex-end;border-right:1px solid var(--ink)}.at .pos{display:flex}
.at i{display:block;height:100%}.aax .at{height:16px}.aax{margin-bottom:12px}.aax em{position:absolute;font-style:normal;font-size:12px;color:var(--mut);transform:translateX(-50%)}
.hb{display:inline-block;width:14px;height:14px;border-radius:50%;margin-right:8px;vertical-align:-2px;border:2px solid var(--nv)}
.hb.a{background:var(--nv)}.hb.m{background:linear-gradient(90deg,var(--nv) 50%,transparent 50%)}.hb.b{background:transparent}
.vd{display:inline-block;font-size:12.5px;font-weight:600;padding:2px 8px;border:1.5px solid currentColor;white-space:nowrap}
.vd.inc{color:var(--inc)}.vd.eng{color:var(--eng)}.vd.mat{color:var(--mat)}.vd.ok{color:var(--nv)}
.cls{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19em),1fr));gap:12px}
.cl{border:1px solid var(--ln);border-top:4px solid var(--nv);padding:12px 14px}
.ch{display:flex;align-items:center;justify-content:space-between;gap:8px}.ch small{font-size:12px;color:var(--mut)}
.cl h3{margin:8px 0 6px;font-size:16px;color:var(--nv);line-height:1.25}.cl p{margin:0;font-size:14px;line-height:1.45}
.dots{position:relative;display:grid;gap:2px;padding-top:22px;font-size:13px}
.dr{display:grid;grid-template-columns:8.5em minmax(0,1fr) 3em;gap:10px;align-items:center;font-size:13px;height:17px;position:relative;z-index:1}
.dr b{font-weight:500;text-align:right}
.dt{position:relative;height:100%;border-bottom:1px solid var(--g3)}
.dt i{position:absolute;left:var(--x);top:50%;width:10px;height:10px;border-radius:50%;transform:translate(-50%,-50%);background:var(--navy)}
.dt i.hi{background:var(--cyan)}.dt i.lo{background:var(--g2)}
:root:not([data-theme=light]) .dt i.md{background:light-dark(var(--navy),#5D8FCC)}
.dots .band{position:absolute;top:0;bottom:0;left:calc(8.5em + 10px + (100% - 8.5em - 3em - 20px) * .375);width:calc((100% - 8.5em - 3em - 20px) * .25);background:var(--g3)}
.axl{position:absolute;top:0;font-size:12px;color:var(--mut);transform:translateX(-50%);left:calc(8.5em + 10px + (100% - 8.5em - 3em - 20px) * var(--p))}
.stk{display:flex;height:64px;margin-top:8px}.stk i{display:flex;align-items:center;justify-content:center;color:#fff;font-style:normal;font-weight:600;font-size:16px}
.stk .hi,.lg .hi::before{background:var(--cyan)}.stk .md,.lg .md::before{background:var(--navy)}.stk .lo,.lg .lo::before{background:#7E8A98}
.lg{display:grid;gap:6px;margin-top:14px;font-size:14px}.lg span::before{content:"";display:inline-block;width:12px;height:12px;margin-right:8px;vertical-align:-1px}
.mat{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.cell{border:1px solid var(--ln);padding:16px 18px}.cell h3{margin:0;font-size:18px;color:var(--nv)}
.cell .sub{margin:2px 0 10px;font-size:14px;color:var(--mut)}.cell ul{margin:0;padding-left:18px}.cell li{margin-bottom:6px}
.cell.c0{border-top:5px solid var(--cyan)}.cell.c1{border-top:5px solid var(--navy)}.cell.c2{border-top:5px solid #7E8A98}.cell.c3{border-top:5px solid var(--g2)}
table{width:100%;border-collapse:collapse;font-size:14.5px}th,td{text-align:left;padding:9px 10px;border-bottom:1px solid var(--ln);vertical-align:top}
th{border-bottom:2px solid var(--nv);color:var(--nv);font-weight:600}
td a{color:var(--nv)}
.note{font-size:13.5px;color:var(--mut);margin-top:14px}
.refs{columns:2;column-gap:32px;font-size:12.5px;line-height:1.4}.refs h3{font-size:13.5px;color:var(--nv);margin:0 0 4px;break-after:avoid}
.refs ol{margin:0 0 12px;padding-left:2.2em}.refs li{margin-bottom:4px;break-inside:avoid}.refs a{color:var(--nv);word-break:break-all}
.refs li:target{background:light-dark(#FFF4CC,#3A3520)}
.three{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:10px}.three>div{border-top:4px solid var(--cyan);padding-top:10px}
.three h3{margin:0 0 6px;font-size:16px;color:var(--nv)}.three p{margin:0;font-size:14px}
html{scroll-padding-top:64px}
@media(max-width:1100px){.trk{display:none}.kl{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:900px){.two,.tree{grid-template-columns:minmax(0,1fr)}.ramas{border-left:0;padding-left:0;margin-top:10px}.rama::before{display:none}
.rama{grid-template-columns:2em minmax(0,1fr)}.rama ul{grid-column:2}.kl{grid-template-columns:repeat(2,minmax(0,1fr))}.scr{grid-template-columns:minmax(0,1fr)}.scr>div{border-left:0;border-top:1px solid #2C4A70}
.esc dl{grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:row}.refs{columns:1}}
@media(max-width:600px){.kl,.mat,.three,.cover .kpis{grid-template-columns:minmax(0,1fr)}.br{grid-template-columns:minmax(0,1fr)}.bl{font-size:13px}
.mk{left:0;width:100%}.dr{grid-template-columns:7em minmax(0,1fr) 2.6em}
.dots .band{left:calc(7em + 10px + (100% - 7em - 2.6em - 20px) * .375);width:calc((100% - 7em - 2.6em - 20px) * .25)}
.axl{left:calc(7em + 10px + (100% - 7em - 2.6em - 20px) * var(--p))}
.rr{grid-template-columns:minmax(0,1fr) 5em}.rr .rn{grid-row:auto;grid-column:1/3}.rr small{grid-column:1/3}
.ci,.cia{grid-template-columns:minmax(0,1fr) 3.6em}.ci>span:first-child{grid-column:1/3}.cia>span:first-child{display:none}.cia .ct{grid-column:1}
.ar,.aax{grid-template-columns:minmax(0,1fr)}.aax>span:first-child{display:none}.esc dl{grid-template-columns:minmax(0,1fr)}
table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--ln)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7.5em;text-align:start;white-space:normal}
.stack td::before{content:attr(data-l);float:inline-start;width:7em;margin-inline-start:-7.5em;color:var(--mut)}.cols{height:260px}.hl span{font-size:11px;max-width:70%;text-align:right}}
@page{size:297mm 210mm;margin:0}
@media print{:root{color-scheme:light}body{background:#fff;font-size:15px;-webkit-print-color-adjust:exact;print-color-adjust:exact}nav.toc{display:none}main{padding:0}
.cover{height:210mm;padding:28mm 18mm 0;break-after:page}.cover h1{font-size:50px}.cover p{font-size:17px}.kpis b{font-size:42px!important}.kpis span{font-size:15px}
.pg{width:297mm;height:210mm;max-width:none;margin:0;border:0;padding:10mm 14mm 7mm;break-after:page;break-inside:avoid;overflow:hidden;display:flex;flex-direction:column}
.pg:last-child{break-after:auto}.trk{display:flex!important}.two{grid-template-columns:minmax(0,1.45fr) minmax(0,1fr)!important}.tree{grid-template-columns:minmax(0,15em) minmax(0,1fr)!important}
.ramas{border-left:2px solid var(--g2)!important;padding-left:18px!important;margin-top:0!important}.rama{grid-template-columns:2.2em minmax(0,16em) minmax(0,1fr)!important}.rama ul{grid-column:auto!important}.rama::before{display:block!important}
.kl{grid-template-columns:repeat(5,minmax(0,1fr))!important}.scr{grid-template-columns:repeat(3,minmax(0,1fr))!important}.scr>div{border-top:0!important;border-left:1px solid #2C4A70!important}.scr>div:first-child{border-left:0!important}
.esc dl{grid-template-columns:repeat(4,minmax(0,1fr))!important;grid-auto-flow:column!important}.refs{columns:2!important}
.mat{grid-template-columns:repeat(2,minmax(0,1fr))!important}.three{grid-template-columns:repeat(3,minmax(0,1fr))!important}.cover .kpis{grid-template-columns:repeat(4,minmax(0,1fr))!important}
.br{grid-template-columns:minmax(0,13em) minmax(0,1fr)!important}.mk{left:calc(13em + 12px)!important;width:calc(100% - 13em - 12px)!important}
.dr{grid-template-columns:8.5em minmax(0,1fr) 3em!important}.dots .band{left:calc(8.5em + 10px + (100% - 8.5em - 3em - 20px) * .375)!important;width:calc((100% - 8.5em - 3em - 20px) * .25)!important}.axl{left:calc(8.5em + 10px + (100% - 8.5em - 3em - 20px) * var(--p))!important}
.stack thead{display:table-header-group!important}.stack tr{display:table-row!important}.stack td{display:table-cell!important;padding:5px 9px!important;border-bottom:1px solid var(--ln)!important}.stack td::before{content:none!important}
.pg h2{font-size:24px;margin-bottom:14px}.pf{margin-top:auto;font-size:10.5px;padding-top:6px}.ph{font-size:12px;margin-bottom:10px}
.so li{padding-bottom:8px;font-size:14.5px}.bars{gap:9px}.bt{height:28px}.bl,.bt b{font-size:14px}
.dots{padding-top:14px;font-size:10.5px}.dr{height:10.4px;font-size:10.5px}.dt i{width:9px;height:9px}
.pk h3{font-size:15px}.pk ul{font-size:13px}.scr p{font-size:13.5px}.cell h3{font-size:18px}.cell li{font-size:15px}.cell .sub{font-size:14px}table{font-size:13.5px}th,td{padding:5px 9px}
.cl h3{font-size:15px}.cl p{font-size:13px}.cls{gap:9px}.cl{padding:9px 12px}.refs{font-size:10.5px}.refs li{margin-bottom:2px}.cols{height:300px}}
"""

JS = """<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>"""

JS_LINEAS = """<script>{
const G=__DATOS__;
const f=v=>{const a=Math.abs(v).toFixed(0).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.');return (v<0?'−':'')+a};
for(const [id,D] of Object.entries(G)){const s=document.getElementById(id);if(!s)continue;
const draw=()=>{const W=s.clientWidth,H=s.clientHeight;if(!W)return;const narrow=W<520;
const m={l:narrow?44:54,r:narrow?12:(D.s.length>1?150:20),t:14,b:30};
const A=D.x,x0=A[0],x1=A[A.length-1];const all=D.s.flatMap(z=>z.v).filter(v=>v!==null);const st=D.y.step;
const lo=D.y.auto?Math.min(0,Math.floor(Math.min(...all)/st)*st):D.y.min,hi=D.y.auto?Math.ceil(Math.max(...all)/st)*st:D.y.max;
const X=a=>m.l+(a-x0)/(x1-x0)*(W-m.l-m.r),Y=v=>m.t+(hi-v)/(hi-lo)*(H-m.t-m.b);const suf=D.y.suf||'';
let g='';for(let v=lo;v<=hi+1e-9;v+=st){const z=(v===0&&D.zero);g+=`<line x1="${m.l}" x2="${W-m.r}" y1="${Y(v)}" y2="${Y(v)}" stroke="${z?'var(--ink)':'var(--g3)'}" stroke-width="${z?1.5:1}"/><text x="${m.l-8}" y="${Y(v)+4}" text-anchor="end" font-size="12" fill="var(--mut)">${f(v)}${suf}</text>`}
const xt=narrow?D.xt.filter((a,i)=>i%2===0||a===D.xt[D.xt.length-1]):D.xt;
for(const a of xt){g+=`<text x="${X(a)}" y="${H-8}" text-anchor="${a===xt[xt.length-1]&&a>=x1-0.5?'end':a<=x0?'start':'middle'}" font-size="12" fill="var(--mut)">${a}</text>`}
(D.marks||[]).forEach((k,i)=>{g+=`<line x1="${X(k.x)}" x2="${X(k.x)}" y1="${m.t}" y2="${H-m.b}" stroke="var(--g1)" stroke-dasharray="3 4"/><text x="${X(k.x)+5}" y="${m.t+12+i*16}" font-size="12" fill="var(--mut)">${k.t}</text>`});
let ys=[];for(const z of D.s){let p='',pen=false;z.v.forEach((v,i)=>{if(v===null){pen=false;return}p+=`${pen?'L':'M'}${X(A[i]).toFixed(1)},${Y(v).toFixed(1)}`;pen=true});
g+=`<path d="${p}" fill="none" stroke="${z.c}" stroke-width="${z.w||3}" ${z.d===1?'stroke-dasharray="7 5"':z.d===2?'stroke-dasharray="2 4"':''} stroke-linejoin="round"/>`;
let li=z.v.length-1;while(li>0&&z.v[li]===null)li--;ys.push([Y(z.v[li]),z,z.v[li]])}
const lab=D.s.length>1;
if(!narrow&&lab){ys.sort((a,b)=>a[0]-b[0]);let last=-99;for(const [y,z,v] of ys){const yy=Math.max(y,last+30);last=yy;g+=`<text x="${W-m.r+8}" y="${yy+4}" font-size="13" fill="var(--ink)"><tspan font-weight="600">${f(v)}${suf}</tspan><tspan x="${W-m.r+8}" dy="15" fill="var(--mut)">${z.k}</tspan></text>`}}
s.innerHTML=`<svg viewBox="0 0 ${W} ${H}" aria-hidden="true">${g}</svg>`+(narrow&&lab?`<div style="position:absolute;left:0;right:0;top:100%;margin-top:6px;font-size:13px">${D.s.map(z=>{let li=z.v.length-1;while(li>0&&z.v[li]===null)li--;return `<div><span style="display:inline-block;width:14px;height:3px;background:${z.c};vertical-align:middle;margin-right:6px"></span>${z.k}: ${f(z.v[li])}${suf}</div>`}).join('')}</div>`:'');
s.style.marginBottom=narrow&&lab?(D.s.length*20+14)+'px':'0'};
new ResizeObserver(draw).observe(s);draw();}
}</script>"""


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    kp = [(f"{n(c('V19-P7-HOGARES-POR-VIVIENDA-2021-2025'), 1)}", "hogares nuevos por cada vivienda terminada (2021-2025)"),
          (f"{n(c('V19-P5-CUOTA-POB-6AREAS'))} %", "de la población nueva, en seis áreas urbanas"),
          (f"{n(c('V17-B5-CREDITO-PIB'))} %", f"del PIB en crédito para vivienda (máximo: {n(c('V19-P7-CREDITO-PIB-PICO'))} %)"),
          (f"×{n(c('V19-P1-PROD-CIERRE-2041') / PROD, 1)}", "la producción actual, para cerrar la brecha en 2041")]
    kpis = "".join(f"<div><b>{e(v)}</b><span>{e(t)}</span></div>" for v, t in kp)
    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vivienda en España: informe ejecutivo</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>{JS}</head><body>
<header class="cover"><div class="in"><small>Informe ejecutivo · Vivienda en España · diciembre de 2026</small>
<h1>Faltan viviendas donde se concentra el empleo. Construir lo resuelve donde el precio cubre el coste, y solo si la producción casi se triplica</h1>
<p>Qué ha pasado, por qué, dónde, qué funciona y hasta cuándo: cinco preguntas, una respuesta, y el debate público contrastado con los datos.</p>
<p>Borja Romero, economista. Versión preliminar. Cada cifra lleva su fuente con enlace y su identificador en el repositorio del proyecto.</p>
<div class="kpis">{kpis}</div></div></header>
<nav class="toc" aria-label="Secciones"><div class="scroll">{NAV}</div></nav>
<main>{"".join(P)}</main>
{JS_LINEAS.replace("__DATOS__", json.dumps(GRAF, ensure_ascii=False))}
</body></html>
"""
    (OUT / "index.html").write_text(doc, encoding="utf-8")
    print(f"informe ejecutivo: {len(P)} páginas -> {(OUT / 'index.html').relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
