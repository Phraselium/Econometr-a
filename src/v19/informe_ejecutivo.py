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
        ("ine_prop", "INE (2026). Proyecciones de Población 2026-2075: escenarios de sensibilidad (tabla 36652) y flujos de inmigración y emigración proyectados (tablas 36776 y 36777).", "https://www.ine.es/jaxiT3/Tabla.htm?t=36776"),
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
        ("eu_silc", "Eurostat. Condiciones de vida y demografía: tenencia (ilc_lvho02), hacinamiento (ilc_lvho05a), sobrecarga (ilc_lvho07a), emancipación (yth_demo_030), población (demo_gind), permisos (sts_cobp_a) e IPCA de alquiler.",
         "https://ec.europa.eu/eurostat/databrowser/view/ilc_lvho07a/default/table"),
        ("eu_k32", "Eurostat. Empleo por región NUTS 2 (lfst_r_lfe2emp), PIB regional en paridad de poder de compra (nama_10r_2gdp), empleo en servicios intensivos en conocimiento (htec_emp_reg2), índice de precios de vivienda anual (prc_hpi_a) y migración neta (demo_gind); descarga de 6-12-2026.",
         "https://ec.europa.eu/eurostat/databrowser/view/lfst_r_lfe2emp/default/table"),
        ("ine_em", "INE. Estadística de Migraciones (2008-2020; tabla 24309) y Estadística de Migraciones y Cambios de Residencia (2021-; tabla 69758): saldo migratorio con el extranjero.",
         "https://www.ine.es/jaxiT3/Tabla.htm?t=69758"),
        ("serpavi", "MIVAU. Sistema Estatal de Referencia del Precio del Alquiler de Vivienda (SERPAVI): alquiler mediano por sección censal a partir de las declaraciones del IRPF.",
         "https://www.mivau.gob.es/vivienda/alquila-bien-es-tu-derecho/serpavi"),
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
        ("bde_ief26", "Banco de España (2026). Informe de Estabilidad Financiera, otoño de 2026, cap. 1 (mercado inmobiliario y criterios de concesión).",
         "https://www.bde.es/f/webbe/Secciones/Publicaciones/InformesBoletinesRevistas/InformesEstabilidadFinancera/26/IEF_2026_2_Cap1.pdf"),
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
        ("dp26", "Defensor del Pueblo (2026). La efectividad del derecho a una vivienda digna y adecuada. Un problema social crítico (informe monográfico, 3-11-2026; 35 recomendaciones).",
         "https://www.defensordelpueblo.es/wp-content/uploads/2026/11/Informe_Derecho_Vivienda.pdf"),
        ("miteco_pa", "MITECO (2018). Perfil Ambiental de España 2017, capítulo de suelo.",
         "https://www.miteco.gob.es/es/calidad-y-evaluacion-ambiental/publicaciones/02_05_suelo_pae2017_tcm30-498085.pdf"),
    ]),
    ("E. Literatura revisada por pares (DOI comprobado en Crossref; cuartil SJR)", [
        ("gg2018", "Glaeser, E. y Gyourko, J. (2018). The Economic Implications of Housing Supply. Journal of Economic Perspectives 32(1), 3-30. Q1.", "https://doi.org/10.1257/jep.32.1.3"),
        ("saiz2010", "Saiz, A. (2010). The Geographic Determinants of Housing Supply. Quarterly Journal of Economics 125(3), 1253-1296. Q1.", "https://doi.org/10.1162/qjec.2010.125.3.1253"),
        ("drp2017", "De la Roca, J. y Puga, D. (2017). Learning by Working in Big Cities. Review of Economic Studies 84(1), 106-142. Q1 (aproximación SJR 2025); DOI NO VERIFICADO en Crossref desde la nube.",
         "https://doi.org/10.1093/restud/rdw031"),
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
        ("pg2026", "Pérez García, L. (2026). Effectiveness of Rent Controls: Evidence from Spain. arXiv 2602.08631 (sin revisión por pares).", "https://arxiv.org/abs/2602.08631"),
        ("imf_wp26", "Nguyen, H., Arulrajhan, A., Pizzinelli, C. y Shibata, I. (2026). The Impact of House Prices on Internal Migration: Case of Spain. FMI, Working Paper 2026/065.",
         "https://ideas.repec.org/p/imf/imfwpa/2026-065.html"),
        ("fedea_str", "Hidalgo, A. y Velázquez, F. J. (2026). The economic impacts of short-term rentals and regulations: A literature review. Fedea, Documento de Trabajo 2026/02.",
         "https://documentos.fedea.net/documento/dt2026-02/texto"),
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
    "eu_hpi": "Eurostat, House Price Index", "eu_silc": "Eurostat, condiciones de vida y demografía", "eu_pop": "Eurostat, EUROPOP2023", "bde_si": "Banco de España, indicadores del mercado de la vivienda",
    "bde_ia25": "Banco de España, Informe Anual 2025", "bde_ia23": "Banco de España, Informe Anual 2023", "bde_nunez": "Núñez (Banco de España, 2026)",
    "bde_do": "Khametshin et al. (Banco de España, 2024)", "ecb_bsi": "BCE, BSI", "imf": "FMI (2026)", "oecd_bbb": "OCDE, Brick by Brick (2023)",
    "oecd_ahd": "OCDE, Affordable Housing Database", "ec": "Comisión Europea, Semestre Europeo", "ec_plan": "Comisión Europea y JRC (2025)", "cnmc": "CNMC (2026)",
    "miteco_pa": "MITECO (2018)", "gg2018": "Glaeser y Gyourko (2018)", "saiz2010": "Saiz (2010)", "hm2019": "Hsieh y Moretti (2019)", "mense": "Mense (2025)",
    "hv2016": "Hilber y Vermeulen (2016)", "sj2013": "Sánchez y Johansson (2013)", "go2013": "González y Ortega (2013)", "saiz2007": "Saiz (2007)",
    "glo2020": "Garcia-López et al. (2020)", "br2018": "Badarinza y Ramadorai (2018)", "dmq2019": "Diamond, McQuade y Qian (2019)",
    "jms2023": "Jofre-Monseny et al. (2023)", "khol2024": "Kholodilin (2024)", "kang2010": "Kangasharju (2010)", "gg2017": "Glaeser y Gyourko (2017)",
    "mgm2023": "Monràs y García-Montalvo (2023)", "pg2026": "Pérez García (2026)", "imf_wp26": "Nguyen et al. (FMI, 2026)",
    "fedea_str": "Hidalgo y Velázquez (Fedea, 2026)", "eu_k32": "Eurostat, regiones NUTS 2", "ine_em": "INE, Estadísticas de Migraciones",
    "serpavi": "MIVAU, SERPAVI", "drp2017": "De la Roca y Puga (2017)", "bde_ief26": "Banco de España, IEF otoño 2026", "dp26": "Defensor del Pueblo (2026)", "repo": "repositorio del proyecto", "docfinal": "documento final 2.0",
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
HOG_ANUAL = c("V19-P8-HOGARES-CAMBIO-2021-2026") / 5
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


# ================================================================== K32: mapas y piezas para lectores no economistas
MAPAS = V19 / "mapas"


def mapa(nombre: str) -> str:
    return (MAPAS / f"{nombre}.svg.html").read_text(encoding="utf-8")


def abajo(grafico, puntos, cap=""):
    """Gráfico a todo el ancho y, debajo, de una a tres ideas cortas en columnas."""
    li = "".join(f"<li>{p}</li>" for p in puntos)
    cp = f'<p class="cap">{cap}</p>' if cap else ""
    return f'<div class="full">{grafico}{cp}</div><ul class="row3">{li}</ul>'


def pct_real(lp: float) -> float:
    """Puntos de logaritmo × 100 (V8) a variación porcentual: 100 × (e^(lp/100) − 1)."""
    return 100 * (2.718281828459045 ** (lp / 100) - 1)


def signo(v: float, d: int = 0) -> str:
    return ("+" if v > 0 else "") + n(v, d)


# ================================================================== 1 bis. Lo que cuesta entrar (página humana)
HUM = [
    (f"{n(c('V10-ATL-A11'), 1)} %", "de las personas de 30 a 34 años vive con al menos uno de sus padres", f"{n(c('V10-ATL-A10'), 1)} % en 2018", "INE, ECV"),
    (f"{n(c('CA-EU-emancipacion-nivel'), 1)} años", "edad media a la que se sale de casa de los padres", f"mediana de la UE: {n(c('CA-EU-emancipacion-nivel', 'min'), 1)}", "Eurostat"),
    (f"{n(c('V10-ATL-D1'))} %", "del sueldo neto de una persona cuesta alquilar un piso de 80 m² (provincia mediana)", f"de {n(c('V10-ATL-D1', 'min'))} a {n(c('V10-ATL-D1', 'max'))} % según la provincia", "MIVAU, SERPAVI; INE"),
    (f"{n(c('V10-ATL-A1'), 1)} %", "de los inquilinos que pagan precio de mercado dedica más del 40 % de sus ingresos a la vivienda", "uno de cada cuatro", "INE, ECV"),
    (f"+{n(c('A23-A10'))} %", "subió el alquiler de los contratos nuevos en la Comunitat Valenciana entre 2021 y 2024", f"todos los contratos: +{n(c('V19-P7-IPC-ALQ-2021-2024'), 1)} %", "INE, IPVA; GVA"),
    (f"{n(c('V17-B5-PRECIO-RENTA'), 1)} años", "de ingresos brutos de un hogar cuesta comprar una vivienda media", f"media histórica: {n(c('V17-B5-PRECIO-RENTA', 'min'), 1)}", "Banco de España"),
]
hum = "".join(f'<div class="hu"><b>{e(v)}</b><p>{e(t)}</p><small>{e(x)} · {e(f_)}</small></div>' for v, t, x, f_ in HUM)
pagina("", "Lo que cuesta entrar",
       "Tener 30 años en 2026: casi uno de cada tres sigue en casa de sus padres",
       f'<div class="hus">{hum}</div><p class="hux">Quien ya tiene casa apenas nota el problema: lo que se ha disparado es <b>entrar</b>, sobre todo de alquiler. '
       f'Frente a 2008, entre {mil(c("latente_convivencia", "min"))} y {mil(c("latente_convivencia", "max"))} hogares de jóvenes no se han formado porque siguen viviendo con sus padres.</p>',
       F(["ine_ecv", "eu_silc", "bde_si", "ine_ipv"], "V10-ATL-A10, V10-ATL-A11, CA-EU-emancipacion-nivel, V10-ATL-D1, V10-ATL-A1, A23-A10, V19-P7-IPC-ALQ-2021-2024, V17-B5-PRECIO-RENTA, latente_convivencia",
         "Cifras nacionales o provinciales; la de 80 m² compara el alquiler de los pisos ya alquilados con la renta neta por persona (descriptiva)."), "entrar")

# ================================================================== 2. Resumen ejecutivo
MENSAJES = [
    ("I", "Qué ha pasado", "Precios en máximos, pero no es 2007",
     f"{n(c('V17-B5-CREDITO-PIB'))} %", f"del PIB en préstamos para vivienda (en 2010: {n(c('V19-P7-CREDITO-PIB-PICO'))} %)",
     "Esta vez no hay una burbuja de préstamos", "historia"),
    ("II", "Por qué", "Se forman tres hogares por cada casa que se termina",
     f"{mil(HOG_ANUAL)}", f"hogares nuevos al año; viviendas terminadas: {mil(PROD)}",
     "La población crece por la llegada de personas de fuera y porque vivimos más", "porque"),
    ("III", "Dónde", "Faltan casas donde está el trabajo",
     f"{n(c('V19-P5-CUOTA-POB-6AREAS'))} %", f"de la población nueva vive en seis grandes ciudades, que solo hicieron el {n(c('V19-P5-CUOTA-VIV-6AREAS'))} % de las casas nuevas",
     "El empleo se concentra en las ciudades, como en toda Europa", "donde"),
    ("IV", "Qué funciona", "Construir funciona donde el precio paga el coste",
     f"{int(N_BANDA['alto'])} de {N_PROV}", "provincias donde vender una casa nueva paga con holgura lo que cuesta hacerla",
     "Topes y ayudas alivian a quien los recibe, pero no crean casas", "funciona"),
    ("V", "Hasta cuándo", "Hay que casi triplicar la construcción",
     f"{int(c('V19-P1-CIERRE-X3'))}", "año en que se cerraría el hueco si se construyera el triple desde ya",
     f"Al ritmo actual, faltarán {mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} millones de viviendas en 2041", "cuando"),
]
caj = "".join(f'<a class="pk" href="#{a_}"><span class="k">{r}. {e(k)}</span><h3>{e(t)}</h3><p class="big">{e(v)}</p><p class="bl2">{e(lb)}</p><p class="bx">{e(x)}</p></a>'
              for r, k, t, v, lb, x, a_ in MENSAJES)
pagina("", "Resumen en una página",
       "Faltan viviendas donde está el trabajo, y no hay un culpable único ni una solución única",
       f'<p class="lead">Cada año se forman en España unos {mil(HOG_ANUAL)} hogares nuevos y se terminan unas {mil(PROD)} viviendas. La diferencia se acumula en las grandes ciudades, '
       'donde se crea el empleo. Ni los préstamos, ni los pisos turísticos, ni los fondos, ni la inmigración por sí sola explican la subida. Lo que la frena es construir más donde hace falta, '
       'y donde construir no compensa, usar las casas que ya existen y la vivienda pública.</p><div class="kl">' + caj + '</div>',
       F(["mivau_vt", "ine_ecp", "mivau_fo", "bde_si", "mivau_au", "ine_epa"],
         "V17-B5-CREDITO-PIB, V19-P7-CREDITO-PIB-PICO, V17-D3-PROD-ACTUAL, V19-P8-HOGARES-CAMBIO-2021-2026, V19-P5-CUOTA-*, V19-P1-*",
         "Todas las cifras son datos oficiales, rangos o cuentas con supuestos explícitos: muestran relaciones, no efectos medidos con un experimento."), "resumen")

# ================================================================== 3. Cómo leer este informe
GLOS = [
    ("Hogar", "Las personas que viven en una misma vivienda. Un hogar nuevo necesita una vivienda más, sea de quien sea."),
    ("Viviendas terminadas", "Las que acaban de construirse en el año (certificado de fin de obra)."),
    ("Descontada la inflación («real»)", "La subida del precio por encima de la de los demás precios. Si la casa sube un 5 % y todo sube un 3 %, la subida real es de un 2 %."),
    ("Llegadas netas desde el extranjero", "Personas que vienen a vivir a España menos las que se van. También se llama saldo migratorio."),
    ("Precio frente a coste", "Cuántas veces paga el precio de venta lo que cuesta construir (obra, suelo y beneficio normal). Por debajo de 1, construir para vender no compensa."),
    ("Provincia reservada (rayada en los mapas)", "Diez provincias se guardaron sin mirar para comprobar después los modelos del proyecto. Madrid se abrió en diciembre de 2026."),
]
glos = "".join(f"<div><dt>{e(a_)}</dt><dd>{e(b_)}</dd></div>" for a_, b_ in GLOS)
ESC = [("Dato", "Cifra oficial; cuando hay dos fuentes, coinciden."), ("Rango", "Dos extremos con supuestos explícitos: la verdad está entre ellos."),
       ("Cuenta", "Cálculo con supuestos de otras fuentes o de estudios publicados."), ("Efecto medido", "Lo que causa una medida, medido con un diseño que supera pruebas. Ninguna cifra de este informe lo es.")]
esc = "".join(f"<li><b>{e(a_)}.</b> {e(b_)}</li>" for a_, b_ in ESC)
pagina("", "Cómo leer este informe",
       "Cinco preguntas en orden: qué ha pasado, por qué, dónde, qué funciona y hasta cuándo. Cada página tiene una idea, un gráfico y sus fuentes",
       f'<div class="glos"><dl>{glos}</dl><div class="esc2"><h3>Qué tipo de cifra es cada una</h3><ul>{esc}</ul>'
       '<p>Los números pequeños entre corchetes remiten a las fuentes, con su enlace, al final. El código que acompaña a cada cifra (por ejemplo, V19-P5-CUOTA-POB-6AREAS) permite rehacerla en el repositorio del proyecto.</p>'
       '<p>El informe juzga afirmaciones y medidas, nunca a quien las dice. Las páginas de econometría son un anexo: el resto se lee sin ellas.</p></div></div>',
       F(["repo", "docfinal"]), "encuadre")

# ================================================================== I. Qué ha pasado
x1, y1 = serie(T7, "p_tasado", "1995T1", 0)
_, y2 = serie(T7, "vt_real", "1995T1", 0)
g = linea("precio", {"x": x1, "s": [{"k": "En euros de cada año", "v": y1, "c": "var(--cyan)"}, {"k": "Sin inflación", "v": y2, "c": "var(--nv)"}],
                     "y": {"min": 0, "max": 3000, "step": 500}, "xt": [1995, 2000, 2005, 2008, 2013, 2019, 2026],
                     "marks": [{"x": 2008.0, "t": "Máximo 2008"}, {"x": 2014.5, "t": "Mínimo 2014"}]}, 400, "Valor tasado de la vivienda libre, 1995-2026, nominal y real")
pagina("I", "I. Qué ha pasado",
       f"La vivienda cuesta más euros que nunca, pero descontada la inflación sigue un {n(-c('V19-P7-VT-REAL-FRENTE-2008'))} % por debajo de 2008",
       lado(g, [f"{n(c('V19-P7-VT-NOMINAL'))} euros por metro cuadrado en 2026: un {n(c('V19-P7-VT-NOMINAL-DESDE-MINIMO'))} % más que en 2014.",
                f"Desde 2015 ha subido entre un {n(c('A23-P2'), 1)} % (tasación) y un {n(c('V19-P7-HPI-ES-DESDE-2015'))} % (precio de venta). Descontada la inflación, un {n(c('CA-EU-hpi_real-crecimiento'), 1)} %."],
            "Valor tasado de la vivienda libre, euros por m², cada trimestre. «Sin inflación»: en euros de 2025"),
       F(["mivau_vt", "ine_cnt", "eu_hpi"], "V19-P7-VT-NOMINAL, V19-P7-VT-REAL-FRENTE-2008, V19-P7-VT-NOMINAL-DESDE-MINIMO, V19-P7-HPI-ES-DESDE-2015, CA-EU-hpi_real-crecimiento, A23-P2",
         "Real: deflactado con el deflactor del PIB. Ministerio, Notariado y Registradores coinciden en la tasación."), "historia")

alq = barras([("Contratos nuevos, Comunitat Valenciana", c("A23-A10"), "c3"), ("Contratos nuevos, Cataluña", c("A23-A9"), "c3"),
              ("Todos los alquileres (IPC)", c("V19-P7-IPC-ALQ-2021-2024"), "c2")], 35, fmt=lambda v: n(v, 1) + " %")
pagina("I", "I. Qué ha pasado",
       "Quien firma un alquiler hoy paga subidas de tres a cinco veces las de quien ya vivía de alquiler",
       lado(f"<h4>Subida del alquiler entre 2021 y 2024</h4>{alq}",
            [f"El {n(c('V10-ATL-A1'), 1)} % de los inquilinos a precio de mercado dedica más del 40 % de sus ingresos a la vivienda.",
             "La cuota de una hipoteca nueva, en cambio, está en su media histórica: el problema es entrar."],
            "Variación de la renta, %. Contratos nuevos: IPVA del INE y fianzas de la Generalitat Valenciana; Incasòl en Cataluña"),
       F(["bde_si", "ine_ecv", "ine_ipv", "bde_nunez"], "V10-ATL-A1, A23-A10, A23-A9, V19-P7-IPC-ALQ-2021-2024, V17-B5-ESFUERZO-TEORICO"))

x3, y3 = serie(T7, "credito_pib", "2003T4", 1)
g = linea("credito", {"x": x3, "s": [{"k": "Préstamos para vivienda / PIB", "v": y3, "c": "var(--nv)"}], "y": {"min": 0, "max": 70, "step": 10, "suf": " %"},
                      "xt": [2004, 2008, 2012, 2016, 2020, 2026], "marks": [{"x": 2010.25, "t": f"Máximo {n(c('V19-P7-CREDITO-PIB-PICO'))} %"}]}, 400,
          "Saldo del crédito para vivienda sobre el PIB, 2003-2026")
pagina("I", "I. Qué ha pasado",
       "No es una burbuja de préstamos como la de 2007: el dinero prestado para comprar casas ha bajado a la mitad respecto a lo que produce el país",
       lado(g, [f"Los préstamos para vivienda crecen un {n(c('V17-B5-CREDITO-TASA'), 1)} % al año; en 2005-2007 crecían más del 20 %.",
                f"Al menos un {n(c('V17-B5-SIN-HIPOTECA-MIN'))} % de las compras de 2025 se pagó sin hipoteca: compra quien ya tiene ahorro o patrimonio."],
            "Préstamos a hogares para vivienda sobre el PIB, %"),
       F(["ecb_bsi", "ine_cnt", "bde_si", "bde_ief26"], "V19-P7-CREDITO-PIB-PICO, V17-B5-CREDITO-PIB, V17-B5-CREDITO-TASA, V17-B5-SIN-HIPOTECA-MIN",
         "El Banco de España (otoño de 2026) llega a la misma lectura: precios altos frente a la renta, pero condiciones de préstamo estables."))

# ---------------- cuatro épocas comparadas (V8, V12); CICLOS (las cinco de V8) se usa en el anexo de econometría
CICLOS = [("P1", "1995-2007", "Expansión"), ("P2", "2008-2013", "Crisis"), ("P3", "2014-2019", "Recuperación"), ("P4", "2020-2022", "Pandemia"), ("P5", "2022-2026", "Tipos y demografía")]
EPOCAS = [("1995-2007", "El gran auge", "P1", 0), ("2008-2013", "La crisis", "P2", 1), ("2014-2019", "La recuperación", "P3", 2), ("2022-2026", "Ahora", "P5", 4)]
TERM_ = {k: A7.loc[a:b].terminadas.mean() for k, (a, b) in {"P1": (1995, 2007), "P2": (2008, 2013), "P3": (2014, 2019), "P5": (2022, 2025)}.items()}
CRED_ = {"P1": float(T7.credito_pib.dropna().loc["2007T4"]), "P2": float(T7.credito_pib.dropna().loc["2013T4"]), "P3": float(T7.credito_pib.dropna().loc["2019T4"]),
         "P5": c("V17-B5-CREDITO-PIB")}
MIG_ = {"P1": c("V12-B1-2003-2007-saldo_exterior") / 5, "P2": c("V12-B1-2008-2013-saldo_exterior") / 6, "P3": c("V12-B1-2014-2019-saldo_exterior") / 6,
        "P5": c("V12-B1-2022-2024-saldo_exterior") / 3}
FILAS_EP = [
    ("¿Cuánto subió la vivienda, descontada la inflación?", {k: pct_real(c(f"V8-OBS-c-{k}")) for _, _, k, _ in EPOCAS}, lambda v: signo(v) + " %", "en todo el periodo"),
    ("¿Cuántas viviendas se terminaban?", {k: TERM_[k] / 1000 for _, _, k, _ in EPOCAS}, lambda v: n(v) + " mil", "al año"),
    ("¿Cuántas personas llegaban de fuera, netas?", {k: MIG_[k] / 1000 for _, _, k, _ in EPOCAS}, lambda v: signo(v) + " mil", "al año (llegan menos se van)"),
    ("¿Cuánto se prestaba para comprar casa?", CRED_, lambda v: n(v) + " %", "del PIB, al final del periodo"),
]
ep = ['<table class="ep"><thead><tr><th></th>' + "".join(f"<th><span>{e(t)}</span><small>{e(a_)}</small></th>" for a_, t, _, _ in EPOCAS) + "</tr></thead><tbody>"]
for preg, vals, fmt, uni in FILAS_EP:
    mx = max(abs(v) for v in vals.values())
    celdas = "".join(f'<td><i class="{"neg" if vals[k] < 0 else ""}" style="width:{60 * abs(vals[k]) / mx:.0f}%"></i><b>{e(fmt(vals[k]))}</b></td>' for _, _, k, _ in EPOCAS)
    ep.append(f'<tr><th scope="row">{e(preg)}<small>{e(uni)}</small></th>{celdas}</tr>')
ep.append("</tbody></table>")
pagina("I", "I. Qué ha pasado",
       f"Comparado con el auge de 1995-2007: hoy se construyen {round(TERM_['P1'] / TERM_['P5'])} veces menos viviendas, se presta mucho menos y llega más gente de fuera",
       "".join(ep) + '<ul class="row3">'
       f'<li><b>Entonces</b> el precio subía con préstamos y grúas: unas {n(TERM_["P1"] / 1000)} mil viviendas al año.</li>'
       f'<li><b>Ahora</b> sube con pocas grúas ({n(TERM_["P5"] / 1000)} mil al año) y con los préstamos a la baja.</li>'
       f'<li><b>Lo que se repite</b> es la llegada de población: {n(MIG_["P5"] / 1000)} mil personas netas al año, más que en 2003-2007.</li></ul>',
       F(["mivau_vt", "mivau_fo", "ine_ecp", "ecb_bsi", "bde_si"], "V8-OBS-c-P1, V8-OBS-c-P2, V8-OBS-c-P3, V8-OBS-c-P5, V12-B1-*-saldo_exterior, V17-B5-CREDITO-PIB",
         "Épocas fijadas antes de estimar (V8); se omite 2020-2021 (pandemia). Subida real: 100 × (e<sup>Δ</sup> − 1) a partir de la variación en logaritmos de V8. Llegadas netas: periodos demográficos de V12 (2003-2007 y 2022-2024). "
         "Terminadas: media anual (2022-2025 en la última época). Detalle en output/v19/p7_series_*.csv."), "ciclos")

EUP = pd.read_csv(MAPAS / "europa_paises.csv").set_index("pais")
pagina("I", "I. Qué ha pasado · Europa",
       f"En Europa, España destaca más por la gente que llega que por lo que ha subido la vivienda",
       abajo(mapa("europa_paises"),
             [f"Precio descontada la inflación desde 2015: España es la {int(c('V19-P9-EU-RANGO-PRECIO'))}.ª de 27 países de la UE (+{n(EUP.loc['ES', 'precio_real_desde_2015_pct'])} %). Más subieron Portugal, Países Bajos, Hungría o Chequia.",
              f"Llegadas netas por habitante: España es la {int(c('V19-P9-EU-RANGO-MIGRACION'))}.ª de 27 ({n(EUP.loc['ES', 'migracion_neta_por_mil'], 1)} por cada 1.000 habitantes).",
              f"Se construye como un país europeo medio ({n(c('CA-EU-permisos_1000-nivel'), 1)} permisos por 1.000 habitantes; mediana de la UE: {n(c('CA-EU-permisos_1000-nivel', 'min'), 1)}) con una población que crece como pocas."],
             "Pasa el ratón por cada país para ver su valor. Gris rayado: sin dato"),
       F(["eu_hpi", "eu_silc", "eu_k32"], "V19-P9-EU-RANGO-PRECIO, V19-P9-EU-RANGO-MIGRACION, CA-EU-permisos_1000-nivel; output/v19/mapas/europa_paises.csv",
         "Índice de precios de Eurostat deflactado por el IPCA de cada país; migración neta con ajustes estadísticos (CNMIGRATRT)."), "europa")

# ================================================================== II. Por qué
an = A7.loc[1995:2025]
cols = "".join(f'<div class="col" title="{a_}: {n(v)}"><i style="height:{100 * v / 620000:.1f}%"></i><span>{a_ if a_ % 5 == 0 else ""}</span></div>'
               for a_, v in an.terminadas.items())
refs = (f'<div class="hl" style="bottom:{100 * HOG_ANUAL / 620000:.2f}%"><span>Hogares nuevos al año, 2021-2025: {mil(HOG_ANUAL)}</span></div>'
        f'<div class="hl h2" style="bottom:{100 * NEC10 / 620000:.2f}%"><span>Lo necesario para cerrar el hueco en 10 años: {mil(NEC10)}</span></div>')
g = f'<div class="cols">{refs}{cols}</div>'
pagina("II", "II. Por qué",
       "Se forman tres hogares por cada vivienda que se termina, y hoy se construye una séptima parte que en 2006",
       lado(g, [f"{mil(PROD)} viviendas al año frente a {mil(HOG_ANUAL)} hogares nuevos.",
                f"El hueco acumulado ronda el {mill(c('B1-H2'), 1)} millón de viviendas si se cuentan los jóvenes que no han podido irse de casa."],
            "Viviendas terminadas cada año, 1995-2025 (barras) y dos referencias (líneas)"),
       F(["mivau_fo", "ine_ecp", "bde_ia25"], "V17-D3-PROD-ACTUAL, V17-D3-PROD-BOOM, V19-P8-HOGARES-CAMBIO-2021-2026, V17-D3-PROD-NECESARIA-10A, B1-H2, L3-DEF-2125",
         f"Déficit acumulado hasta 2025: de {mil(c('L3-DEF-2125', 'min'))} a {mil(c('L3-DEF-2125', 'max'))} viviendas sin contar a los jóvenes que siguen en casa. Las terminadas no restan las casas que se derriban ni las segundas residencias."), "porque")

# ---------------- de cada 100 hogares nuevos (aclaración pedida por el autor)
H_POB, H_EDAD, H_JEF = c("V17-D3-HOGARES-MOTOR-POBLACION"), c("V17-D3-HOGARES-MOTOR-EDAD"), c("V17-D3-HOGARES-MOTOR-JEFATURA")
H_EXT = c("V17-D3-HOGARES-ORIGEN-NACIDOS-EXTRANJERO")
base100 = H_POB + H_EDAD                                     # componentes positivos; la jefatura resta poco (se dice en el texto)
K_EXT = round(100 * H_EXT / base100)
K_ESP = round(100 * (H_POB - H_EXT) / base100)
K_EDAD = 100 - K_EXT - K_ESP
waf = "".join(f'<i class="{cl}"></i>' for cl in ["w1"] * K_EXT + ["w2"] * K_ESP + ["w3"] * K_EDAD)
leyw = (f'<div class="wl"><span><i class="w1"></i><b>{K_EXT}</b> porque hay más personas nacidas fuera de España</span>'
        f'<span><i class="w2"></i><b>{K_ESP}</b> porque hay más personas nacidas en España</span>'
        f'<span><i class="w3"></i><b>{K_EDAD}</b> porque la población envejece: más personas mayores viven solas o en pareja</span></div>')
pagina("II", "II. Por qué · Los hogares nuevos",
       f"De cada 100 hogares nuevos, unos {K_EXT} se explican porque viven en España más personas nacidas fuera, y unos {K_EDAD} porque envejecemos",
       lado(f'<div class="waf">{waf}</div>{leyw}',
            [f"Desde 2017 mueren más personas de las que nacen: casi todo el aumento de la población, y de los hogares que trae, viene de quienes llegan de fuera ({mill(c('V19-P8-RESIDUO-MIGRACION'), 1)} millones más desde 2015).",
             "Es una cuenta, no un reparto de culpas: el hogar de una persona nacida fuera necesita una vivienda igual que cualquier otro, y no hay ningún dato de que presione más.",
             f"Lo que sí cambia es dónde viven: el {n(c('V17-D3-TENENCIA-ALQUILER-EXTR'))} % de esos hogares está de alquiler, frente al {n(c('V17-D3-TENENCIA-ALQUILER-ESP'))} % del resto, así que se nota más en el alquiler."],
            f"Hogares nuevos 2021-2026 por motivo, de cada 100. Cada cuadrado es un hogar de cada 100"),
       F(["ine_ecp", "ine_censo"], "V17-D3-HOGARES-MOTOR-POBLACION, V17-D3-HOGARES-MOTOR-EDAD, V17-D3-HOGARES-MOTOR-JEFATURA, V17-D3-HOGARES-ORIGEN-NACIDOS-EXTRANJERO, V19-P8-RESIDUO-MIGRACION, V17-D3-TENENCIA-*",
         f"Descomposición contable del cambio de hogares (Shapley anual): {mil(H_POB)} por más población, {mil(H_EDAD)} por la edad y {mil(H_JEF)} por cambios en el tamaño del hogar. "
         f"La parte de los nacidos fuera ({mil(H_EXT)}; de {mil(c('V17-D3-HOGARES-ORIGEN-NACIDOS-EXTRANJERO', 'min'))} a {mil(c('V17-D3-HOGARES-ORIGEN-NACIDOS-EXTRANJERO', 'max'))}) es ilustrativa: supone que forman hogares como el resto de su edad. "
         f"Hogares con persona de referencia de nacionalidad extranjera en 2021: {n(c('V12-B3-hogares-ext'), 1)} %."), "hogares")

vc = [("Precio de compra (INE), por comunidad", "V17-D3-VARIANZA-COMUN-IPV-CCAA"), ("Precio de compra (INE), por provincia", "V17-D3-VARIANZA-COMUN-IPVA"),
      ("Tasación (Ministerio), por provincia", "V17-D3-VARIANZA-COMUN-VALOR-TASADO"), ("Alquiler (SERPAVI), por provincia", "V17-D3-VARIANZA-COMUN-SERPAVI"),
      ("Alquiler (IPC), por provincia", "V17-D3-VARIANZA-COMUN-IPC-ALQUILER")]
ic = "".join(f'<div class="ci"><span>{e(t)}</span><span class="ct"><i class="cib" style="left:{c(i, "min"):.1f}%;width:{c(i, "max") - c(i, "min"):.1f}%"></i>'
             f'<i class="cip" style="left:{c(i):.1f}%"></i></span><b>{n(c(i))} %</b></div>' for t, i in vc)
ic = f'<div class="cis"><div class="cia"><span></span><span class="ct"><em style="left:0">0 %</em><em style="left:50%">50 %</em><em style="left:100%">100 %</em></span><b></b></div>{ic}</div>'
pagina("II", "II. Por qué",
       "Los precios suben a la vez en casi todo el país: la causa principal tiene que ser común a todos, no algo de un barrio",
       lado(ic, ["Lo común a todas las provincias (ingresos, tipos de interés, población, préstamos) explica la mayor parte de cómo cambia el precio cada año.",
                 "Por eso un factor local (pisos turísticos en un barrio, un gran propietario en una ciudad) no puede explicar la subida de todo el país, aunque pese mucho allí."],
            "Parte de la variación anual del precio que es común a todo el territorio, %. Punto: estimación; barra: margen de error al 95 %"),
       F(["ine_ipv", "mivau_vt", "ine_ecp"], "V17-D3-VARIANZA-COMUN-*", "Provincias reservadas excluidas; cuotas descriptivas (C4)."))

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


acc = '<div class="acc"><div class="acl"><span><i class="c1"></i>Más población por inmigración</span><span><i class="c3"></i>Tipos de interés</span><span><i class="c2"></i>Lo demás, que no se puede separar</span></div>'
for et, ob, e3, e7, ne in filas_c:
    pos = [(v, cl) for v, cl in ((e3, "c1"), (e7, "c3"), (ne, "c2")) if v > 0]
    neg = [(v, cl) for v, cl in ((e3, "c1"), (e7, "c3"), (ne, "c2")) if v < 0]
    acc += (f'<div class="ar"><span class="an">{et}<small>subida real {("+" if ob > 0 else "") + n(ob, 1)} puntos</small></span><span class="at">'
            f'<span class="neg" style="width:{100 * IZQ / (IZQ + DER):.2f}%">{"".join(seg(v, cl) for v, cl in neg)}</span><span class="pos" style="width:{100 * DER / (IZQ + DER):.2f}%">{"".join(seg(v, cl) for v, cl in pos)}</span></span></div>')
acc += (f'<div class="aax"><span></span><span class="at" style="--z:{100 * IZQ / (IZQ + DER):.2f}%"><em style="left:0">−{IZQ}</em><em style="left:var(--z)">0</em>'
        f'<em style="left:100%">+{DER} puntos</em></span></div></div>')
f22 = filas_c[-1]
pagina("II", "II. Por qué",
       f"De cada 10 puntos que ha subido el precio desde 2022, unos {round(10 * (f22[2] + f22[3]) / f22[1])} se explican por la inmigración y los tipos de interés; el resto no se puede repartir",
       lado(acc, [f"Inmigración: {n(f22[2], 1)} puntos; tipos de interés: {n(f22[3], 1)}; sin repartir: {n(f22[4], 1)} (construcción escasa, ingresos, expectativas).",
                  "Son cuentas con lo que estiman estudios de otros países y de España, no una medida de causa y efecto."],
            "Subida del precio descontada la inflación en cada época (puntos) y parte asociada a cada factor"),
       F(["go2013", "saiz2007", "mivau_vt", "ine_cnt"], "V18-C5-*-00-NOEXPL-P, V18-C5I-*-00-E3-P, V18-C5I-*-00-E7-P, V18-AUX-JE-NOEXPL-*-P",
         f"Inmigración en 2022-2026: de {n(c('V18-C5I-2022T3-2026T2-00-E3-P', 'min'), 1)} a {n(c('V18-C5I-2022T3-2026T2-00-E3-P', 'max'), 1)} puntos. Puntos: 100 × variación del logaritmo. "
         "Con solo estimaciones propias quedaría el 100 % sin explicar: ningún diseño español supera las pruebas (documento final, parte V)."))

# ================================================================== III. Dónde
TP = pd.read_csv(MAPAS / "espana_poblacion_viviendas.csv", dtype={"cod_prov": str}).set_index("cod_prov")
pagina("III", "III. Dónde",
       "La población crece en Madrid, el Mediterráneo y las islas, y es justo allí donde menos viviendas se han construido por cada habitante nuevo",
       abajo(mapa("espana_poblacion_viviendas"),
             ["Hacen falta unas 40 viviendas por cada 100 habitantes nuevos (en cada hogar viven unas 2,5 personas).",
              f"Madrid se queda en {n(TP.loc['28', 'viv_por_100_hab_nuevos'])}, Barcelona en {n(TP.loc['08', 'viv_por_100_hab_nuevos'])}, Valencia en {n(TP.loc['46', 'viv_por_100_hab_nuevos'])} y Málaga en {n(TP.loc['29', 'viv_por_100_hab_nuevos'])}.",
              "En el interior muchas provincias pierden población: allí sobran viviendas y faltan personas."],
             "Pasa el ratón por cada provincia para ver su valor"),
       F(["ine_ecp", "mivau_fo"], "V19-P9-PROV-*; output/v19/mapas/espana_poblacion_viviendas.csv",
         "Población a 1 de enero (2015 y 2024) y viviendas terminadas en 2015-2023, por provincia. Rayadas: provincias reservadas para comprobar los modelos."), "donde")

a = AREAS.set_index("area")
g = barras([("Aumento de la población, 2015-2025", c("V19-P5-CUOTA-POB-6AREAS"), "c1"), ("Aumento del empleo (afiliados), 2015-2024", c("V19-P5-CUOTA-EMP-6AREAS"), "c1"),
            ("Hogares nuevos previstos, 2026-2040", c("V19-P5-CUOTA-HOGARES-6AREAS"), "c1"), ("Viviendas nuevas, 2015-2025", c("V19-P5-CUOTA-VIV-6AREAS"), "c3"),
            ("Solares disponibles, 2026", c("V19-P5-CUOTA-SOLARES-6AREAS"), "c3")], 100, fmt=lambda v: n(v) + " %")
pagina("III", "III. Dónde",
       f"Seis grandes ciudades y sus alrededores se llevaron el {n(c('V19-P5-CUOTA-POB-6AREAS'))} % de la población nueva, pero solo hicieron el {n(c('V19-P5-CUOTA-VIV-6AREAS'))} % de las viviendas nuevas",
       lado(g, ["Madrid, Barcelona, Sevilla, Málaga, Valencia y Alicante-Elche, con sus coronas.",
                f"Allí se hicieron {n(c('V19-P5-VIV-POR-100-HAB-6AREAS'))} viviendas por cada 100 habitantes nuevos; en el resto, {n(c('V19-P5-VIV-POR-100-HAB-RESTO'))}. La Comisión Europea sitúa casi el 70 % de la escasez española en cinco áreas metropolitanas."],
            "Parte de cada cosa que corresponde a las seis áreas, % del territorio analizado"),
       F(["mivau_au", "ine_ecp", "segsoc", "catastro", "ec_plan"], "V19-P5-CUOTA-*, V19-P5-VIV-POR-100-HAB-*",
         "Sin las provincias reservadas para comprobar los modelos ni los municipios de bloques sellados (Valencia pierde el 44 % de su área)."))

TE = pd.read_csv(MAPAS / "espana_empleo_migracion_interior.csv", dtype={"cod_prov": str}).set_index("cod_prov")
pagina("III", "III. Dónde · El empleo",
       f"El empleo crece en casi todas partes, pero la gente se muda a pocas provincias: las que crean más trabajo y mejor pagado",
       abajo(mapa("espana_empleo_migracion_interior"),
             [f"El {n(c('V19-P9-PROV-EMPLEO-FUERA-TOP5'))} % del empleo creado desde 2015 está fuera de las cinco provincias que más crean (Madrid, Barcelona, Valencia, Málaga y Alicante): hay trabajo en otras regiones.",
              "Aun así, muchas provincias del interior pierden población hacia otras: los jóvenes se van a donde hay más oportunidades.",
              f"Guadalajara ({signo(c('V19-P9-PROV-GUADALAJARA-SALDO-INTERIOR'))} por 1.000) y Toledo ({signo(c('V19-P9-PROV-TOLEDO-SALDO-INTERIOR'))}) son las que más ganan: reciben a quien trabaja en Madrid y no encuentra casa allí."],
             "Izquierda: aumento de las personas ocupadas. Derecha: quienes llegan de otras provincias menos quienes se van, por cada 1.000 habitantes"),
       F(["ine_epa", "ine_ecp", "imf_wp26"], "V19-P9-PROV-EMPLEO-FUERA-TOP5, V19-P9-PROV-TOP5-PESO-EMPLEO-2015, V19-P9-PROV-*-SALDO-INTERIOR; output/v19/mapas/espana_empleo_migracion_interior.csv",
         f"Las cinco provincias tenían el {n(c('V19-P9-PROV-TOP5-PESO-EMPLEO-2015'))} % del empleo en 2015 y se llevaron el {n(100 - c('V19-P9-PROV-EMPLEO-FUERA-TOP5'))} % del creado (provincias no reservadas). "
         "El FMI (Nguyen et al., 2026) halla que un precio más alto en una provincia reduce las llegadas desde otras."))

CAPS = pd.read_csv(MAPAS / "europa_capitales.csv")
NOM_P = {"FI": "Finlandia (Helsinki)", "IE": "Irlanda (Dublín)", "DK": "Dinamarca (Copenhague)", "CZ": "Chequia (Praga)", "SK": "Eslovaquia (Bratislava)", "AT": "Austria (Viena)",
         "EL": "Grecia (Atenas)", "SE": "Suecia (Estocolmo)", "PL": "Polonia (Varsovia)", "HU": "Hungría (Budapest)", "NL": "Países Bajos (Ámsterdam)", "ES": "España (Madrid)",
         "FR": "Francia (París)", "BE": "Bélgica (Bruselas)", "DE": "Alemania (Berlín)", "IT": "Italia (Roma)", "PT": "Portugal (Lisboa)", "RO": "Rumanía (Bucarest)", "BG": "Bulgaria (Sofía)"}
cb = ['<div class="cap2"><div class="c2l"><span><i class="a"></i>Su peso en el empleo del país, 2015</span><span><i class="b"></i>Su parte del empleo creado, 2015-2025</span></div>']
for r in CAPS.itertuples():
    cb.append(f'<div class="c2r{" es" if r.pais == "ES" else ""}"><span>{e(NOM_P.get(r.pais, r.nombre))}</span><span class="c2t"><i class="a" style="width:{r.peso_empleo_2015_pct * 1.4:.1f}%"></i>'
              f'<i class="b" style="width:{max(r.parte_empleo_creado_pct, 0) * 1.4:.1f}%"></i></span><b>{n(r.parte_empleo_creado_pct)} %</b></div>')
cb.append("</div>")
EU_PIB = mapa("europa_regiones").split("</figure>")[0].replace('<div class="maps2">', "") + "</figure>"
pagina("III", "III. Dónde · Por qué se concentra el trabajo",
       f"En casi toda Europa el empleo nuevo va a la región de la capital más de lo que le tocaría por su tamaño: pasa en {int(c('V19-P9-EU-CAPITALES-MAS-QUE-SU-PESO'))} de {len(CAPS)} países",
       f'<div class="two w"><div class="ex">{EU_PIB}</div>'
       f'<div class="ex">{"".join(cb)}</div></div>'
       '<ul class="row3">'
       f'<li><b>Por qué:</b> en una ciudad grande hay más empresas y más trabajadores donde elegir; cada uno encaja mejor en su puesto y aprende más deprisa. Los estudios lo miden: en España, trabajar en una gran ciudad sube el sueldo con los años de experiencia allí.</li>'
       f'<li><b>Qué trabajos:</b> los servicios que usan mucho conocimiento (tecnología, finanzas, consultoría, investigación) ocupan el {n(c("V19-P9-EU-MADRID-KIS"))} % del empleo en Madrid y el {n(c("V19-P9-EU-ESPANA-KIS"))} % en el conjunto de España, y se concentran donde ya están los demás.</li>'
       f'<li><b>En España es menos extremo:</b> Madrid tenía el {n(c("V19-P9-EU-MADRID-PESO-EMPLEO"))} % del empleo y se llevó el {n(c("V19-P9-EU-MADRID-PARTE-EMPLEO-CREADO"))} % del nuevo; Praga, Viena o Varsovia se llevan dos o tres veces su peso.</li></ul>',
       F(["eu_k32", "drp2017", "hm2019", "ec_plan"], "V19-P9-EU-*; output/v19/mapas/europa_capitales.csv y europa_regiones.csv",
         "Mapa: producción por habitante en paridad de poder de compra (UE = 100). Regiones NUTS 2; las comunidades autónomas reservadas para comprobar los modelos van rayadas. "
         "Capital: región NUTS 2 que la contiene; empleo de 15 a 64 años (encuesta europea de población activa). Países con empleo creciente y dato completo."), "concentra")

pagina("III", "III. Dónde · El área de Madrid",
       f"Cuando la ciudad se llena, la gente se va a la corona y más allá: Guadalajara y Toledo son las provincias que más población ganan de otras",
       abajo(mapa("madrid_municipios"),
             [f"Entre 2015 y 2025 creció la población del municipio de Madrid (+{n(c('V19-P9-MAD-POB-CAPITAL'))} %), la del resto de la provincia (+{n(c('V19-P9-MAD-POB-RESTO-PROVINCIA'))} %) y la de Guadalajara y Toledo (+{n(c('V19-P9-MAD-POB-GUADALAJARA-TOLEDO'))} %).",
              f"En la ciudad de Madrid el planeamiento solo permite {n(c('V19-P9-MAD-PENDIENTES-CAPITAL'), 2)} viviendas por cada hogar nuevo previsto hasta 2040: menos de una.",
              "El suelo previsto está lejos, en municipios pequeños del sur y del este. Usarlo exige trenes y carreteras que acerquen esos municipios al trabajo."],
             "Izquierda: crecimiento de la población por municipio. Derecha: viviendas que el planeamiento aún permite por cada hogar nuevo previsto"),
       F(["ine_ecp", "mivau_siu", "ine_proh", "mivau_au"], "V19-P9-MAD-*, V19-P9-PROV-GUADALAJARA-*, V19-P9-PROV-TOLEDO-*; output/v19/mapas/madrid_municipios.csv",
         "Provincias de Madrid, Guadalajara y Toledo. Rayados: municipios reservados para comprobar los modelos."), "madrid")

pagina("III", "III. Dónde · Los barrios",
       "Dentro de cada ciudad, el alquiler cambia mucho de un barrio a otro: el problema no es igual en toda la ciudad",
       abajo(mapa("barrios_alquiler"),
             [f"En Madrid, un piso en las zonas caras se alquila por {n(c('V19-P9-BARRIOS-MADRID-P90-P10'), 1)} veces lo que en las baratas ({n(c('V19-P9-BARRIOS-MADRID-P90'), 1)} frente a {n(c('V19-P9-BARRIOS-MADRID-P10'), 1)} euros por m² al mes).",
              f"En Barcelona la diferencia es de {n(c('V19-P9-BARRIOS-BARCELONA-P90-P10'), 1)} veces; en València, de {n(c('V19-P9-BARRIOS-VALENCIA-P90-P10'), 1)}.",
              "Por eso los pisos turísticos o los grandes propietarios pueden pesar mucho en un barrio sin explicar lo que pasa en todo el país."],
             "Alquiler mediano de los contratos declarados por sección censal (unidades de unas 1.500 personas). Comparación: percentil 90 frente a percentil 10"),
       F(["serpavi"], "V19-P9-BARRIOS-*; output/v19/mapas/barrios_alquiler.csv",
         "Secciones con pocos contratos o reservadas para comprobar los modelos, en gris rayado (en Madrid, los distritos sellados en V15 y V16)."), "barrios")

filas = []
for x in SEIS:
    v = a.loc[x, "siu_pendientes_sobre_hogares"]
    if pd.notna(v):
        filas.append((x.replace("Área de ", ""), float(v), "c1" if v >= 1 else "c4"))
g = barras(filas, 4.5, fmt=lambda v: n(v, 2), marca=1.0, marca_txt="1 vivienda por hogar nuevo")
pagina("III", "III. Dónde · El suelo",
       "En España no se ha acabado el suelo, pero en las grandes ciudades el que hay apenas alcanza para los hogares que vendrán, y tarda años en convertirse en casas",
       lado(g, [f"En toda España los planes urbanísticos permiten {mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} millones de viviendas más: más que las necesarias hasta 2041.",
                f"En las seis grandes áreas da para {n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} viviendas por hogar nuevo, sin contar el atraso. Pasar de suelo a casa lleva de 10 a 15 años (CNMC)."],
            "Viviendas que el planeamiento aún permite, por cada hogar nuevo previsto 2026-2040"),
       F(["mivau_siu", "miteco", "bde_ia25", "cnmc", "ine_proh"], "V19-P5-SIU-*, V19-P5-INUNDABLE-6AREAS, V19-P5-NATURA-6AREAS",
         f"Entre {n(c('V19-P5-SIU-PENDIENTES-6AREAS', 'min'), 2)} y {n(c('V19-P5-SIU-PENDIENTES-6AREAS', 'max'), 2)} según cuánto se ejecute y la densidad. Inundable al menos el {n(c('V19-P5-INUNDABLE-6AREAS'), 1)} % de esas áreas y Red Natura el {n(c('V19-P5-NATURA-6AREAS'), 1)} %."),
       "suelo")

# ================================================================== IV. Qué funciona
pagina("IV", "IV. Qué funciona",
       f"Construir para vender solo compensa con holgura en {int(N_BANDA['alto'])} de {N_PROV} provincias: en {int(N_BANDA['bajo'])} el precio no paga lo que cuesta hacer la casa",
       lado(mapa("espana_precio_coste"),
            ["Coste: obra (unos 1.375 euros por m²), más suelo y un beneficio normal para el promotor.",
             "Donde el precio paga el coste (Madrid, Barcelona, País Vasco), lo que falta es construir más y más rápido. Donde no, el mercado no construirá: hacen falta vivienda pública, rehabilitar y usar las casas vacías."],
            "Precio de la vivienda (tasación, 2024) dividido entre el coste de construirla"),
       F(["mivau_vt", "gg2018", "gg2017"], "V19-P1-PROV-Q-*, V19-P1-Q-NACIONAL, V19-P6-PROV-Q-*",
         f"Cociente nacional: {n(c('V19-P1-Q-NACIONAL'), 2)}. Con el precio de la vivienda de hasta 5 años, {int(c('V19-P6-PROV-Q-SOBRE-GG-OBRA-NUEVA'))} provincias superan 1,25. Regla de Glaeser y Gyourko; costes de construcción de UVE, IVE y APCE (juicio experto)."),
       "funciona")

st = "".join(f'<i class="{k}" style="width:{ATRASO_BANDA[b]:.1f}%"><span>{n(ATRASO_BANDA[b])} %</span></i>' for b, k in (("alto", "hi"), ("medio", "md"), ("bajo", "lo")))
leg = (f'<div class="lg"><span class="hi">El precio paga con holgura el coste ({int(N_BANDA["alto"])} provincias)</span>'
       f'<span class="md">Más o menos lo paga ({int(N_BANDA["medio"])})</span><span class="lo">No lo paga ({int(N_BANDA["bajo"])})</span></div>')
pagina("IV", "IV. Qué funciona",
       f"El hueco de viviendas está repartido en dos mundos: un {n(ATRASO_BANDA['alto'])} % donde construir compensa y un {n(ATRASO_BANDA['bajo'])} % donde no",
       lado(f'<div class="stk">{st}</div>{leg}',
            ["Donde compensa, cada vivienda nueva encuentra comprador: lo que decide es producir más y antes.",
             f"Construir alivia, pero despacio: cada 1 % más de viviendas nuevas cerca baja el alquiler en torno a un {n(-c('V18-B5-E6'), 2)} % (un estudio, Alemania)."],
            f"Reparto del hueco de viviendas de las {len(con)} provincias analizadas, según si el precio paga el coste"),
       F(["mivau_vt", "gg2018", "mense", "bde_ia25"], "V19-P1-ATRASO-CUOTA-Q-BAJO, V18-B5-E6; reparto calculado sobre output/v19/p1_umbral_provincial.csv"))
# ---------------- el debate público
DEBATE = [
    ("«Es una burbuja como la de 2007»", "engañosa", "", f"{n(c('V17-B5-CREDITO-PIB'))} %", f"del PIB en crédito para vivienda (máximo: {n(c('V19-P7-CREDITO-PIB-PICO'))} %)",
     f"Precio sobre renta un {n(-c('V17-AUD-DP-BUR-PRECIO-RENTA-FRENTE-2007'), 1)} % por debajo de 2007, dudosidad del {n(c('V17-B5-DUDOSIDAD'), 2)} % y ninguna serie con exuberancia. "
     "«No hay ningún desequilibrio» también es engañosa: el nivel es alto frente a la renta."),
    ("«La culpa es de la inmigración»", "engañosa", "", f"{n(c('V18-C5I-2022T3-2026T2-00-E3-P'), 1)} de {n(c('V18-C5-2022T3-2026T2-00-NOEXPL-P'), 1)}", "puntos de la subida desde 2022, con la magnitud de la literatura",
     "La migración sí es el principal motor del aumento de población y de hogares (contabilidad), como lo sería cualquier aumento de población. Lo engañoso es culpar a un grupo: no hay evidencia de que un hogar inmigrante presione más que otro."),
    ("«La culpa es de los pisos turísticos»", "engañosa", "", f"{n(c('V17-AUD-DP-TUR-NAC-AUMENTO-2020-2024'), 1)} %", "del parque de alquiler: su aumento en 2020-2024",
     f"En el 10 % de las secciones más expuestas superan el {n(c('V17-AUD-DP-TUR-SEC-P90'))} % del alquiler; en Barcelona se asocian a un {n(c('V17-AUD-RA-TUR-BCN-TRASLACION'), 1)} % del alquiler medio. Efecto local, no nacional."),
    ("«Los fondos controlan el mercado»", "incorrecta", "", f"{n(c('V17-AUD-OT-CAT-GT-PARQUE-2026'), 1)} %", "del parque es de titulares con más de diez viviendas",
     f"El {n(c('V12-B5-pct_PF'), 1)} % es de personas físicas. Del alquiler habitual privado, entre el {n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'min'), 1)} y el {n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'max'), 1)} %. "
     f"Concentración local: el {n(c('V17-AUD-OT-OHB-BCN-GT-SIN-ADMINISTRACIONES'), 1)} % en Barcelona ciudad. El Catastro no agrupa titulares vinculados."),
    ("«Hay millones de vacías: no falta vivienda»", "engañosa", "", f"{mil(c('B1-H6'))}", "vacías movilizables en zonas con presión en diez años",
     f"El Censo cuenta hasta {mill(c('V17-AUD-OT-VAC-COBERTURA', 'max'), 1)} millones, el {n(c('V17-AUD-OT-VAC-CUOTA-MUN-PEQUENOS'))} % en municipios pequeños. Con ellas y el triple de producción, la brecha se cierra hacia {int(c('V19-P1-CIERRE-X3-VACIAS'))}: ayudan, no sustituyen."),
    ("«El suelo se ha agotado»", "engañosa", "", f"{mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} M", "de viviendas pendientes en el planeamiento",
     f"Más que lo necesario hasta 2041, pero en los polos de empleo da {n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} por hogar nuevo y tarda de 10 a 15 años. El problema es de lugar y de plazo."),
    ("«Construir más no baja los precios»", "engañosa", "", f"{n(c('V18-B5-E6'), 2)}", "elasticidad del alquiler a la oferta nueva cercana (literatura)",
     "El Banco de España estima una elasticidad de la oferta en torno a 0,45. Construir alivia despacio, sobre todo donde el precio supera el coste; en España no se ha medido con un diseño válido."),
    ("«Con tipos altos bajarán los precios»", "se sostiene con matices", "", f"+{n(c('V17-AUD-DP-TIP-IPV-2022-2024'), 1)} %", "el IPV en 2021-2024, con los tipos 4,5 puntos más altos",
     f"La literatura estima de {n(c('V18-B5-E7', 'min'))} a {n(c('V18-B5-E7', 'max'))} % del precio por 100 puntos básicos. Con oferta escasa y al menos un {n(c('V17-B5-SIN-HIPOTECA-MIN'))} % de compras sin hipoteca, frenan sin invertir la tendencia."),
    ("«El precio ha subido un X %»", "se sostiene con matices", "", f"+{n(c('V17-AUD-DP-PRE-IPV-REAL-RENTA'), 1)} % / −{n(-c('V17-AUD-DP-ALQ-IPC-REAL-RENTA'), 1)} %", "IPV e IPC de alquiler 2019-2025, en términos de renta por hogar",
     "Los contratos nuevos, mientras, subían más que el conjunto. Una cifra sin su medida no es un dato."),
]
tarjetas = [f'<div class="cl"><div class="ch">{chip(v)}</div><h3>{e(t)}</h3><p class="bn">{e(b)}</p><p class="bnl">{e(bl)}</p><p>{e(txt)}</p></div>' for t, v, o, b, bl, txt in DEBATE]
pagina("IV", "IV. Qué funciona · El debate",
       "Las frases más repetidas del debate, frente a los datos: ninguna explicación única resiste",
       f'<div class="cls c3x">{"".join(tarjetas)}</div>',
       F(["bde_si", "ine_ecp", "ine_vut", "catastro", "ine_censo", "mivau_siu", "mense", "ine_ipv"],
         "V17-B5-*, V17-AUD-DP-*, V18-C5I-2022T3-2026T2-00-E3-P, V17-AUD-OT-*, V12-B5-pct_PF, V17-AUD-RA-TUR-BCN-TRASLACION, B1-H6, V19-P1-CIERRE-X3-VACIAS, V19-P5-SIU-*, V18-B5-E6, V18-B5-E7",
         "Veredicto de este informe sobre la afirmación pública, nunca sobre quien la formula, apoyado en la auditoría de V17 y V18 (documento técnico, partes VII y VIII, que evalúan los enunciados del propio proyecto) y en datos ya publicados."), "debate")

MED = [
    ("Más oferta donde hay presión", f"La mejor respaldada: fuera de España la obra nueva baja el alquiler cercano ({n(c('V18-B5-E6'), 2)} % por cada 1 % de oferta, un estudio) y libera viviendas; el efecto por vivienda es pequeño y exige volumen sostenido durante años", "No", "Polos con precio por encima del coste"),
    ("Movilizar vivienda vacía", f"Un impuesto puede reducir la vacancia (Francia); no hay evidencia de que baje el alquiler ni el precio. Movilizables en zonas con presión: unas {mil(c('B1-H6'))} en diez años", "No (sin calendario de recargos)", "Todos, sobre todo mercados intermedios"),
    ("Vivienda pública o social", f"Baja el coste para quien la ocupa; a quién llega y su efecto en el precio de mercado no están medidos en España. Igualar la media de la UE exigiría unas {mill(c('V17-AUD-OT-PUB-BRECHA-UE'), 2)} millones de viviendas", "No (sin datos)", "Mercados bajo el coste y rentas bajas"),
    ("Regular la vivienda turística", "Fuera, las normas reducen los anuncios y algo el alquiler; en Barcelona, más pisos turísticos se asocian a alquileres más altos en los barrios más expuestos", "Asociación local; ninguna norma evaluada", "Barrios muy expuestos"),
    ("Rebajar el ITP", "Fuera, una rebaja no baja el precio: adelanta o aumenta las compras, y el comprador ahorra desde una parte de la rebaja hasta casi nada", "No (asociación de signo inestable)", "Neutral por territorio; reduce la recaudación"),
    ("Topes a la renta de los contratos nuevos", f"En Cataluña la renta de los contratos regulados es un {n(-100 * c('V18-E2-R1'), 1)} % menor, con una diferencia que se reduce; si reducen los contratos nuevos está en disputa. Zonas tensionadas: {n(c('V9-D1a-renta-att'), 1)} %, no atribuible por pretendencias", "Sugestivo en la renta; oferta no medida", "Alivia al inquilino con contrato; no crea vivienda"),
    ("Ayudas a la demanda (bono joven, avales)", f"En otros países el perceptor paga menos de lo que recibe: en mediana, un {n(c('V17-AUD-RA-AYU-TRASLACION-MEDIANA'))} % de la ayuda acaba en la renta (de {n(c('V17-AUD-RA-AYU-TRASLACION-MEDIANA', 'min'), 1)} a {n(c('V17-AUD-RA-AYU-TRASLACION-MEDIANA', 'max'))}), más donde la oferta es rígida; puede subir el alquiler de quien no la recibe, y las ayudas a la compra se capitalizan en el precio", "No (sin evaluación del bono ni de los avales)", "Alivia al perceptor; peor donde la oferta es rígida"),
]
tb = "".join(f"<tr><td>{e(a_)}</td><td>{e(b_)}</td><td><b>{e(m_)}</b></td><td>{e(d_)}</td></tr>" for a_, b_, m_, d_ in MED)
pagina("IV", "IV. Qué funciona · Las medidas",
       "Ninguna medida tiene su efecto medido en España; construir donde hay presión es la mejor respaldada fuera, y los topes y las ayudas alivian a quien los recibe sin crear casas",
       f'<table class="stack"><thead><tr><th>Medida</th><th>Qué dice la evidencia</th><th>Efecto medido en España</th><th>Dónde encaja</th></tr></thead><tbody>{tb}</tbody></table>'
       '<p class="note">Resumen del texto corregido de la auditoría de V17 («después»), que V18 no cambia; detalle y veredictos sobre los enunciados del proyecto en el documento técnico, parte VII. No es una recomendación ni un juicio sobre quien propone cada medida. '
       'No evaluados en este informe por falta de datos comparables: desahucios, ocupación y seguridad jurídica, paso al alquiler de temporada tras la Ley 12/2023, plazos de licencias, IVA y cesiones de suelo, y coste fiscal de la vivienda pública. '
       'Posteriores a la auditoría: Pérez García (2026) halla en Cataluña, con los topes de 2024, menos contratos y una moderación de la renta menos robusta (sin revisión por pares); '
       'el Defensor del Pueblo (noviembre de 2026) recomienda ampliar el parque público y protegido, sin estimar efectos.</p>',
       F(["mense", "khol2024", "jms2023", "mgm2023", "pg2026", "dmq2019", "kang2010", "oecd_ahd", "ine_censo", "dp26"],
         "V18-B5-E6, V18-B5-E8, V18-E2-R1, V9-D1a-renta-att, V17-AUD-RA-AYU-TRASLACION-MEDIANA, V17-AUD-OT-PUB-*, B1-H6, V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS",
         "Detalle por fila en el documento final, parte VII."), "medidas")

cel = [("Polos con precio por encima del coste", "Madrid, Barcelona, Gipuzkoa, Bizkaia; Málaga en el límite",
        ["Producir más y antes: suelo ya urbanizado, planeamiento más ágil, licencias y declaraciones responsables", "Densidad y regeneración donde el suelo en desarrollo no llega (Barcelona, Valencia, Alicante-Elche)", "Transporte que amplíe el mercado de cada polo a su corona"]),
       ("Mercados en torno al coste", f"{int(N_BANDA['medio'])} provincias entre 0,75 y 1,25",
        ["Coste de construir y financiación del promotor deciden si la producción llega", "Productividad y mano de obra del sector", "Seguimiento anual del cociente precio/coste"]),
       ("Mercados con precio por debajo del coste", f"{int(N_BANDA['bajo'])} provincias, con el {n(ATRASO_BANDA['bajo'])} % del atraso",
        ["La producción a precio de mercado no cubre el coste con estos supuestos", "Encajan mejor el parque existente (vacías, rehabilitación), la vivienda protegida y las ayudas a la renta", "Atención a la infravivienda y el hacinamiento, que el cociente no ve"]),
       ("En todo el territorio", "Lo que mueve la meta nacional",
        ["El saldo migratorio y la formación de hogares", "La capacidad del sector: empleo en construcción y productividad", "Evaluar cada medida con un diseño antes de extenderla"])]
mat = "".join(f'<div class="cell c{i}"><h3>{e(t)}</h3><p class="sub">{e(s)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in xs)}</ul></div>' for i, (t, s, xs) in enumerate(cel))
pagina("IV", "IV. Qué funciona", "No hay una política de vivienda que sirva para todo el país: depende de si el precio paga lo que cuesta construir",
       f'<div class="mat">{mat}</div>',
       F(["bde_ia25", "bde_nunez", "cnmc", "oecd_bbb"], nota="Lectura del proyecto a partir de las páginas anteriores: qué instrumentos son compatibles con los datos en cada tipo de mercado. No es una evaluación de efectos ni una recomendación de partido. "
         "El Banco de España recomienda reformar la regulación del suelo, agilizar el planeamiento, rehabilitar, movilizar vacías y mejorar el transporte metropolitano, con medidas de demanda temporales donde la oferta es inelástica."))

# ================================================================== V. Hasta cuándo
tr = {k: [round(v / 1e3) for v in TRAY[k]] for k in TRAY.columns if k != "a_1_de_enero"}
g = linea("lineas", {"x": TRAY.a_1_de_enero.tolist(), "s": [
    {"k": "Al ritmo actual", "v": tr["ritmo_actual_constante"], "c": "var(--g2)"}, {"k": "El doble", "v": tr["x2_constante"], "c": "var(--g1)"},
    {"k": "El triple, poco a poco", "v": tr["x3_rampa"], "c": "var(--nv)", "d": 1}, {"k": "El triple desde 2026", "v": tr["x3_constante"], "c": "var(--cyan)"}],
    "y": {"step": 500, "auto": 1}, "xt": [2026, 2029, 2032, 2035, 2038, 2041], "zero": 1}, 400, "Brecha de vivienda 2026-2041 según la producción")
pagina("V", "V. Hasta cuándo",
       f"Si se sigue construyendo como ahora, en 2041 faltarán unos {mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} millones de viviendas; solo construyendo el triple se cierra el hueco, hacia {int(c('V19-P1-CIERRE-X3'))}",
       lado(g, [f"Construir el doble no basta: en 2041 seguirían faltando unas {mil(c('V19-P1-BRECHA-2041-X2'))}.",
                "Construir el triple exige recuperar cerca de un millón de trabajadores en la construcción, o hacer casas mucho más deprisa (industrialización)."],
            "Viviendas que faltan cada 1 de enero, miles (por debajo de cero: sobran)"),
       F(["ine_proh", "mivau_fo", "ine_epa"], "V19-P1-BRECHA-2041-*, V19-P1-CIERRE-X3*, V17-AUD-OT-OFERTA-EMPLEO-INCREMENTO",
         f"Cuenta con supuestos (C4). En el {n(c('V19-P1-CIERRE-X3-NO-CIERRA'))} % de las combinaciones de supuestos, ni el triple cierra antes de 2041. Trayectorias en output/v19/p1_trayectorias.csv."), "cuando")

FL = pd.read_csv(MAPAS / "flujos_exterior.csv")
obs_ = FL[FL.tipo.str.startswith("observado")]
pro_ = FL[FL.tipo.str.startswith("proyección")]
xs_ = FL.anio.tolist()
vo = [round(v / 1e3) if a_ in set(obs_.anio) else None for a_, v in zip(FL.anio, FL.saldo_exterior)]
vp = [round(v / 1e3) if a_ in set(pro_.anio) else None for a_, v in zip(FL.anio, FL.saldo_exterior)]
ANIO_FIN = 2045
corte = [i for i, a_ in enumerate(xs_) if a_ <= ANIO_FIN]
g = linea("graf_flujo", {"x": [xs_[i] for i in corte], "s": [{"k": "Observadas", "v": [vo[i] for i in corte], "c": "var(--nv)"},
                                                      {"k": "Supuesto del INE", "v": [vp[i] for i in corte], "c": "var(--cyan)", "d": 1}],
                    "y": {"min": -300, "max": 800, "step": 100}, "xt": [2008, 2013, 2018, 2022, 2026, 2030, 2035, 2040, 2045], "zero": 1,
                    "marks": [{"x": 2013.0, "t": "Crisis: se van más de los que llegan"}, {"x": 2026.0, "t": "Proyección"}]}, 400,
          "Llegadas netas desde el extranjero, 2008-2025 y proyección del INE hasta 2045")
pagina("V", "V. Hasta cuándo · La llegada de población",
       f"La llegada de personas de fuera podría bajar a la mitad hacia {int(c('V19-P9-FLUJO-PROY-ANIO-MITAD'))}, según el supuesto del INE, pero depende sobre todo de que siga habiendo trabajo",
       lado(g, [f"De {mil(c('V19-P9-FLUJO-MEDIA-RECIENTE'))} personas netas al año (media de 2022-2025) a unas {mil(c('V19-P9-FLUJO-PROY-2035'))} en 2035 y {mil(c('V19-P9-FLUJO-PROY-2040'))} en 2040 en la proyección del INE.",
                f"Por qué bajaría: el INE supone que las llegadas vuelven poco a poco a su nivel medio. No es una previsión. La historia enseña que el flujo sigue al empleo: en 2013, con la crisis, se fueron {mil(-c('V19-P9-FLUJO-MINIMO-CRISIS'))} personas más de las que llegaron.",
                "Aunque baje, los hogares seguirán creciendo por el envejecimiento, y el hueco acumulado no desaparece solo."],
            "Personas que llegan del extranjero menos las que se van, miles al año"),
       F(["ine_em", "ine_prop"], "V19-P9-FLUJO-*; output/v19/mapas/flujos_exterior.csv",
         "Estadística de Migraciones hasta 2020 y de Migraciones y Cambios de Residencia desde 2021 (dos operaciones distintas). Proyección: inmigraciones menos emigraciones de las Proyecciones de Población 2026-2075, escenario único."), "flujo")

m = MIG[(MIG.fuente == "INE 2026-2075") & (MIG.forma == "constante")].set_index("escenario")
orden = ["Saldo migratorio nulo", "Fecundidad y saldo migratorio bajos", "Saldo migratorio bajo", "Central", "Saldo migratorio alto", "Fecundidad y saldo migratorio altos"]
ETQ_M = {"Saldo migratorio nulo": "Sin llegadas netas", "Fecundidad y saldo migratorio bajos": "Pocos nacimientos y pocas llegadas", "Saldo migratorio bajo": "Pocas llegadas",
         "Central": "Central del INE", "Saldo migratorio alto": "Muchas llegadas", "Fecundidad y saldo migratorio altos": "Más nacimientos y muchas llegadas"}
g = barras([(ETQ_M[x], float(m.loc[x, "prod_cierre_2041"]), "c1 h" if x == "Central" else "c1" if x != "Saldo migratorio nulo" else "c3") for x in orden], 300_000, fmt=mil,
           marca=PROD * 3, marca_txt="El triple de lo que se construye hoy")
pagina("V", "V. Hasta cuándo",
       f"Cuántas casas hay que construir depende de cuánta gente llegue: entre {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'min'))} y {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'max'))} al año para cerrar el hueco en 2041",
       lado(g, [f"Con pocas llegadas, construir el triple cierra el hueco en {int(c('V19-P6-CIERRE-X3-SALDO-BAJO'))}; con muchas, en 2041 aún faltarían unas {mil(c('V19-P6-BRECHA-2041-X3-SALDO-ALTO'))}.",
                "«Sin llegadas netas» es solo una referencia: la población caería."],
            "Viviendas al año, constantes desde 2026, que cierran el hueco en 2041, según el escenario de población del INE"),
       F(["ine_prop", "ine_proh", "eu_pop"], "V19-P6-*; output/v19/p6_escenarios_migratorios.csv", "Hogares escalados por la población de cada escenario (cuenta con supuestos, C4). Las variantes de Eurostat dan un intervalo parecido."))

LP = [
    ("1", "Construir más alto y renovar lo que hay", f"En la ciudad de Madrid el planeamiento permite {n(c('V19-P9-MAD-PENDIENTES-CAPITAL'), 2)} viviendas por hogar nuevo. En las seis grandes áreas, con un 50 % más de densidad, el suelo previsto pasa de {n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} a {n(c('V19-P5-SIU-PENDIENTES-6AREAS', 'max'), 2)} viviendas por hogar nuevo.",
     "Lo que hay que decidir: alturas, edificios en desuso, oficinas que pasan a viviendas."),
    ("2", "Acercar la corona con transporte", f"Ya ocurre sin planificarlo: Guadalajara gana {n(c('V19-P9-PROV-GUADALAJARA-SALDO-INTERIOR'))} personas por cada 1.000 habitantes desde otras provincias y Toledo {n(c('V19-P9-PROV-TOLEDO-SALDO-INTERIOR'))}. El suelo está fuera de la ciudad.",
     "Funciona si el tren o el autobús deja el trabajo a menos de una hora; si no, se traslada el problema al tráfico."),
    ("3", "Que crezca el trabajo en otras ciudades", f"El {n(c('V19-P9-PROV-EMPLEO-FUERA-TOP5'))} % del empleo nuevo ya está fuera de las cinco provincias que más crean, y en el interior sobran casas.",
     "Pero en Europa el trabajo cualificado sigue yendo a las grandes ciudades: es una tendencia de décadas, no un plan de cinco años."),
]
lp = "".join(f'<div class="lp"><span class="lpn">{a_}</span><h3>{e(t)}</h3><p>{e(x)}</p><p class="lpx">{e(y)}</p></div>' for a_, t, x, y in LP)
pagina("V", "V. Hasta cuándo · A largo plazo",
       "Cuando se acabe el suelo en las ciudades con más trabajo, quedan tres salidas, y las tres llevan más de una década",
       f'<p class="lead">El suelo previsto en las grandes áreas apenas cubre los hogares que vendrán, sin contar el atraso, y convertirlo en casas lleva de 10 a 15 años. '
       f'Aunque la llegada de población baje a la mitad hacia {int(c("V19-P9-FLUJO-PROY-ANIO-MITAD"))}, los hogares nuevos previstos pasan de {mil(c("V19-P1-HOGARES-2026-2030"))} en 2026-2030 a {mil(c("V19-P1-HOGARES-2036-2040"))} en 2036-2040: siguen haciendo falta casas.</p>'
       f'<div class="lps">{lp}</div>',
       F(["mivau_siu", "cnmc", "ine_proh", "ine_epa", "hm2019", "bde_ia25"], "V19-P9-MAD-PENDIENTES-CAPITAL, V19-P5-SIU-PENDIENTES-6AREAS, V19-P9-PROV-*, V19-P9-FLUJO-PROY-ANIO-MITAD, V19-P1-HOGARES-*",
         "Lectura de este informe a partir de las páginas anteriores: qué caminos son compatibles con los datos, sin medir su efecto ni recomendar ninguno. El Banco de España propone también suelo, planeamiento más ágil, rehabilitación y transporte metropolitano."), "largo")


# ================================================================== Contraste, confianza y fuentes
inst = [
    ("Déficit acumulado reciente", f"{mil(c('L3-DEF-2125', 'min'))}-{mil(c('L3-DEF-2125', 'max'))} (2021-2025; central {mil(c('L3-DEF-2125'))})", "Banco de España: unas 750.000 (2021-2025); Comisión Europea: unas 600.000", "Coherente", "bde_ia25"),
    ("Dónde se concentra la escasez", "Seis áreas: 69 % de la población nueva; cinco provincias, la mitad del déficit", "JRC: casi el 70 % en cinco áreas metropolitanas; FMI: grandes áreas y zonas turísticas", "Coherente", "ec_plan"),
    ("Respuesta de la oferta", "Producción 7 veces menor que en 2006; triplicarla no basta en el 41 % de los casos", "Banco de España: elasticidad a largo plazo en torno a 0,45; oferta «sistemáticamente por debajo de la demanda»", "Coherente", "bde_ia25"),
    ("Suelo", "4,6 millones de viviendas pendientes en el SIU; 1,04 por hogar nuevo en las seis áreas", "Banco de España: unos 7 millones en el planeamiento y 1,1 en las seis áreas; CNMC: 10-15 años de proceso", "Coherente; el proyecto usa la parte pendiente", "cnmc"),
    ("Sobrevaloración", "No se publica medida propia (sin cointegración)", "Banco de España: rango de indicadores con incertidumbre alta", "El proyecto es más prudente", "bde_si"),
    ("Esfuerzo del inquilino", "26,8 % de los inquilinos de mercado en sobrecarga (más del 40 %)", "Banco de España: esfuerzo medio por encima del 25 %; un tercio en sobresfuerzo", "Coherente (umbrales distintos)", "bde_nunez"),
]
tb = "".join(f'<tr><td>{e(a_)}</td><td>{e(b_)}</td><td>{e(c_)} <a href="#r{NUM[k]}">[{NUM[k]}]</a></td><td>{e(d_)}</td></tr>' for a_, b_, c_, d_, k in inst[1:])
lo_, ce_, hi_ = c("L3-DEF-2125", "min"), c("L3-DEF-2125"), c("L3-DEF-2125", "max")
esc = lambda v: f"{100 * v / 1_000_000:.1f}%"
dfx = ('<div class="dfr"><span>Este informe (rango por supuestos)</span><span class="dft"><i class="rgb" style="left:' + esc(lo_) + ';width:' + esc(hi_ - lo_) + '"></i>'
       '<i class="pt" style="left:' + esc(ce_) + '"></i></span><b>' + mil(lo_) + '-' + mil(hi_) + '</b></div>'
       '<div class="dfr"><span>Banco de España (2026)</span><span class="dft"><i class="pt o" style="left:' + esc(750_000) + '"></i></span><b>unas 750.000</b></div>'
       '<div class="dfr"><span>Comisión Europea (2025)</span><span class="dft"><i class="pt o" style="left:' + esc(600_000) + '"></i></span><b>unas 600.000</b></div>'
       '<div class="dfr ax"><span></span><span class="dft"><em style="left:0">0</em><em style="left:50%">500.000</em><em style="left:100%">1.000.000</em></span><b></b></div>')
pagina("", "Contraste con las instituciones",
       "Las conclusiones coinciden con las del Banco de España, la Comisión Europea y el FMI cuando miden lo mismo; donde difieren, este informe es más prudente",
       f'<div class="dfx"><h4>Déficit de vivienda acumulado 2021-2025, viviendas</h4>{dfx}</div>'
       f'<table class="stack"><thead><tr><th>Pregunta</th><th>Este informe</th><th>Instituciones</th><th>Lectura</th></tr></thead><tbody>{tb}</tbody></table>',
       F(["bde_ia25", "bde_ia23", "ec", "ec_plan", "imf", "cnmc", "bde_nunez"], "L3-DEF-2125, V19-P5-*, V19-P1-*, V10-ATL-A1",
         "Las cifras de las instituciones se citan como las publican; las del Banco de España de 2024 y de la Comisión de 2025 se tomaron del original o de su resumen, según consta en el anexo de bibliografía del proyecto."), "contraste")

# ================================================================== Lo que mide la econometría (V8, V18)
EST = RAIZ / "output" / "v18" / "estimacion"


def pj(mod: str, clave: str):
    d = json.loads((EST / mod / "resultado.json").read_text(encoding="utf-8"))["p_ajustado"]
    d = d.get("valores", d) if isinstance(d, dict) else {clave: d}
    return d.get(clave)


def lit(k, d=2, pct=False):
    u = " %" if pct else ""
    v = CK.loc[k, "valor"]
    if pd.notna(v):
        return f"{n(float(v), d)}{u} ({n(c(k, 'min'), d)} a {n(c(k, 'max'), d)})"
    return f"{n(c(k, 'min'), d)} a {n(c(k, 'max'), d)}{u}"


def est_json(mod, clave, campo):
    return float(json.loads((EST / mod / "resultado.json").read_text(encoding="utf-8"))["estimacion"][clave][campo])


_K31 = pd.read_csv(RAIZ / "output" / "v19" / "reestimacion" / "comparacion.csv")
K31_N, K31_T = int(_K31.cambia.astype(bool).sum()), len(_K31)
assert not (_K31.clase_v18.fillna("") != _K31.clase_k31.fillna("")).any(), "K31: alguna clase cambia; revisar el texto del informe"
CLASE = {"IDENTIFICADO": "id", "SUGESTIVO": "su", "ASOCIACIÓN": "as", "NO CONCLUYENTE": "nc", "NO ESTIMABLE": "ne"}
# (factor, diseño, id de la estimación o None, p ajustado, clase, nota de la estimación, literatura)
DIS = [
    ("Viviendas turísticas", "Dosis × posterior por sección, Barcelona", "V18-E1-R3", pj("e1", "E1-R3"), "ASOCIACIÓN", f"log del alquiler por pp de densidad; la designada (IV) no es estimable: MDE {n(c('V18-E1-A1'), 2)}", lit("V18-B5-E1", 3)),
    ("Topes al alquiler, renta", "Diferencias en diferencias, Cataluña (Ley 11/2020)", "V18-E2-R1", pj("e2", "E2-R1"), "SUGESTIVO", "log de la renta de los contratos nuevos", lit("V18-B5-E2", 2)),
    ("Topes al alquiler, contratos", "Ídem, contratos por 1.000 habitantes", "V18-E2-R1c", pj("e2", "E2-R1c"), "ASOCIACIÓN", "falla el placebo de fecha", "en disputa"),
    ("Inmigración", "IV de asentamiento histórico por provincia", "V18-E3-R1-beta", pj("e3", "E3-R1"), "NO CONCLUYENTE", f"€/m² por punto de población; la designada no es estimable: MDE {n(c('V18-E3-R2-MDE80'), 1)}", lit("V18-B5-E3", 2, True)),
    ("Tipos de interés", f"BVAR recursivo (el LP-IV no es estimable: F {n(est_json('e7', 'E7-R1', 'F'), 1)})", "V18-E7-R3", None, "ASOCIACIÓN", "% del precio a 8 trimestres por +100 pb; banda del 68 %", lit("V18-B5-E7", 0, True)),
    ("ITP", "Dosis continua por comunidad (dCDH)", "V18-E8-R1", pj("e8", "E8-R1"), "ASOCIACIÓN", "log por punto del tipo; cambia de signo sin 2012-2013", lit("V18-B5-E8", 1, True)),
    ("Grandes tenedores", "Transversal municipal con efectos de provincia", "V18-E10-A1", pj("e10", "E10-A1"), "ASOCIACIÓN", "% del alquiler por pp de cuota; q de BY", "sin magnitud comparable"),
    ("Renta (corto plazo)", "Dinámica nacional sin cointegración", "V18-F1-R1", None, "ASOCIACIÓN", "elasticidad de impacto del precio real a la renta", "—"),
    ("Ayudas a la demanda", "Sin datos de beneficiarios", None, None, "NO ESTIMABLE", "faltan microdatos de perceptores", lit("V18-B5-E4", 2)),
    ("Oferta (elasticidad)", "IV con Bartik de empleo", None, None, "NO ESTIMABLE", f"F efectivo {n(c('V18-E5-R1-F'), 2)}: instrumento sin fuerza", lit("V18-B5-E5", 2)),
    ("Oferta nueva cercana", "Diferencias apiladas, València", None, None, "NO ESTIMABLE", f"MDE {n(c('V18-E6-R1'), 3)}: pocas secciones tratadas", lit("V18-B5-E6", 2)),
    ("Compradores no residentes", "Shift-share por origen", None, None, "NO ESTIMABLE", "menos de 10 choques efectivos", lit("V18-B5-E9", 1, True)),
    ("Recargo a las vacías", "Sin datos de aplicación", None, None, "NO ESTIMABLE", "falta el registro municipal del recargo", "—"),
    ("Vivienda protegida", "IV provincial 2002-2024", None, None, "NO ESTIMABLE", f"F {n(est_json('e12', 'E12-A1', 'F'), 1)} y potencia insuficiente; en el valor tasado, +{n(c('V18-E12-A2'))} % con F {n(est_json('e12', 'E12-A2', 'F'), 1)} (asociación); con 2025, +{n(c('V19-K31-E12-A2'))} %", "—"),
]


def forest(k):
    v, lo, hi = c(k), c(k, "min"), c(k, "max")
    m = max(abs(lo), abs(hi), abs(v)) * 1.08
    pos = lambda q: f"{50 + 50 * q / m:.1f}%"
    return f'<span class="fo"><i class="ci" style="left:{pos(lo)};width:calc({pos(hi)} - {pos(lo)})"></i><i class="pt" style="left:{pos(v)}"></i></span>'


def fmt_est(k):
    v, lo, hi = c(k), c(k, "min"), c(k, "max")
    d = 3 if max(abs(v), abs(lo), abs(hi)) < 0.1 else 2 if max(abs(v), abs(hi)) < 10 else 1
    return f"{n(v, d)} <small>[{n(lo, d)}; {n(hi, d)}]</small>"


filas_e = []
for fac, dis, k, pv, cl, nota, li in DIS:
    if k:
        g_ = forest(k)
        est = fmt_est(k)
    else:
        g_ = '<span class="fo vac">no se estima</span>'
        est = "—"
    pt = "—" if pv is None else ("&lt; 0,001" if pv < 0.001 else n(pv, 3))
    filas_e.append(f'<tr><td><b>{e(fac)}</b><small>{e(dis)}</small></td><td class="fc">{g_}</td><td>{est}<small>{e(nota)}</small></td><td>{pt}</td>'
                   f'<td><span class="cs {CLASE[cl]}">{e(cl.capitalize())}</span></td><td>{e(li)}</td></tr>')
CUENTA = {k: sum(1 for x in DIS if x[4] == k) for k in CLASE}
pagina("", "Anexo técnico · Lo que mide la econometría",
       "Catorce diseños pre-registrados frente a la literatura: ninguno identifica un efecto en España y solo los topes de Cataluña dan una señal sugestiva",
       '<table class="fr"><thead><tr><th>Factor y diseño</th><th>Estimación propia e IC95 (centro = 0)</th><th>Valor [IC95] y unidad</th><th>p ajustado</th><th>Clase</th><th>Literatura (magnitud)</th></tr></thead><tbody>'
       + "".join(filas_e) + "</tbody></table>",
       F(["repo", "docfinal", "glo2020", "mgm2023", "go2013", "mense"], "V18-E*, V18-F1-R1, V18-B5-E*, V19-K31-E12-A2; p ajustado: output/v18/estimacion/*/resultado.json",
         "Clases del pre-registro de V18: IDENTIFICADO (diseño creíble que supera todas las pruebas), SUGESTIVO (alguna prueba débil no decisiva), ASOCIACIÓN (sin identificación), NO CONCLUYENTE (nulo que supera las pruebas), "
         "NO ESTIMABLE (faltan datos, fuerza o potencia, decidido antes de ver el resultado). p ajustado por Holm dentro de cada familia (BY en grandes tenedores); el BVAR y la renta se informan con bandas. "
         "Cada fila usa su propia escala: el gráfico solo enseña si el intervalo cruza el cero."), "econometria")

orden_m = [("AR(4), línea base", "V8-OOS-c-ar4-rmse", "c3"), ("AR con factores", "V8-OOS-c-ar_fc-rmse", "c1"), ("BVAR estructural", "V8-OOS-c-bvar_m2-rmse", "c1"), ("ECM de largo plazo (v1)", "V8-OOS-c-ecm_v1-rmse", "c2")]
rm = barras([(et, c(k), cl) for et, k, cl in orden_m], 2.9, fmt=lambda v: n(v, 2), marca=c("V8-OOS-c-ar4-rmse"), marca_txt="AR(4)")
votos = ""
for mk_, et in (("c", "Compra"), ("a", "Alquiler")):
    votos += f'<div class="vr"><span>{et}</span>'
    for p_, per_, _ in CICLOS:
        vv = int(c(f"V8-VOTOS-{mk_}-{p_}"))
        fac = CK.loc[f"V8-VOTOS-{mk_}-{p_}", "indicador"].split(": ")[-1].split(" (")[0]
        votos += f'<span class="vc v{vv}" title="{e(fac)}"><b>{vv}/4</b><small>{e(fac)}</small></span>'
    votos += "</div>"
votos = '<div class="vg"><div class="vr vh"><span></span>' + "".join(f"<span>{per_}</span>" for _, per_, _ in CICLOS) + "</div>" + votos + "</div>"
FJ = json.loads((EST / "f_conjunto" / "resultado.json").read_text(encoding="utf-8"))["p_ajustado"]["valores"]
pagina("", "Anexo técnico · Lo que mide la econometría",
       "Los modelos de conjunto no encuentran una relación de largo plazo, ninguno predice mejor que una autorregresión simple y ningún factor se puede designar como el mayor en ningún periodo",
       f'<div class="two"><div class="ex"><h4>Error de predicción fuera de muestra del precio real (RMSE, pp por trimestre; menor es mejor)</h4>{rm}'
       f'<h4 style="margin-top:20px">Votos al factor más votado, de cuatro métodos (la regla pre-registrada exige tres)</h4>{votos}</div>'
       f'<ul class="so"><li><b>Largo plazo.</b> Ninguna de las {len(FJ)} especificaciones de cointegración rechaza su ausencia tras Holm (la más cercana, p = {n(min(FJ.values()), 3)}). Por eso no se publica una elasticidad de largo plazo ni una medida propia de sobrevaloración; '
       f'a corto plazo, la elasticidad del precio a la renta es {n(c("V18-F1-R1"), 2)} ({n(c("V18-F1-R1", "min"), 2)} a {n(c("V18-F1-R1", "max"), 2)}).</li>'
       f'<li><b>Predicción.</b> El AR(4) no es superado; el ECM es peor de forma significativa (p de Holm {n(c("V8-OOS-c-ecm_v1-pholm"), 3)}). Por provincias, el mejor modelo reduce el error de la base más exigente un {n(100 * (1 - c("K1-RATIO-PROV_PRECIO_ANUAL")))} % en el precio anual, y en municipios no la mejora.</li>'
       f'<li><b>Atribución.</b> Con restricciones de signo (C3s), en ninguno de los diez casos se designa un factor; desde 2022 quedan {n(c("V8-QNA-pp-c-P5"), 1)} pp sin atribuir ({n(c("V8-QNA-pp-c-P5", "min"), 1)} a {n(c("V8-QNA-pp-c-P5", "max"), 1)}).</li></ul></div>',
       F(["repo", "docfinal", "bde_si"], "V8-OOS-c-*, V8-VOTOS-*, V8-QNA-pp-c-P5, V18-F1-R1, K1-RATIO-PROV_PRECIO_ANUAL; cointegración: output/v18/estimacion/f_conjunto/resultado.json; reestimación: output/v19/reestimacion/comparacion.csv",
         "Validación temporal en bloques con embargo y la misma muestra para todos los modelos; contraste de Diebold-Mariano frente al AR(4). Métodos que votan: SVAR con restricciones de signo, dominancia, LP-IV y contabilidad hogares-viviendas (V8). "
         f"Actualización de diciembre de 2026 (V19 K31): con los datos publicados hasta 2026T3 (2025 en los anuales) se reestimaron los diseños con datos nuevos; cambian {K31_N} de {K31_T} cifras y ninguna de clase. "
         "El valor tasado del MIVAU, los choques monetarios del BCE y el empleo provincial de Eurostat no tienen edición nueva, así que el precio, el BVAR y la oferta no cambian. "
         "Con datos posteriores al corte, las 12 pruebas selladas de V15 y V18 quedan cerradas sin evaluar: ningún diseño puede ya pasar a efecto causal (C3) con estos datos."))

pasos = [("Pregunta y diseño antes de los datos", "Cada diseño, sus pruebas y la regla de clasificación se fijan antes de estimar (pre-registros de V9, V15 y plan de replicación de V18); lo posterior se marca."),
         ("Muestra sellada", "Diez provincias y el último año quedan reservados para una evaluación única (src/holdout.py registra cada acceso); Madrid se abrió por decisión del autor."),
         ("Herramientas validadas", f"Cada estimador de panel o de inferencia se prueba antes por Monte Carlo con el proceso generador del proyecto (p. ej., cobertura del IC95 del DFE: {n(c('V71-S3-MC-DFE-A-cobertura'), 2)})."),
         ("Comparaciones múltiples", "Holm o Benjamini-Yekutieli en cada familia de contrastes; toda especificación probada queda registrada, también las que no salen."),
         ("Réplica y ataque", "Una réplica ciega reimplementa cada resultado desde su ficha, y un revisor adversario intenta romperlo antes de clasificarlo."),
         ("Clasificación y capa", "Solo lo IDENTIFICADO o SUGESTIVO entra en una magnitud; nada por debajo de efecto usa lenguaje causal; la predicción nunca se lee como causa.")]
flow = '<ol class="flow">' + "".join(f"<li><b>{e(t)}</b><span>{e(d)}</span></li>" for t, d in pasos) + "</ol>"
lad = [("Entra en el texto como hecho", "C1 (dos fuentes oficiales) y C2 (cotas con supuestos explícitos)", "Producción, hogares, crédito, concentración"),
       ("Entra rotulado como calibración", "C4 con supuestos de la literatura o del sector, dichos en el pie", "Coste de producir, calendario de la brecha, contabilidad de la subida"),
       ("Entra como magnitud", f"Estimación propia IDENTIFICADA o SUGESTIVA ({CUENTA['IDENTIFICADO'] + CUENTA['SUGESTIVO']} de {len(DIS)}) o magnitud de la literatura revisada", "Topes (sugestivo); oferta nueva, tipos, ITP (literatura)"),
       ("Se muestra, sin causa", f"ASOCIACIÓN ({CUENTA['ASOCIACIÓN']}) y NO CONCLUYENTE ({CUENTA['NO CONCLUYENTE']})", "Turísticos en Barcelona, grandes tenedores, inmigración"),
       ("Se descarta, con su motivo", f"NO ESTIMABLE ({CUENTA['NO ESTIMABLE']}), instrumentos débiles, SHAP y predicciones como causa, cifras de una sola fuente", f"Shift-share de inmigración (F {n(c('V9-D4-tasado-ampliacion-F'), 1)}); turismo por SHAP; de {int(c('V8-M0-coef'))} coeficientes de V8, {int(c('V8-M0-cumplen'))} cumplen")]
ld = "".join(f'<div class="ld l{i}"><h3>{e(a_)}</h3><p>{e(b_)}</p><small>{e(c_)}</small></div>' for i, (a_, b_, c_) in enumerate(lad))
pagina("", "Anexo técnico · Lo que mide la econometría",
       "Método y criterio de inclusión: solo entra lo que sobrevive al pre-registro, la muestra sellada y la corrección por comparaciones múltiples; lo demás se dice y se explica por qué no entra",
       f'<div class="two"><div class="ex"><h4>Cómo se llega a una cifra</h4>{flow}</div><div><h4>Qué entra en este informe y cómo</h4><div class="lad">{ld}</div></div></div>',
       F(["repo", "docfinal"], "V71-S3-MC-DFE-A-cobertura, V9-D4-tasado-ampliacion-F, V8-M0-coef, V8-M0-cumplen",
         "Escala de evidencia del proyecto: CAUSAL > ASOCIACIÓN ROBUSTA > EXPLORATORIO > DESCRIPTIVO. Detalle de cada diseño, prueba y desviación en el documento técnico (partes V y VI) y en docs/v18."), "metodo-econ")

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
pagina("", "Fuentes", "Fuentes numeradas, ordenadas por autoridad",
       f'<div class="refs">{"".join(grupos[:mitad])}</div>',
       "Cada número entre corchetes de los pies de página enlaza aquí. Las referencias académicas tienen el DOI comprobado en Crossref y el cuartil de Scimago (en su caso, SJR 2025 como aproximación rotulada).", "fuentes")
pagina("", "Fuentes", "Fuentes (continuación) y método",
       f'<div class="refs">{"".join(grupos[mitad:])}</div>'
       '<div class="three"><div><h3>1. Este informe ejecutivo</h3><p>La respuesta, el hilo conductor y un gráfico por mensaje, con la fuente y el identificador de cada cifra.</p></div>'
       '<div><h3>2. Documento técnico</h3><p>Documento final del proyecto: métodos, réplicas, auditoría de medidas y del discurso público, fe de erratas.</p></div>'
       '<div><h3>3. Anexo y repositorio</h3><p>Cada cifra se reproduce sin red con make desde datos oficiales. Método de esta ampliación: docs/v19/metodologia.md.</p></div></div>',
       "Autor: Borja Romero, economista (firma individual, independiente). Generado por src/v19/informe_ejecutivo.py desde output/v5/cifras_clave.csv, output/v19 y output/v18. Versión preliminar del 6 de diciembre de 2026.",
       "metodo")

nav = [("entrar", "Lo que cuesta"), ("resumen", "Resumen"), ("encuadre", "Cómo leer"), ("historia", "I. Qué ha pasado"), ("ciclos", "Épocas"), ("europa", "Europa"), ("porque", "II. Por qué"),
       ("hogares", "Hogares"), ("donde", "III. Dónde"), ("concentra", "Empleo"), ("madrid", "Madrid"), ("barrios", "Barrios"), ("suelo", "Suelo"),
       ("funciona", "IV. Qué funciona"), ("debate", "Debate"), ("medidas", "Medidas"), ("cuando", "V. Hasta cuándo"), ("flujo", "Llegadas"), ("largo", "Largo plazo"), ("contraste", "Instituciones"),
       ("econometria", "Econometría"), ("confianza", "Confianza"), ("fuentes", "Fuentes")]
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
.two{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(0,1fr);gap:clamp(20px,3vw,44px);align-items:start}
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
.pk .big{margin:2px 0 0;font-size:30px;font-weight:600;line-height:1.1;color:var(--ink)}.pk .bl2{margin:2px 0 8px;font-size:13px;color:var(--mut);line-height:1.35}
.pk .bx{margin:0;padding-top:8px;border-top:1px solid var(--ln);font-size:13.5px;line-height:1.4}
.hm{table-layout:fixed;font-size:14px}.hm th,.hm td{padding:7px 8px;text-align:center}.hm thead th{font-size:13.5px}.hm thead th small{display:block;font-weight:400;color:var(--mut);font-size:12px}
.hm tbody th{text-align:left;font-weight:500;width:28%;border-bottom:1px solid var(--ln);color:var(--ink)}.hm td{background:rgba(var(--c),var(--a));font-weight:600;font-variant-numeric:tabular-nums}
:root:not([data-theme=light]) .hm td{background:light-dark(rgba(var(--c),var(--a)),rgba(var(--c),calc(var(--a) * .5)))}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]) .hm td[style*="10,34,64"]{background:rgba(93,143,204,calc(var(--a) * .6))}}
:root[data-theme=dark] .hm td[style*="10,34,64"]{background:rgba(93,143,204,calc(var(--a) * .6))}
.hm td[style*="--a:0.6"],.hm td[style*="--a:0.7"],.hm td[style*="--a:0.8"]{color:#fff}
.three.t2{margin-top:16px}.three.t2 p{font-size:14.5px}
.db{display:grid;gap:12px}.dbl{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:12.5px;color:var(--mut)}.dbl i{display:inline-block;width:12px;height:12px;margin-right:6px;vertical-align:-1px}
.dbl i.es,.dbt i.es{background:var(--cyan);border-radius:50%}.dbl i.me{border-left:3px solid var(--ink);width:3px}.dbl i.p7{border-left:3px dashed var(--g1);width:3px}
.dbr{display:grid;grid-template-columns:minmax(0,14em) minmax(0,1fr) 4.6em;grid-template-rows:auto auto;gap:0 12px;align-items:center}
.dbn{font-size:13.5px;line-height:1.25;grid-row:span 2}.dbr b{font-size:15px;font-weight:600;text-align:right}.dbr small{grid-column:2/4;font-size:11.5px;color:var(--mut)}
.dbt{position:relative;height:20px;background:var(--g3)}.dbt i{position:absolute;top:-3px;bottom:-3px}.dbt i.me{border-left:3px solid var(--ink)}.dbt i.p7{border-left:3px dashed var(--g1)}
.dbt i.z{border-left:1px solid var(--g1);top:0;bottom:0}.dbt i.es{top:2px;bottom:auto;width:16px;height:16px;transform:translateX(-50%);z-index:1;box-shadow:0 0 0 2px var(--pg)}
.cls.c3x{grid-template-columns:repeat(3,minmax(0,1fr))}.cl .bn{margin:2px 0 0;font-size:24px;font-weight:600;line-height:1.15;color:var(--ink)}.cl .bnl{margin:0 0 6px;font-size:12.5px;color:var(--mut);line-height:1.3}
.cl p:last-child{font-size:13.5px}
.dfx{margin-bottom:14px}.dfr{display:grid;grid-template-columns:minmax(0,16em) minmax(0,1fr) 9em;gap:12px;align-items:center;font-size:14px;margin-bottom:6px}
.dft{position:relative;height:18px;border-bottom:1px solid var(--g2)}.dft .rgb{position:absolute;top:5px;height:8px;background:var(--g2)}.dft .pt{position:absolute;top:1px;width:14px;height:14px;border-radius:50%;background:var(--cyan);transform:translateX(-50%)}
.dft .pt.o{background:var(--pg);border:3px solid var(--nv)}.dfr b{font-weight:600;text-align:right;font-size:13.5px}.dfr.ax .dft{border:0;height:14px}.dfr.ax em{position:absolute;font-style:normal;font-size:12px;color:var(--mut);transform:translateX(-50%)}
.fr{font-size:13px}.fr th{font-size:12.5px}.fr td{padding:6px 8px;vertical-align:middle}.fr td small{display:block;color:var(--mut);font-size:11.5px;line-height:1.3}.fr td b{font-weight:600}
.fr .fc{width:20%}.fo{position:relative;display:block;height:16px;background:linear-gradient(var(--g1),var(--g1)) 50% 0/1px 100% no-repeat}
.fo .ci{position:absolute;top:6px;height:4px;background:var(--nv)}.fo .pt{position:absolute;top:2px;width:12px;height:12px;border-radius:50%;background:var(--cyan);transform:translateX(-50%)}
.fo.vac{background:none;font-size:12px;color:var(--mut);text-align:center;height:auto}
.cs{display:inline-block;font-size:11.5px;font-weight:600;padding:1px 6px;border:1.5px solid currentColor;white-space:nowrap}.cs.id{color:var(--nv)}.cs.su{color:var(--mat)}.cs.as{color:var(--g1)}.cs.nc{color:var(--eng)}.cs.ne{color:var(--mut);border-style:dashed}
.vg{display:grid;gap:4px}.vr{display:grid;grid-template-columns:5.5em repeat(5,minmax(0,1fr));gap:4px;align-items:stretch;font-size:13px}.vr>span:first-child{align-self:center;font-weight:600}
.vh span{font-size:12px;color:var(--mut);text-align:center}.vc{border:1px solid var(--ln);padding:4px 6px;text-align:center;line-height:1.2}.vc b{display:block;font-size:15px}.vc small{font-size:11px;color:var(--mut)}
.vc.v2{background:var(--g3)}
.flow{list-style:none;margin:0;padding:0;counter-reset:f;display:grid;gap:8px}.flow li{counter-increment:f;display:grid;grid-template-columns:2em minmax(0,1fr);gap:2px 10px;border:1px solid var(--ln);padding:8px 10px;position:relative}
.flow li::before{content:counter(f);grid-row:span 2;font-size:20px;font-weight:600;color:var(--cyan)}.flow b{font-size:14.5px;color:var(--nv)}.flow span{font-size:13.5px;line-height:1.4}
.lad{display:grid;gap:8px}.ld{border-left:6px solid var(--nv);padding:8px 12px;background:var(--g3)}.ld h3{margin:0;font-size:14.5px;color:var(--nv)}.ld p{margin:2px 0;font-size:13.5px}.ld small{font-size:12px;color:var(--mut)}
.ld.l1{border-color:#3E6A9E}.ld.l2{border-color:var(--cyan)}.ld.l3{border-color:var(--g2)}.ld.l4{border-color:#C8553D}
.hus{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.hu{border-top:4px solid var(--cyan);background:var(--g3);padding:14px 16px}
.hu b{display:block;font-size:40px;font-weight:600;line-height:1.05;color:var(--nv)}.hu p{margin:6px 0 4px;font-size:15px;line-height:1.35}.hu small{font-size:12.5px;color:var(--mut)}
.hux{margin:18px 0 0;font-size:17px;line-height:1.5;max-width:80ch;border-left:4px solid var(--nv);padding-left:14px}
html{scroll-padding-top:64px}
.so li,.so>li{font-size:16px;line-height:1.45}
.lead{font-size:17px;line-height:1.5;max-width:80ch;margin:0 0 14px}
.full{flex:1;display:flex;flex-direction:column;justify-content:center}
.row3{list-style:none;margin:12px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.row3 li{border-top:3px solid var(--cyan);padding-top:8px;font-size:14.5px;line-height:1.4}
.maps2{display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:start}.maps3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;align-items:start}
.mapa{margin:0}.mapa svg{width:100%;height:auto;display:block;max-height:118mm}.mapa svg path:hover{stroke:var(--navy);stroke-width:1.2}
.mley{font-size:11px;color:var(--mut);line-height:1.35;margin-top:4px;display:flex;flex-wrap:wrap;gap:2px 12px}
.mley b{display:block;width:100%;color:var(--nv);font-size:12px;margin-bottom:2px;font-weight:600}
.mley span{display:inline-flex;align-items:center;gap:4px}.mley i{display:inline-block;width:12px;height:12px;border-radius:2px;flex:none}
.mley i.rs{background:repeating-linear-gradient(45deg,#C9CED5 0 3px,#fff 3px 5px)}
.mrot{font:600 10px "IBM Plex Sans",system-ui,sans-serif;fill:#0A2240;paint-order:stroke;stroke:#fff;stroke-width:3px;text-anchor:middle}
.lg1{justify-content:center;margin-top:6px}
.ep{width:100%;border-collapse:collapse;font-size:15px}.ep th,.ep td{padding:9px 10px;border-bottom:1px solid var(--ln);text-align:left;vertical-align:middle}
.ep thead th{font-size:16px;color:var(--nv)}.ep thead small,.ep tbody th small{display:block;font-weight:400;color:var(--mut);font-size:12.5px}
.ep tbody th{font-weight:500;width:30%}.ep td i{display:block;height:14px;background:var(--nv);margin-bottom:4px}.ep td i.neg{background:#B4462E}.ep td b{font-size:17px}
.waf{display:grid;grid-template-columns:repeat(20,minmax(0,1fr));gap:4px;max-width:560px}.waf i{aspect-ratio:1;border-radius:2px}
.w1{background:var(--nv)}.w2{background:#6FA9D6}.w3{background:#A9B3BF}
.wl{display:grid;gap:8px;margin-top:14px;font-size:15px}.wl span{display:flex;gap:8px;align-items:baseline}.wl i{width:14px;height:14px;border-radius:2px;display:inline-block;flex:none}.wl b{font-size:20px;min-width:1.6em}
.cap2{display:grid;gap:5px;font-size:13px}.c2l{display:flex;gap:16px;color:var(--mut);margin-bottom:4px}.c2l i{display:inline-block;width:12px;height:12px;margin-right:5px;vertical-align:-1px}
.c2r{display:grid;grid-template-columns:12em minmax(0,1fr) 3.4em;gap:8px;align-items:center}.c2r.es{font-weight:600}.c2t{display:grid;gap:2px}.c2t i{display:block;height:7px}
.cap2 i.a{background:#A9B3BF}.cap2 i.b{background:var(--nv)}.c2r.es i.b{background:var(--cyan)}.c2r b{text-align:right}
.lps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;flex:1;align-content:center}.lp{border-top:4px solid var(--cyan);background:var(--g3);padding:16px 18px}
.lpn{font-size:34px;font-weight:600;color:var(--cyan);line-height:1}.lp h3{font-size:19px;margin:6px 0 8px;color:var(--nv)}.lp p{font-size:15px;line-height:1.45;margin:0 0 10px}.lp .lpx{color:var(--mut);font-size:14px}
.glos{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:30px}.glos dl{margin:0;display:grid;gap:12px}.glos dt{font-weight:600;color:var(--nv);font-size:16px}.glos dd{margin:2px 0 0;font-size:15px}
.esc2 h3{margin:0 0 8px;font-size:16px;color:var(--nv)}.esc2 ul{margin:0 0 12px;padding-left:18px;font-size:15px}.esc2 li{margin-bottom:6px}.esc2 p{font-size:14px;color:var(--mut)}
@media(max-width:900px){.maps2,.maps3,.row3,.lps,.glos{grid-template-columns:minmax(0,1fr)}.c2r{grid-template-columns:8em minmax(0,1fr) 3em}}
@media(max-width:1100px){.trk{display:none}.kl{grid-template-columns:repeat(3,minmax(0,1fr))}.cls.c3x{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:900px){.two,.tree{grid-template-columns:minmax(0,1fr)}.ramas{border-left:0;padding-left:0;margin-top:10px}.rama::before{display:none}
.rama{grid-template-columns:2em minmax(0,1fr)}.rama ul{grid-column:2}.kl{grid-template-columns:repeat(2,minmax(0,1fr))}.scr{grid-template-columns:minmax(0,1fr)}.scr>div{border-left:0;border-top:1px solid #2C4A70}
.esc dl{grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:row}.refs{columns:1}
.fr thead{display:none}.fr tr{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 10px;padding:8px 0;border-bottom:1px solid var(--ln)}.fr td{border:0;padding:0}
.fr td:first-child{grid-column:1/3}.fr .fc{width:auto;grid-column:1/3}.fr td:nth-child(3){grid-column:1}.fr td:nth-child(4)::before{content:"p aj. ";color:var(--mut)}.fr td:nth-child(6){grid-column:1/3;font-size:12px;color:var(--mut)}.fr td:nth-child(6)::before{content:"Literatura: "}
.hm{font-size:12px}.hm th,.hm td{padding:5px 3px}.hm tbody th{width:30%}}
@media(max-width:600px){.kl,.mat,.three,.cover .kpis{grid-template-columns:minmax(0,1fr)}.br{grid-template-columns:minmax(0,1fr)}.bl{font-size:13px}
.mk{left:0;width:100%}.dr{grid-template-columns:7em minmax(0,1fr) 2.6em}.cls.c3x{grid-template-columns:minmax(0,1fr)}
.dbr{grid-template-columns:minmax(0,1fr) 4.6em}.dbn{grid-row:auto;grid-column:1/3}.dbr small{grid-column:1/3}.dfr{grid-template-columns:minmax(0,1fr) 7.5em}.dfr>span:first-child{grid-column:1/3}.dfr.ax>span:first-child{display:none}
.vr{grid-template-columns:4.2em repeat(5,minmax(0,1fr));font-size:11px}.vc small{display:none}.hm thead th span{display:none}.hm thead th small{font-size:10.5px;color:var(--ink)}
.dots .band{left:calc(7em + 10px + (100% - 7em - 2.6em - 20px) * .375);width:calc((100% - 7em - 2.6em - 20px) * .25)}
.axl{left:calc(7em + 10px + (100% - 7em - 2.6em - 20px) * var(--p))}
.rr{grid-template-columns:minmax(0,1fr) 5em}.rr .rn{grid-row:auto;grid-column:1/3}.rr small{grid-column:1/3}
.ci,.cia{grid-template-columns:minmax(0,1fr) 3.6em}.ci>span:first-child{grid-column:1/3}.cia>span:first-child{display:none}.cia .ct{grid-column:1}
.ar,.aax{grid-template-columns:minmax(0,1fr)}.hus{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.hu b{font-size:28px}.hux{font-size:15px}.aax>span:first-child{display:none}.esc dl{grid-template-columns:minmax(0,1fr)}
table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--ln)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:7.5em;text-align:start;white-space:normal}
.stack td::before{content:attr(data-l);float:inline-start;width:7em;margin-inline-start:-7.5em;color:var(--mut)}.cols{height:260px}.hl span{font-size:11px;max-width:70%;text-align:right}}
@page{size:297mm 210mm;margin:0}
@media print{:root{color-scheme:light}body{background:#fff;font-size:15px;-webkit-print-color-adjust:exact;print-color-adjust:exact}nav.toc{display:none}main{padding:0}
.cover{height:210mm;padding:28mm 18mm 0;break-after:page}.cover h1{font-size:50px}.cover p{font-size:17px}.kpis b{font-size:42px!important}.kpis span{font-size:15px}
.pg{width:297mm;height:210mm;max-width:none;margin:0;border:0;padding:10mm 14mm 7mm;break-after:page;break-inside:avoid;overflow:hidden;display:flex;flex-direction:column}
.pg:last-child{break-after:auto}.trk{display:flex!important}.two{grid-template-columns:minmax(0,1.9fr) minmax(0,1fr)!important}.two.w{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr)!important}.tree{grid-template-columns:minmax(0,15em) minmax(0,1fr)!important}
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
.cl h3{font-size:13.5px;margin:4px 0 1px}.cl p{font-size:11.5px;line-height:1.35}.cl p:last-child{font-size:11.5px}.cl .bn{font-size:20px}.cl .bnl{font-size:10.5px;margin-bottom:3px}.cls{gap:7px}.cl{padding:6px 10px}.vd{font-size:11px;padding:1px 6px}.refs{font-size:10px;line-height:1.3}.refs li{margin-bottom:1px}.refs h3{margin:4px 0 2px}
.cls.c3x{grid-template-columns:repeat(3,minmax(0,1fr))!important}.pk .big{font-size:30px}.pk .bx{font-size:13px}
.pg>.two{flex:1;align-items:center}.pg>.two>.ex>.fig:first-child:nth-last-child(2){min-height:118mm!important}.cols{height:112mm}
.bars{gap:15px}.bt{height:40px}.bl,.bt b{font-size:15.5px}.stk{height:110px}.stk i{font-size:20px}.lg{font-size:15px}.cis{gap:26px}.ci{font-size:15px}.ct{height:26px}
.acc{gap:18px}.at{height:44px}.an{font-size:15px}
.hm{font-size:14px}.hm th,.hm td{padding:6px 8px}.three.t2 p{font-size:14px}
.dbr{grid-template-columns:minmax(0,14em) minmax(0,1fr) 4.6em!important}.dbn{grid-row:span 2!important;grid-column:auto!important}.dbr small{grid-column:2/4!important}.db{gap:9px}
.dfr{grid-template-columns:minmax(0,16em) minmax(0,1fr) 9em!important}.dfr>span:first-child{grid-column:auto!important}.dfr.ax>span:first-child{display:block!important}
.fr thead{display:table-header-group!important}.fr tr{display:table-row!important}.fr td{display:table-cell!important;padding:3px 7px!important;border-bottom:1px solid var(--ln)!important}.fr td::before{content:none!important}
.fr{font-size:11px;line-height:1.25}.fr td small{font-size:9.5px;line-height:1.2}.fr td{padding:2px 6px!important}.fr th{font-size:10.5px;padding:3px 6px}.cs{font-size:10px}.fo{height:12px}.fo .ci{top:4px}.fo .pt{top:0;width:11px;height:11px}
.vr{grid-template-columns:5.5em repeat(5,minmax(0,1fr))!important;font-size:12px}.vc small{display:block!important}
.hus{grid-template-columns:repeat(3,minmax(0,1fr))!important;flex:1;align-content:center}.hu b{font-size:46px}.hu{padding:16px 18px}table.stack{font-size:12.5px}.flow li{padding:6px 10px}.flow span{font-size:12.5px}.ld{padding:6px 10px}.ld p{font-size:12.5px}
.full{flex:1}.full .mapa svg{max-height:112mm}.maps3 .mapa svg{max-height:100mm}.two.w .mapa svg{max-height:100mm}
.row3 li{font-size:13.5px}.so li{font-size:15.5px}.lead{font-size:16px}.ep{font-size:14.5px}.ep th,.ep td{padding:8px 10px}
.pg>.two.w{flex:1;align-items:center}
.maps2{grid-template-columns:1fr 1fr!important}.maps3{grid-template-columns:1fr 1fr 1fr!important}.row3{grid-template-columns:repeat(3,minmax(0,1fr))!important}.lps{grid-template-columns:repeat(3,minmax(0,1fr))!important}.glos{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)!important}.c2r{grid-template-columns:11em minmax(0,1fr) 3em!important}.cap2{font-size:11px;gap:1px}.c2t i{height:5px}.c2l{font-size:11px}}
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


def movil() -> str:
    """Versión corta para móvil: siete pantallas con la respuesta, cada cifra de cifras_clave y su fuente."""
    def barra(et, v, mx, cl, txt):
        return f'<div class="mb"><span>{e(et)}</span><i class="{cl}" style="width:{100 * v / mx:.0f}%"></i><b>{e(txt)}</b></div>'
    pant = [
        ("La respuesta", "Faltan viviendas donde se concentra el empleo",
         f'<div class="mk3"><div><b>{n(c("V19-P7-HOGARES-POR-VIVIENDA-2021-2025"), 1)}</b><span>hogares nuevos por cada vivienda terminada</span></div>'
         f'<div><b>{n(c("V19-P5-CUOTA-POB-6AREAS"))} %</b><span>de la población nueva, en seis áreas urbanas</span></div>'
         f'<div><b>×{n(c("V19-P1-PROD-CIERRE-2041") / PROD, 1)}</b><span>la producción actual para cerrar la brecha en 2041</span></div></div>'
         '<p>No hay un culpable único ni una solución única. Construir a precio de mercado funciona donde el precio cubre el coste; donde no, pesan la vivienda pública, la rehabilitación y el parque existente.</p>',
         "INE; MIVAU; Atlas de las Áreas Urbanas"),
        ("Lo que cuesta entrar", "Tener 30 años en 2026",
         f'<div class="mk3"><div><b>{n(c("V10-ATL-A11"), 1)} %</b><span>de 30 a 34 años vive con sus padres ({n(c("V10-ATL-A10"), 1)} % en 2018)</span></div>'
         f'<div><b>{n(c("V10-ATL-D1"))} %</b><span>de la renta de una persona para alquilar 80 m² (provincia mediana)</span></div>'
         f'<div><b>{n(c("V10-ATL-A1"), 1)} %</b><span>de los inquilinos de mercado dedica más del 40 % de su renta</span></div></div>'
         '<p>Para quien ya tiene vivienda el problema apenas se nota. El problema es entrar.</p>', "INE, ECV; MIVAU; Banco de España"),
        ("Por qué", "Se forman tres hogares por cada vivienda que se termina",
         barra("Hogares nuevos al año", HOG_ANUAL, HOG_ANUAL, "c1", mil(HOG_ANUAL)) + barra("Viviendas terminadas al año", PROD, HOG_ANUAL, "c3", mil(PROD))
         + barra("Terminadas al año en 2005-2007", BOOM, BOOM, "c2", mil(BOOM))
         + '<p>Toda la población nueva viene de la migración, y el envejecimiento añade hogares más pequeños. Es contabilidad: ningún grupo explica por sí solo la subida.</p>',
         "INE, Estadística Continua de Población; MIVAU, fin de obra"),
        ("Dónde", "Seis áreas urbanas se llevan la mayor parte de la demanda",
         barra("Población nueva", c("V19-P5-CUOTA-POB-6AREAS"), 100, "c1", f'{n(c("V19-P5-CUOTA-POB-6AREAS"))} %')
         + barra("Viviendas nuevas", c("V19-P5-CUOTA-VIV-6AREAS"), 100, "c3", f'{n(c("V19-P5-CUOTA-VIV-6AREAS"))} %')
         + barra("Solares disponibles", c("V19-P5-CUOTA-SOLARES-6AREAS"), 100, "c3", f'{n(c("V19-P5-CUOTA-SOLARES-6AREAS"))} %')
         + '<p>Madrid, Barcelona, Sevilla, Málaga, Valencia y Alicante-Elche. El suelo no se ha agotado en España, pero escasea en los polos de empleo y tarda de 10 a 15 años en convertirse en viviendas.</p>',
         "MIVAU, Atlas de las Áreas Urbanas y SIU; INE; Catastro"),
        ("Lo que no es", "Los culpables únicos no resisten los datos",
         f'<ul class="mm"><li><b>Burbuja como la de 2007:</b> el crédito está en el {n(c("V17-B5-CREDITO-PIB"))} % del PIB (máximo: {n(c("V19-P7-CREDITO-PIB-PICO"))} %).</li>'
         f'<li><b>La inmigración:</b> mueve la población y los hogares, pero culpar a un grupo no tiene base.</li>'
         f'<li><b>Los pisos turísticos:</b> su aumento equivale al {n(c("V17-AUD-DP-TUR-NAC-AUMENTO-2020-2024"), 1)} % del alquiler; pesan en barrios, no en el país.</li>'
         f'<li><b>Los fondos:</b> los titulares de más de diez viviendas tienen el {n(c("V17-AUD-OT-CAT-GT-PARQUE-2026"), 1)} % del parque; en Barcelona, mucho más.</li></ul>',
         "Banco de España; INE; Catastro"),
        ("Qué funciona", "El instrumento depende de si el precio cubre el coste",
         f'<div class="mk3"><div><b>{int(N_BANDA["alto"])} de {N_PROV}</b><span>provincias donde el precio cubre con holgura el coste: producir más y antes</span></div>'
         f'<div><b>{int(N_BANDA["bajo"])} de {N_PROV}</b><span>donde no lo cubre: parque existente, vivienda pública y ayudas a la renta</span></div></div>'
         '<p>Topes y ayudas alivian a quien los recibe, pero no crean vivienda. Ninguna medida tiene un efecto medido en España con un diseño que supere las pruebas.</p>',
         "MIVAU, valor tasado; Glaeser y Gyourko (2018)"),
        ("Hasta cuándo", "Sin casi triplicar la producción, la brecha sigue abierta en 2041",
         f'<div class="mk3"><div><b>{mill(c("V19-P1-BRECHA-2041-RITMO-ACTUAL"), 1)} M</b><span>viviendas sin cubrir en 2041 al ritmo actual</span></div>'
         f'<div><b>{int(c("V19-P1-CIERRE-X3"))}</b><span>año de cierre si la producción se triplica desde 2026</span></div>'
         f'<div><b>{n(c("V19-P1-CIERRE-X3-NO-CIERRA"))} %</b><span>de los escenarios en los que ni el triple cierra antes de 2041</span></div></div>'
         '<p><a href="index.html">Leer el informe completo, con cada cifra, su fuente y su enlace</a></p>', "INE, Proyección de Hogares; MIVAU"),
    ]
    sec = "".join(f'<section class="sc"><span class="n">{i + 1}/{len(pant)} · {e(k)}</span><h2>{e(t)}</h2>{b}<footer>Fuentes: {e(f_)}.</footer></section>'
                  for i, (k, t, b, f_) in enumerate(pant))
    css = """:root{color-scheme:light dark;--navy:#0A2240;--cyan:#0096D6;--bg:light-dark(#FFFFFF,#0B111A);--ink:light-dark(#14202E,#E6EAF0);--mut:light-dark(#5E6B7A,#9AA6B4);--nv:light-dark(#0A2240,#8DB3E0);--g3:light-dark(#E7EBF0,#26313F)}
*{box-sizing:border-box}html{scroll-snap-type:y mandatory}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 "IBM Plex Sans",system-ui,sans-serif}
.sc{min-height:100svh;scroll-snap-align:start;padding:28px 22px 22px;display:flex;flex-direction:column;justify-content:center;max-width:560px;margin:0 auto;border-bottom:1px solid var(--g3)}
.n{font-size:13px;color:var(--cyan);font-weight:600;letter-spacing:.04em;text-transform:uppercase}h2{font-size:28px;line-height:1.15;margin:8px 0 22px;color:var(--nv)}
.mk3{display:grid;gap:16px}.mk3 b{display:block;font-size:44px;line-height:1;font-weight:600}.mk3 span{font-size:15px;color:var(--mut)}
.mb{display:grid;grid-template-columns:1fr;gap:4px;margin-bottom:14px}.mb span{font-size:15px}.mb i{display:block;height:26px;background:var(--nv)}.mb i.c3{background:var(--cyan)}.mb i.c2{background:#A9B3BF}.mb b{font-size:18px}
:root:not([data-theme=light]) .mb i.c1{background:light-dark(var(--navy),#5D8FCC)}
p{margin:18px 0 0}.mm{padding-left:18px;margin:0}.mm li{margin-bottom:12px}a{color:var(--cyan);font-weight:600}footer{margin-top:auto;padding-top:20px;font-size:12px;color:var(--mut)}"""
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vivienda en España: el informe en siete pantallas</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&display=swap" rel="stylesheet">
<style>{css}</style></head><body><main>{sec}</main></body></html>
"""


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
<h1>Faltan viviendas donde está el trabajo. Para cerrar el hueco hay que casi triplicar la construcción, y lo que funciona cambia de una provincia a otra</h1>
<p>Qué ha pasado, por qué, dónde, qué funciona y hasta cuándo: cinco preguntas, explicadas para cualquier lector, con mapas de Europa, de España, del área de Madrid y de los barrios.</p>
<p>Borja Romero, economista. Versión preliminar. Cada cifra lleva su fuente con enlace y su identificador en el repositorio del proyecto. <a href="movil.html" style="color:#7FC6EE">Versión corta para móvil</a>.</p>
<div class="kpis">{kpis}</div></div></header>
<nav class="toc" aria-label="Secciones"><div class="scroll">{NAV}</div></nav>
<main>{"".join(P)}</main>
{JS_LINEAS.replace("__DATOS__", json.dumps(GRAF, ensure_ascii=False))}
</body></html>
"""
    (OUT / "index.html").write_text(doc, encoding="utf-8")
    (OUT / "movil.html").write_text(movil(), encoding="utf-8")
    print(f"informe ejecutivo: {len(P)} páginas -> {(OUT / 'index.html').relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
