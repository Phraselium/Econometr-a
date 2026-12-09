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
import math
import re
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


def mediana_ue(id_: str) -> float:
    """K34: la mediana de la UE-27 de una cifra CA-EU-*-nivel está en su cobertura («mediana X, RIC P25-P75»); min y max son P25 y P75."""
    return float(re.search(r"mediana ([0-9.]+)", str(CK.loc[id_, "cobertura"])).group(1))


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
        ("ine_padron", "INE. Estadística del Padrón Continuo: población por municipio, provincia y nacionalidad.", "https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736177012#_tabs-1254736194496"),
        ("ine_adrh", "INE. Atlas de Distribución de Renta de los Hogares (estadística experimental): renta por municipio y sección censal.", "https://www.ine.es/experimental/atlas/experimental_atlas.htm"),
        ("eu_migr", "Eurostat. Censo de 2001 por nacionalidad (cens_01rsctz) e inmigración por nacionalidad (migr_imm1ctz).", "https://ec.europa.eu/eurostat/databrowser/view/migr_imm1ctz/default/table"),
        ("incasol", "Generalitat de Catalunya, Incasòl. Fianzas de los contratos de alquiler por municipio (portal de datos abiertos, conjunto qww9-bvhh).", "https://analisi.transparenciacatalunya.cat/d/qww9-bvhh"),
        ("bcn_hut", "Ajuntament de Barcelona, Open Data BCN. Registro de viviendas de uso turístico (HUT), con coordenadas.", "https://opendata-ajuntament.barcelona.cat/"),
        ("ine_proh", "INE (2026). Proyección de Hogares 2026-2041. Nota de prensa de 17-06-2026; tabla 54562.", "https://www.ine.es/dyngs/Prensa/es/PROH20262041.htm"),
        ("ine_prop", "INE (2026). Proyecciones de Población 2026-2075: escenarios de sensibilidad (tabla 36652) y flujos de inmigración y emigración proyectados (tablas 36776 y 36777).", "https://www.ine.es/jaxiT3/Tabla.htm?t=36776"),
        ("ine_cnt", "INE. Contabilidad Nacional Trimestral: PIB nominal (tabla 67823) y deflactor del PIB (tablas 67821 y 67822). La renta de los hogares, de Eurostat (nasq_10_nf_tr).", "https://www.ine.es/jaxiT3/Tabla.htm?t=67823"),
        ("ine_ipv", "INE. Índice de Precios de Vivienda (tabla 80270).", "https://www.ine.es/jaxiT3/Tabla.htm?t=80270"),
        ("ine_epa", "INE. Encuesta de Población Activa: ocupados por provincia (tabla 65345) y ocupados en la construcción.", "https://www.ine.es/jaxiT3/Tabla.htm?t=65345"),
        ("ine_censo", "INE. Censo de Población y Viviendas 2021: viviendas por consumo eléctrico, entre ellas las vacías (tabla 59531); tenencia y nacionalidad de la persona de referencia en los resultados detallados del Censo.", "https://www.ine.es/jaxiT3/Tabla.htm?t=59531"),
        ("ine_etcl", "INE. Encuesta Trimestral de Coste Laboral: vacantes por secciones de actividad (tabla 6048).", "https://www.ine.es/jaxiT3/Tabla.htm?t=6048"),
        ("ine_ecepov", "INE. Encuesta de Características Esenciales de la Población y las Viviendas 2021: desplazamiento al trabajo o estudio y segunda residencia.", "https://www.ine.es/dyngs/INEbase/operacion.htm?c=Estadistica_C&cid=1254736177092&menu=resultados&idp=1254735572981"),
        ("pev26", "Real Decreto del Plan Estatal de Vivienda 2026-2030 (aprobado el 21-04-2026): 7.000 millones de euros, al menos un 40 % para construir y adquirir vivienda.", "https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/vivienda-agenda-urbana/paginas/2026/280426-reparto-plan-estatal-vivienda.aspx"),
        ("ine_c2011", "INE. Censos de Población y Viviendas 2011: viviendas por provincia (resultados de viviendas).", "https://www.ine.es/censos2011/"),
        ("ine_ecv", "INE. Encuesta de Condiciones de Vida 2025 (microdatos); contraste con Eurostat ilc_lvho07c.", "https://ec.europa.eu/eurostat/databrowser/view/ilc_lvho07c/default/table"),
        ("ine_vut", "INE. Medición del número de viviendas turísticas (estadística experimental; tabla 39365).", "https://www.ine.es/jaxiT3/Tabla.htm?t=39365"),
        ("mivau_vt", "MIVAU. Valor tasado medio de la vivienda libre, total y de hasta cinco años (Boletín Online, tablas 35101000 y 35103500).", "https://cdn.transportes.gob.es/estadistica/BoletinOnline2/35101000.xls"),
        ("mivau_fo", "MIVAU. Viviendas libres terminadas: certificados de fin de obra (Boletín Online, tabla 32101000).", "https://apps.fomento.gob.es/BoletinOnline2/sedal/32101000.XLS"),
        ("mivau_ini", "MIVAU. Viviendas libres iniciadas (Boletín Online, tabla 32100500).", "https://apps.fomento.gob.es/BoletinOnline2/sedal/32100500.XLS"),
        ("mivau_lic", "MIVAU. Licencias municipales de obra: número de viviendas según tipo de obra (Boletín Online, tabla 10010600).", "https://apps.fomento.gob.es/BoletinOnline2/sedal/10010600.XLS"),
        ("mivau_prot", "MIVAU. Vivienda protegida: calificaciones definitivas, planes estatales y autonómicos (Boletín Online, tabla 31306000).", "https://apps.fomento.gob.es/BoletinOnline2/sedal/31306000.XLS"),
        ("mivau_tx", "MIVAU. Transacciones inmobiliarias de vivienda según residencia del comprador: extranjeros residentes y no residentes (Boletín Online, tabla 1.6).", "https://apps.fomento.gob.es/BoletinOnline2/sedal/340101d0.XLS"),
        ("mivau_suelo", "MIVAU. Precio medio del metro cuadrado de suelo urbano por comunidades autónomas y provincias (Boletín Online, tabla 36400500).", "https://apps.fomento.gob.es/BoletinOnline2/sedal/36400500.XLS"),
        ("ine_imm", "INE. Índices de precios de materiales e índices nacionales de la mano de obra de la construcción (tabla 8377).", "https://www.ine.es/jaxiT3/Tabla.htm?t=8377"),
        ("ine_ipva", "INE. Índice de Precios de Vivienda en Alquiler (tabla 59005).", "https://www.ine.es/jaxiT3/Tabla.htm?t=59005"),
        ("ine_ipc", "INE. Índice de Precios de Consumo: alquiler de vivienda (tabla 76137).", "https://www.ine.es/jaxiT3/Tabla.htm?t=76137"),
        ("gva", "Generalitat Valenciana. Depósitos de fianzas de los contratos de arrendamiento (estadística de alquileres).", "https://www.gva.es"),
        ("notariado", "Consejo General del Notariado. Estadísticas notariales de compraventa de vivienda.", "https://www.notariado.org"),
        ("registradores", "Colegio de Registradores. Estadística Registral Inmobiliaria.", "https://www.registradores.org"),
        ("mivau_au", "MIVAU (2026). Atlas Digital de las Áreas Urbanas: grandes áreas urbanas y municipios.", "https://atlasau.mitma.gob.es/documentos/listado_municipios_categoria_urbana_2026.xlsx"),
        ("mivau_siu", "MIVAU. Sistema de Información Urbana: datos alfanuméricos del planeamiento (edición de 26-11-2026).",
         "https://cdn.mivau.gob.es/portal-web-mivau/urbanismo-suelo/planeamiento-urbanistico/Datos%20alfanumericos%20SIU%20-%20Excel%20-%2020261126.zip"),
        ("catastro", "Dirección General del Catastro. Estadística de bienes inmuebles urbanos 2026 y estadística de titularidad.", "https://www.catastro.hacienda.gob.es/documentos/estadisticas/URBANA2026.xls"),
        ("segsoc", "Seguridad Social. Afiliados por municipio (estadísticas).", "https://www.seg-social.es/wps/portal/wss/internet/EstadisticasPresupuestosEstudios/Estadisticas"),
        ("eu_hpi", "Eurostat. House Price Index, trimestral (prc_hpi_q), índice 2015=100.", "https://ec.europa.eu/eurostat/databrowser/view/prc_hpi_q/default/table"),
        ("eu_silc", "Eurostat. Condiciones de vida y demografía: tenencia (ilc_lvho02), hacinamiento (ilc_lvho05a), sobrecarga (ilc_lvho07a), emancipación (yth_demo_030), población (demo_gind), permisos (sts_cobp_a) e IPCA de alquiler.",
         "https://ec.europa.eu/eurostat/databrowser/view/ilc_lvho07a/default/table"),
        ("eu_k32", "Eurostat. Empleo por región NUTS 2 (lfst_r_lfe2emp), PIB regional en paridad de poder de compra (nama_10r_2gdp), empleo en servicios intensivos en conocimiento (htec_emp_reg2), índice de precios de vivienda anual (prc_hpi_a) y migración neta (demo_gind); descarga de 6-12-2026.",
         "https://ec.europa.eu/eurostat/databrowser/view/lfst_r_lfe2emp/default/table"),
        ("ine_em", "INE. Estadística de Migraciones (2008-2020; tabla 24309) y Estadística de Migraciones y Cambios de Residencia (2021-; tabla 69758): saldo migratorio con el extranjero.",
         "https://www.ine.es/jaxiT3/Tabla.htm?t=69758"),
        ("serpavi", "MIVAU. Sistema Estatal de Referencia del Precio del Alquiler de Vivienda (SERPAVI): alquiler mediano por sección censal a partir de las declaraciones del IRPF.",
         "https://cdn.mivau.gob.es/portal-web-mivau/vivienda/serpavi/2026-03-09_bd_SERPAVI_2011-2024%20-%20DEFINITIVO%20WEB.xlsx"),
    ]),
    ("B. Banco de España y Banco Central Europeo", [
        ("bde_si", "Banco de España. Síntesis de indicadores del mercado de la vivienda (SI_1_5): precio sobre renta, esfuerzo, rentabilidad, crédito, LTV y dudosidad.",
         "https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/si_1_5.csv"),
        ("sj2023", "San Juan, L. (2023). El desajuste entre la oferta y la demanda de vivienda, y su relación con los precios. Banco de España, Boletín Económico 2023/T2, art. 09. DOI 10.53479/30189.",
         "https://www.bde.es/f/webbde/SES/Secciones/Publicaciones/InformesBoletinesRevistas/BoletinEconomico/23/T2/Fich/be2302-art09.pdf"),
        ("bde_ia25", "Banco de España (2026). Informe Anual 2025, cap. 2: «Retos del mercado de la vivienda: problemas de acceso y restricciones de oferta», y recuadro 2.1.",
         "https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesAnuales/InformesAnuales/25/InfAnual_2025.pdf"),
        ("bde_ia23", "Banco de España (2024). Informe Anual 2023, cap. 4 (vivienda).", "https://repositorio.bde.es/bitstream/123456789/36492/1/InfAnual_2023_Cap4.pdf"),
        ("bde_nunez", "Núñez, S. (2026). Intervención pública de la subgobernadora del Banco de España, 3-07-2026.",
         "https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/IntervencionesPublicas/Subgobernador/Arc/IIPP-2026-07-03-nunez-es-or.pdf"),
        ("bde_do", "Khametshin, D., López Rodríguez, D. y Pérez García, L. (2024). El mercado del alquiler de vivienda residencial en España. Banco de España, Documentos Ocasionales 2432.",
         "https://repositorio.bde.es/bitstream/123456789/37872/1/do2432.pdf"),
        ("bde_ief26", "Banco de España (2026). Informe de Estabilidad Financiera, otoño de 2026, cap. 1 (mercado inmobiliario y criterios de concesión).",
         "https://www.bde.es/f/webbe/Secciones/Publicaciones/InformesBoletinesRevistas/InformesEstabilidadFinancera/26/IEF_2026_2_Cap1.pdf"),
        ("ecb_bsi", "Banco Central Europeo. Balance Sheet Items (BSI): saldo de préstamos a hogares para vivienda, España.", "https://data.ecb.europa.eu/data/datasets/BSI"),
        ("bde_cr", "Banco de España. Crédito a actividades productivas: construcción y actividades inmobiliarias (be0418).", "https://www.bde.es/webbe/es/estadisticas/compartido/datos/csv/be0418.csv"),
    ]),
    ("C. Organismos internacionales y europeos", [
        ("imf", "Biljanovska, N. y Valderrama, L. (2026). The Case for Borrower-Based Macroprudential Measures in Spain. FMI, Selected Issues Paper SIP/2026/055.",
         "https://www.imf.org/-/media/files/publications/selected-issues-papers/2026/english/sipea2026055.pdf"),
        ("oecd_bbb", "OCDE (2023). Brick by Brick (Volume 2): Better Housing Policies in the Post-COVID-19 Era. DOI 10.1787/e91cb19d-en.",
         "https://www.oecd.org/en/publications/brick-by-brick-volume-2_e91cb19d-en.html"),
        ("oecd_ahd", "OCDE. Affordable Housing Database, indicador PH4.2: parque de vivienda social de alquiler.",
         "https://webfs.oecd.org/Els-com/Affordable_Housing_Database/PH4-2-Social-rental-housing-stock.xlsx"),
        ("eu_cc", "Eurostat. Índice de costes de construcción de edificios residenciales (sts_copi_q).", "https://ec.europa.eu/eurostat/databrowser/view/sts_copi_q/default/table"),
        ("ec", "Comisión Europea (2025 y 2026). Informes sobre España del Semestre Europeo (2026: SWD(2026) 209) y recomendaciones del Consejo.",
         "https://reforms-investments.ec.europa.eu/european-semester-your-country/european-semester-documents-spain_en"),
        ("ec_plan", "Comisión Europea (2025). European Affordable Housing Plan, COM(2025) 1025 (16-12-2025), y JRC (2026), Housing investment needs in the EU (29-05-2026).",
         "https://housing.ec.europa.eu/european-affordable-housing-plan/housing-european-semester_en"),
    ]),
    ("D. Instituciones españolas", [
        ("ce", "Constitución Española, art. 148.1.3.ª (ordenación del territorio, urbanismo y vivienda, competencia de las comunidades autónomas); Ley 7/1985, de Bases del Régimen Local, art. 25.2.a (urbanismo municipal); Ley 22/2009, art. 32 (cesión del ITP a las comunidades).",
         "https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229"),
        ("cnmc", "CNMC (2026). Estudio sobre la transformación urbanística del suelo para vivienda, E/CNMC/001/25.", "https://www.cnmc.es/sites/default/files/6658260.pdf"),
        ("dp26", "Defensor del Pueblo (2026). La efectividad del derecho a una vivienda digna y adecuada. Un problema social crítico (informe monográfico, 3-11-2026; 35 recomendaciones).",
         "https://www.defensordelpueblo.es/wp-content/uploads/2026/11/Informe_Derecho_Vivienda.pdf"),
    ]),
    ("E. Literatura revisada por pares (DOI comprobado en Crossref; cuartil SJR)", [
        ("gg2018", "Glaeser, E. y Gyourko, J. (2018). The Economic Implications of Housing Supply. Journal of Economic Perspectives 32(1), 3-30. Q1.", "https://doi.org/10.1257/jep.32.1.3"),
        ("saiz2010", "Saiz, A. (2010). The Geographic Determinants of Housing Supply. Quarterly Journal of Economics 125(3), 1253-1296. Q1.", "https://doi.org/10.1162/qjec.2010.125.3.1253"),
        ("drp2017", "De la Roca, J. y Puga, D. (2017). Learning by Working in Big Cities. Review of Economic Studies 84(1), 106-142. Q1 (aproximación SJR 2025); DOI comprobado en Crossref (6-12-2026).",
         "https://doi.org/10.1093/restud/rdw031"),
        ("hm2019", "Hsieh, C.-T. y Moretti, E. (2019). Housing Constraints and Spatial Misallocation. American Economic Journal: Macroeconomics 11(2), 1-39. Q1.", "https://doi.org/10.1257/mac.20170388"),
        ("amr2023", "Asquith, B. J., Mast, E. y Reed, D. (2023). Local Effects of Large New Apartment Buildings in Low-Income Areas. Review of Economics and Statistics 105(2), 359-375. Q1.", "https://doi.org/10.1162/rest_a_01055"),
        ("mense", "Mense, A. (2025). The Impact of New Housing Supply on the Distribution of Rents. Journal of Political Economy Macroeconomics 3(1), 1-42. Cuartil no verificado.", "https://doi.org/10.1086/733977"),
        ("hv2016", "Hilber, C. y Vermeulen, W. (2016). The Impact of Supply Constraints on House Prices in England. Economic Journal 126(591), 358-405. Q1.", "https://doi.org/10.1111/ecoj.12213"),
        ("sj2013", "Caldera Sánchez, A. y Johansson, Å. (2013). The price responsiveness of housing supply in OECD countries. Journal of Housing Economics 22(3), 231-249. Q2.", "https://doi.org/10.1016/j.jhe.2013.05.002"),
        ("psy2015", "Phillips, P. C. B., Shi, S. y Yu, J. (2015). Testing for Multiple Bubbles: Historical Episodes of Exuberance and Collapse in the S&P 500. International Economic Review 56(4), 1043-1078. Q1 (aproximación SJR 2025).", "https://doi.org/10.1111/iere.12132"),
        ("go2013", "González, L. y Ortega, F. (2013). Immigration and Housing Booms: Evidence from Spain. Journal of Regional Science 53(1), 37-59. Q1.", "https://doi.org/10.1111/jors.12010"),
        ("sa2015", "Sá, F. (2015). Immigration and House Prices in the UK. Economic Journal 125(587), 1393-1424. Cuartil no verificado.", "https://doi.org/10.1111/ecoj.12158"),
        ("acc2014", "Accetturo, Manaresi, Mocetti y Olivieri (2014). Don't stand so close to me: the urban impact of immigration. Regional Science and Urban Economics 45, 45-56. Cuartil no verificado.", "https://doi.org/10.1016/j.regsciurbeco.2014.01.001"),
        ("tm2023", "Torres-Téllez y Montero-Soler (2023). El impacto de la inmigración sobre el precio de la vivienda española en el siglo XXI. Ciudad y Territorio, Estudios Territoriales 55(215), 47-60. Cuartil no verificado.", "https://doi.org/10.37230/CyTET.2023.215.3"),
        ("saiz2007", "Saiz, A. (2007). Immigration and housing rents in American cities. Journal of Urban Economics 61(2), 345-371. Q1.", "https://doi.org/10.1016/j.jue.2006.07.004"),
        ("glo2020", "Garcia-López, M.-À., Jofre-Monseny, J., Martínez-Mazza, R. y Segú, M. (2020). Do short-term rental platforms affect housing markets? Evidence from Airbnb in Barcelona. Journal of Urban Economics 119. Q1.",
         "https://doi.org/10.1016/j.jue.2020.103278"),
        ("dmq2019", "Diamond, R., McQuade, T. y Qian, F. (2019). The Effects of Rent Control Expansion on Tenants, Landlords, and Inequality. American Economic Review 109(9), 3365-3394. Q1.",
         "https://doi.org/10.1257/aer.20181289"),
        ("jms2023", "Jofre-Monseny, J., Martínez-Mazza, R. y Segú, M. (2023). Effectiveness and supply effects of high-coverage rent control policies. Regional Science and Urban Economics 101. Q1.",
         "https://doi.org/10.1016/j.regsciurbeco.2023.103916"),
        ("khol2024", "Kholodilin, K. (2024). Rent control effects through the lens of empirical research: An almost complete review of the literature. Journal of Housing Economics 63. Q2.",
         "https://doi.org/10.1016/j.jhe.2024.101983"),
        ("br2018", "Badarinza, C. y Ramadorai, T. (2018). Home away from home? Foreign demand and London house prices. Journal of Financial Economics 130(3), 532-555. Cuartil no verificado.", "https://doi.org/10.1016/j.jfineco.2018.07.010"),
        ("kang2010", "Kangasharju, A. (2010). Housing Allowance and the Rent of Low-income Households. Scandinavian Journal of Economics. Q1 (aproximación SJR 2025).",
         "https://doi.org/10.1111/j.1467-9442.2010.01615.x"),
    ]),
    ("F. Métodos econométricos (DOI comprobado en Crossref; cuartil SJR)", [
        ("cs2021", "Callaway, B. y Sant'Anna, P. H. C. (2021). Difference-in-differences with multiple time periods. Journal of Econometrics 225(2), 200-230. Q1.", "https://doi.org/10.1016/j.jeconom.2020.12.001"),
        ("sab2021", "Sun, L. y Abraham, S. (2021). Estimating dynamic treatment effects in event studies with heterogeneous treatment effects. Journal of Econometrics 225(2), 175-199. Q1.", "https://doi.org/10.1016/j.jeconom.2020.09.006"),
        ("cgbs2024", "Callaway, B., Goodman-Bacon, A. y Sant'Anna, P. H. C. (2024). Difference-in-differences with a continuous treatment. NBER Working Paper 32117 (sin cuartil: documento de trabajo).", "https://doi.org/10.3386/w32117"),
        ("dcdh2026", "de Chaisemartin, C. y D'Haultfœuille, X. (2026). Difference-in-differences estimators of intertemporal treatment effects. Review of Economics and Statistics 108(4), 863-880. Q1 (aproximación SJR 2025).", "https://doi.org/10.1162/rest_a_01414"),
        ("rr2023", "Rambachan, A. y Roth, J. (2023). A more credible approach to parallel trends. Review of Economic Studies 90(5), 2555-2591. Q1.", "https://doi.org/10.1093/restud/rdad018"),
        ("gpss2020", "Goldsmith-Pinkham, P., Sorkin, I. y Swift, H. (2020). Bartik instruments: What, when, why, and how. American Economic Review 110(8), 2586-2624. Q1.", "https://doi.org/10.1257/aer.20181047"),
        ("bhj2022", "Borusyak, K., Hull, P. y Jaravel, X. (2022). Quasi-experimental shift-share research designs. Review of Economic Studies 89(1), 181-213. Q1.", "https://doi.org/10.1093/restud/rdab030"),
        ("mop2013", "Montiel Olea, J. L. y Pflueger, C. (2013). A robust test for weak instruments. Journal of Business & Economic Statistics 31(3), 358-369. Q1.", "https://doi.org/10.1080/00401706.2013.806694"),
        ("mw2018", "MacKinnon, J. G. y Webb, M. D. (2018). The wild bootstrap for few (treated) clusters. Econometrics Journal 21(2), 114-135. Q1 (aproximación SJR 2025).", "https://doi.org/10.1111/ectj.12107"),
        ("conley1999", "Conley, T. G. (1999). GMM estimation with cross sectional dependence. Journal of Econometrics 92(1), 1-45. Q1.", "https://doi.org/10.1016/s0304-4076(98)00084-0"),
        ("bgr2010", "Bańbura, M., Giannone, D. y Reichlin, L. (2010). Large Bayesian vector auto regressions. Journal of Applied Econometrics 25(1), 71-92. Q1.", "https://doi.org/10.1002/jae.1137"),
        ("jk2020", "Jarociński, M. y Karadi, P. (2020). Deconstructing monetary policy surprises: the role of information shocks. American Economic Journal: Macroeconomics 12(2), 1-43. Cuartil no verificado.", "https://doi.org/10.1257/mac.20180090"),
        ("pss2001", "Pesaran, M. H., Shin, Y. y Smith, R. J. (2001). Bounds testing approaches to the analysis of level relationships. Journal of Applied Econometrics 16(3), 289-326. Q1 (aproximación SJR 2025).", "https://doi.org/10.1002/jae.616"),
    ]),
    ("G. Documentos de trabajo", [
        ("gg2017", "Glaeser, E. y Gyourko, J. (2017). The Economic Implications of Housing Supply. NBER Working Paper 23833 (fórmula del coste mínimo de producción).", "https://www.nber.org/papers/w23833.pdf"),
        ("mgm2023", "Monràs, J. y García-Montalvo, J. (2023). The Effect of Second-Generation Rent Controls: New Evidence from Catalonia. FRBSF Working Paper 2023-28.", "https://doi.org/10.24148/wp2023-28"),
        ("chap2015", "Chapelle, G. (2015). Does social housing crowd out private construction? Sciences Po (LIEPP), documento preliminar.", "https://www.tresor.economie.gouv.fr/Articles/29de1e68-feb9-4f53-bbce-c2348133ba9a/files/ec7f2a78-a34e-445c-9d4b-e9685b62a5fd"),
        ("pg2026", "Pérez García, L. (2026). Effectiveness of Rent Controls: Evidence from Spain. arXiv 2602.08631 (sin revisión por pares).", "https://arxiv.org/abs/2602.08631"),
        ("imf_wp26", "Nguyen, H., Arulrajhan, A., Pizzinelli, C. y Shibata, I. (2026). The Impact of House Prices on Internal Migration: Case of Spain. FMI, Working Paper 2026/065.",
         "https://ideas.repec.org/p/imf/imfwpa/2026-065.html"),
        ("fedea_str", "Hidalgo, A. y Velázquez, F. J. (2026). The economic impacts of short-term rentals and regulations: A literature review. Fedea, Documento de Trabajo 2026/02.",
         "https://documentos.fedea.net/documento/dt2026-02/texto"),
    ]),
    ("H. Centros de análisis, ensayo y opinión de expertos", [
        ("bbvar24", "BBVA Research (2024). Motivos tras la escasa oferta de vivienda en España. Servicio de estudios (plazos de suelo y obra, edad de los ocupados, suelo en desarrollo).",
         "https://www.bbvaresearch.com/wp-content/uploads/2024/07/Escasez-de-oferta-residencial.pdf"),
        ("cbr26", "Álvarez Ondina, P. (2026). Falta vivienda nueva donde más se necesita: un déficit creciente y geográficamente muy concentrado. CaixaBank Research, análisis sectorial inmobiliario, 20-03-2026.",
         "https://www.caixabankresearch.com/es/analisis-sectorial/inmobiliario/falta-vivienda-nueva-mas-se-necesita-deficit-creciente-y"),
        ("funcas26", "Funcas (2026). Cuadernos de Información Económica, n.º 313 (16-07-2026): artículos de F. Rodríguez, C. A. L. Hilber, E. Martín e I. Piedra y J. Maudos sobre vivienda.",
         "https://www.funcas.es/wp-content/uploads/2026/07/NOTAPRENSA-CIE-313.pdf"),
        ("galindo25", "Galindo, J. (2025). Tres millones de viviendas. Cómo pasar de la escasez a la abundancia. Barcelona: Debate (ISBN 979-13-87600-21-1). Ensayo, sin revisión por pares.", ""),
        ("ccecv26", "Consejo de Colegios de Economistas de la Comunitat Valenciana (2026). Resultados de la encuesta exprés «Vivienda, seguridad jurídica y política fiscal» (2-8 de noviembre de 2026; 574 economistas, participación voluntaria). Encuesta de opinión; documento facilitado al autor, sin URL pública localizada.", ""),
    ]),
    ("I. Este estudio", [
        ("repo", "Romero, B. Vivienda en España: base de evidencia reproducible. Cada cifra de este informe se reproduce desde los datos oficiales.",
         PROYECTO["repositorio"]),
        ("docfinal", "Documento técnico del estudio: métodos, réplicas (anexo B), auditoría de medidas (parte VII) y del discurso público (parte VIII), fe de erratas.",
         PROYECTO["web"]),
    ]),
]
NUM: dict[str, int] = {}
for _g, items in REFS:
    for k, _t, _u in items:
        NUM[k] = len(NUM) + 1


CORTO = {
    "ine_ecp": "INE, Estadística Continua de Población", "ine_proh": "INE, Proyección de Hogares 2026-2041", "ine_prop": "INE, Proyecciones de Población 2026-2075",
    "ine_cnt": "INE, Contabilidad Nacional Trimestral", "ine_ipv": "INE, Índice de Precios de Vivienda", "ine_epa": "INE, EPA", "ine_censo": "INE, Censo 2021", "ine_c2011": "INE, Censo 2011", "ine_etcl": "INE, Encuesta Trimestral de Coste Laboral", "ine_ecepov": "INE, ECEPOV 2021", "pev26": "Plan Estatal de Vivienda 2026-2030",
    "ine_ecv": "INE, Encuesta de Condiciones de Vida 2025", "ine_vut": "INE, viviendas turísticas", "mivau_vt": "MIVAU, valor tasado",
    "mivau_fo": "MIVAU, viviendas libres terminadas", "mivau_prot": "MIVAU, vivienda protegida (calificaciones definitivas)", "ine_ipva": "INE, Índice de Precios de Vivienda en Alquiler", "ine_ipc": "INE, IPC de alquiler", "gva": "Generalitat Valenciana, fianzas", "notariado": "Consejo General del Notariado", "registradores": "Colegio de Registradores", "psy2015": "Phillips, Shi y Yu (2015)", "mivau_tx": "MIVAU, transacciones por residencia del comprador", "mivau_au": "MIVAU, Atlas de las Áreas Urbanas 2026",
    "mivau_siu": "MIVAU, Sistema de Información Urbana", "catastro": "Catastro", "segsoc": "Seguridad Social, afiliados", "miteco": "MITECO, SNCZI y Red Natura 2000",
    "eu_hpi": "Eurostat, House Price Index", "eu_silc": "Eurostat, condiciones de vida y demografía", "eu_pop": "Eurostat, EUROPOP2023", "bde_si": "Banco de España, indicadores del mercado de la vivienda",
    "bde_ia25": "Banco de España, Informe Anual 2025", "bde_ia23": "Banco de España, Informe Anual 2023", "bde_nunez": "Núñez (Banco de España, 2026)",
    "bde_do": "Khametshin et al. (Banco de España, 2024)", "ecb_bsi": "BCE, BSI", "imf": "FMI (2026)", "oecd_bbb": "OCDE, Brick by Brick (2023)",
    "oecd_ahd": "OCDE, Affordable Housing Database", "ec": "Comisión Europea, Semestre Europeo", "ec_plan": "Comisión Europea (2025) y JRC (2026)", "cnmc": "CNMC (2026)",
    "miteco_pa": "MITECO (2018)", "gg2018": "Glaeser y Gyourko (2018)", "saiz2010": "Saiz (2010)", "hm2019": "Hsieh y Moretti (2019)", "mense": "Mense (2025)",
    "hv2016": "Hilber y Vermeulen (2016)", "sj2013": "Caldera Sánchez y Johansson (2013)", "go2013": "González y Ortega (2013)", "saiz2007": "Saiz (2007)", "sa2015": "Sá (2015)", "acc2014": "Accetturo et al. (2014)", "tm2023": "Torres-Téllez y Montero-Soler (2023)",
    "glo2020": "Garcia-López et al. (2020)", "br2018": "Badarinza y Ramadorai (2018)", "dmq2019": "Diamond, McQuade y Qian (2019)",
    "jms2023": "Jofre-Monseny et al. (2023)", "khol2024": "Kholodilin (2024)", "kang2010": "Kangasharju (2010)", "gg2017": "Glaeser y Gyourko (2017)",
    "mgm2023": "Monràs y García-Montalvo (2023)", "amr2023": "Asquith, Mast y Reed (2023)", "pg2026": "Pérez García (2026)", "imf_wp26": "Nguyen et al. (FMI, 2026)",
    "fedea_str": "Hidalgo y Velázquez (Fedea, 2026)", "eu_k32": "Eurostat, regiones NUTS 2", "ine_em": "INE, Estadísticas de Migraciones",
    "serpavi": "MIVAU, SERPAVI", "mivau_ini": "MIVAU, viviendas libres iniciadas", "mivau_lic": "MIVAU, licencias municipales de obra", "ine_padron": "INE, Padrón Continuo", "ine_adrh": "INE, Atlas de Distribución de Renta de los Hogares", "eu_migr": "Eurostat, Censo 2001 e inmigración por nacionalidad", "incasol": "Incasòl, fianzas", "bcn_hut": "Ajuntament de Barcelona, registro HUT", "sj2023": "San Juan (Banco de España, 2023)",
    "cs2021": "Callaway y Sant'Anna (2021)", "sab2021": "Sun y Abraham (2021)", "cgbs2024": "Callaway, Goodman-Bacon y Sant'Anna (2024)", "dcdh2026": "de Chaisemartin y D'Haultfœuille (2026)", "rr2023": "Rambachan y Roth (2023)",
    "gpss2020": "Goldsmith-Pinkham, Sorkin y Swift (2020)", "bhj2022": "Borusyak, Hull y Jaravel (2022)", "mop2013": "Montiel Olea y Pflueger (2013)", "mw2018": "MacKinnon y Webb (2018)", "conley1999": "Conley (1999)",
    "bgr2010": "Bańbura, Giannone y Reichlin (2010)", "jk2020": "Jarociński y Karadi (2020)", "pss2001": "Pesaran, Shin y Smith (2001)", "chap2015": "Chapelle (2015)", "bbvar24": "BBVA Research (2024)", "galindo25": "Galindo (2025)", "cbr26": "CaixaBank Research (2026)", "funcas26": "Funcas (2026)", "ccecv26": "Colegios de Economistas de la C. Valenciana (2026, encuesta)", "drp2017": "De la Roca y Puga (2017)", "bde_ief26": "Banco de España, IEF otoño 2026", "dp26": "Defensor del Pueblo (2026)", "mivau_suelo": "MIVAU, precio del suelo urbano", "ine_imm": "INE, índices de la mano de obra de la construcción", "bde_cr": "Banco de España, crédito a construcción e inmobiliarias", "eu_cc": "Eurostat, costes de construcción", "ce": "Constitución, Ley de Bases del Régimen Local y Ley 22/2009", "repo": "anexo y repositorio del estudio", "docfinal": "documento técnico del estudio",
}


def corta(k: str) -> str:
    return CORTO[k]


TRAZA: list[str] = []


def F(refs: list[str], ids: str = "", nota: str = "") -> str:
    """Pie: fuentes citables y nota. Los identificadores de cifras no se imprimen: van a trazabilidad.csv y a un atributo de datos."""
    fs = "; ".join(f'<a href="#r{NUM[k]}">[{NUM[k]}]</a> {e(corta(k))}' for k in refs)
    out = f"<b>Fuentes:</b> {fs}."
    if ids:
        TRAZA.append(ids)
        out = f'<span data-cifras="{e(ids)}"></span>' + out
    if nota:
        out += f" {nota}"
    return out


# ================================================================== datos
PROD = c("V19-P7-TERMINADAS-MEDIA-2024-2025")     # K34: libres + protegidas
BOOM = c("V19-P7-TERMINADAS-MEDIA-2005-2007")     # K34: libres + protegidas
HOG_ANUAL = c("V19-P8-HOGARES-CAMBIO-2021-2026") / 5
NEC10 = c("V19-P1-PROD-CIERRE-2036")              # K34: mismos supuestos que el objetivo de 2041 (revisión independiente)
RMP41 = mil(c("V19-P1-PROD-CIERRE-2041-RAMPA"))                           # K35: nivel desde 2031 con la rampa
XRMP41 = n(c("V19-P1-PROD-CIERRE-2041-RAMPA") / PROD, 1)
NOC = c("V19-P1-CIERRE-X3-RAMPA-NO-CIERRA-RANGO")
TNC = c("V19-P11-TITULAR-NO-CIERRA")                                        # v17 (E4): incertidumbre del titular
TNC_TXT = f"{n(TNC)} % de las combinaciones de supuestos ({n(c('V19-P11-TITULAR-NO-CIERRA', 'min'))}-{n(c('V19-P11-TITULAR-NO-CIERRA', 'max'))} % según la rejilla)"
VIS_TXT = (f"Supuesto prudente: si en 2026-2027 solo se termina lo visado en 2024-2025 ({mil(c('V19-P11-VISADOS-2024-2025'))} al año), el triple gradual sigue cerrando en {int(c('V19-P11-CIERRE-X3-RAMPA-VISADOS'))} "
           f"y bastarían {mil(c('V19-P11-PROD-CIERRE-2041-RAMPA-VISADOS'))} al año desde 2031.")
NOC_TXT = f"el {n(NOC)} % de las combinaciones de supuestos, sin ponderar (del {n(c('V19-P1-CIERRE-X3-RAMPA-NO-CIERRA-RANGO', 'min'))} al {n(c('V19-P1-CIERRE-X3-RAMPA-NO-CIERRA-RANGO', 'max'))} % según cómo se construye la rejilla)"
TRAY = pd.read_csv(V19 / "p1_trayectorias.csv")
PROV = pd.read_csv(V19 / "p1_umbral_provincial.csv", dtype={"cod_prov": str})
AREAS = pd.read_csv(V19 / "p5_areas.csv")
MIG = pd.read_csv(V19 / "p6_escenarios_migratorios.csv")
A7 = pd.read_csv(V19 / "p7_series_anuales.csv").set_index("anio")
T7 = pd.read_csv(V19 / "p7_series_trimestrales.csv").set_index("periodo")
HP = pd.read_csv(V19 / "p7_hpi_paises.csv").set_index("periodo")
CONT = pd.read_csv(RAIZ / "output" / "v18" / "f5" / "contabilidad_ilustracion.csv")
# K33 (2026-12-06): las seis grandes áreas son, por la regla fijada, las seis más pobladas del Atlas con todas las provincias abiertas
SEIS = [a_ for a_ in AREAS.area if a_ != "Fuera de las grandes áreas urbanas"][:6]
SEIS_TXT = ", ".join(a_.replace("Área de ", "").replace("Central De Asturias", "Asturias central") for a_ in SEIS[:-1]) + " y " + SEIS[-1].replace("Área de ", "").replace("Central De Asturias", "Asturias central")
# K33: cociente precio/coste con el precio de la vivienda de hasta 5 años (medida principal); el valor tasado medio, como sensibilidad
ATRASO_BANDA = {k: c(f"V19-P6-ATRASO-CUOTA-Q-{k.upper()}-OBRA-NUEVA") for k in ("alto", "medio", "bajo")}
N_BANDA = {"alto": c("V19-P6-PROV-Q-SOBRE-GG-OBRA-NUEVA"), "medio": c("V19-P6-PROV-Q-MEDIO-OBRA-NUEVA"), "bajo": c("V19-P6-PROV-Q-BAJO-075-OBRA-NUEVA")}
N_PROV = int(c("V19-P6-PROV-Q-N-OBRA-NUEVA"))
N_SIN = ", ".join(PROV[PROV.q_central_obra_nueva.isna()].provincia)
ALTAS = PROV[PROV.q_central_obra_nueva > 1.25].sort_values("atraso_central", ascending=False).provincia.str.replace("Balears, Illes", "Illes Balears").tolist()
TER_2125 = c("V19-P7-TERMINADAS-MEDIA-2021-2025")
SIU = {k: c(f"V19-P5-SIU-PENDIENTES-{k}") for k in ("MADRID", "BARCELONA", "VALENCIA", "ALICANTEELCHE", "SEVILLA", "MALAGA", "BILBAO")}
PALMA = c("V19-P10-SIU-PENDIENTES-PALMA")   # revisión v13 (#13): el caso extremo del suelo
PALMA_SOL = c("V19-P10-SIU-MAS-SOLARES-PALMA")
BRECHA0 = TRAY.iloc[0].x3_rampa                                            # brecha a 1-1-2026 (= atraso inicial)
SUELO_TXT = (f"{n(PALMA, 2)} viviendas por hogar nuevo en Palma, {n(SIU['BARCELONA'], 2)} en Barcelona y {n(SIU['VALENCIA'], 2)} en Valencia; "
             f"Madrid, justo en {n(SIU['MADRID'], 2)}")
GLOSARIO = (f"Términos: <b>déficit</b>, viviendas que faltaron en 2021-2025 ({mil(c('V19-P7-DEFICIT-2021-2025'))}); <b>atraso</b>, el déficit sumado provincia a provincia, sin compensar con las que tienen superávit y con las bajas estimadas ({mil(c('E-B1-A1'))}), "
            f"más la emancipación retrasada de los jóvenes ({mil(c('E-B1-A2'))}): {mill(c('B1-H2'), 1)} millones; <b>brecha</b>, el atraso a 1-1-2026 más los hogares nuevos y la reposición, menos lo que se produce: es lo que se cierra.")
EQUIV = (f"Cerrar la brecha en 2041 exige terminar {mill(c('V19-P1-NECESIDAD-ACUM-2041'), 1)} millones de viviendas en 2026-2040: repartidas por igual desde 2026 serían {mil(c('V19-P1-PROD-CIERRE-2041'))} al año; "
         f"como lo de 2026-2027 ya está en obra, la cifra realista es {mil(c('V19-P1-PROD-CIERRE-2041-RAMPA'))} desde 2031. Cerrarla en 2036 exigiría {mil(c('V19-P1-PROD-CIERRE-2036'))} desde ya.")


def xq(p: str) -> float:
    return int(p[:4]) + (int(p[-1]) - 1) / 4


def serie(df: pd.DataFrame, col: str, desde: str = "", dec: int = 1):
    s = df[col].dropna()
    s = s[s.index >= desde] if desde else s
    return [round(xq(i), 2) for i in s.index], [round(float(v), dec) for v in s.values]


# ================================================================== piezas de maquetación
SECCIONES = [("1", "Acceso"), ("2", "Causa"), ("3", "Territorio"), ("4", "Debate"), ("5", "Solución"), ("6", "Horizonte")]
SEC = {"1": "1 · El problema es el acceso, no una burbuja de crédito", "2": "2 · El desajuste: más de dos hogares y medio por cada vivienda terminada",
       "3": "3 · El déficit está donde se crea el empleo", "4": "4 · Las explicaciones únicas no resisten los datos",
       "5": "5 · La solución depende de si el precio cubre el coste", "6": f"6 · Al ritmo actual la brecha crece; cerrarla en 2041 exige llegar a unas {RMP41} viviendas al año desde 2031"}


def tracker(activa: str) -> str:
    return '<ol class="trk">' + "".join(f'<li class="{"on" if r == activa else ""}"><b>{r}</b> {t}</li>' for r, t in SECCIONES) + "</ol>"


def barras(filas, maximo, fmt=lambda v: n(v), marca=None, marca_txt="", minimo=0.0):
    """Barras horizontales en HTML. filas: (etiqueta, valor, clase[, texto]). Admite negativos si minimo < 0."""
    rng = maximo - minimo
    z = 82 * (0 - minimo) / rng
    out = ['<div class="bars">']
    for f_ in filas:
        et, v, cl = f_[:3]
        w = 82 * abs(v) / rng
        izq = z if v >= 0 else z - w
        out.append(f'<div class="br"><span class="bl">{e(et)}</span><span class="bt"><i class="{cl}" style="margin-left:{izq:.1f}%;width:{w:.1f}%"></i>'
                   f'<b>{e(f_[3] if len(f_) > 3 else fmt(v))}</b></span></div>')
    if marca is not None:
        out.append(f'<div class="mk" style="--x:{82 * (marca - minimo) / rng:.1f}%"><span>{e(marca_txt)}</span></div>')
    out.append("</div>")
    return "".join(out)


P: list[str] = []


def pagina(seccion_rom, seccion, titulo, cuerpo, pie, ancla=""):
    num = len(P) + 2
    a = f' id="{ancla}"' if ancla else ""
    trk = tracker(seccion_rom) if seccion_rom else ""
    P.append(f'<section class="pg"{a}><header class="ph"><span class="sec">{e(seccion.split("; ")[0])}</span>{trk}<span class="num">{num}</span></header>'
             f'<h2>{titulo}</h2>{cuerpo}<footer class="pf">{pie}</footer></section>')
    return num


def lado(grafico, puntos, cap=""):
    li = "".join(f"<li>{p}</li>" for p in puntos)
    cp = f'<p class="cap">{cap}</p>' if cap else ""
    return f'<div class="two"><div class="ex">{grafico}{cp}</div><ul class="so">{li}</ul></div>'


def ancho(grafico, puntos, cap=""):
    """Gráfico a todo el ancho y conclusiones numeradas debajo, en columnas (formato de consultoría)."""
    cp = f'<p class="cap">{cap}</p>' if cap else ""
    kt = "".join(f'<div><b class="ktn">{i}</b><p>{p}</p></div>' for i, p in enumerate(puntos, 1))
    return f'<div class="ex wide">{grafico}{cp}</div><div class="kt" style="--n:{len(puntos)}">{kt}</div>'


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
    cl = {"incorrecta": "inc", "engañosa": "eng", "engañosa a escala nacional": "eng", "sin medir en España": "mat", "contradicha por la literatura; sin medir en España": "eng", "se sostiene con matices": "mat", "exagerada": "mat", "se sostiene": "ok"}[v]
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


# ================================================================== 2. Resumen ejecutivo e índice (estructura piramidal)
GOV = (f"España no vive una burbuja de crédito como la de 2007: tiene un déficit de viviendas concentrado donde se crea el empleo. Cerrar la brecha en 2041 exige llegar a unas {RMP41} viviendas al año desde 2031, {XRMP41} veces lo actual, "
       "con instrumentos distintos según el precio cubra o no el coste de reposición")
IDX = [
    ("1", "entrar", "El problema es el acceso, no una burbuja de crédito", f"{n(c('V10-ATL-A11'), 1)} %", "de los jóvenes de 30 a 34 años vive con sus padres",
     f"Precio nominal en máximos; en real, por debajo del máximo previo (un {n(-c('V19-P7-VT-REAL-FRENTE-2008'))} % con el valor tasado, un {n(-c('V19-P7-IPV-REAL-FRENTE-PICO'))} % con el IPV del INE); crédito para vivienda en el {n(c('V17-B5-CREDITO-PIB'))} % del PIB (máximo: {n(c('V19-P7-CREDITO-PIB-PICO'))} % en 2010)."),
    ("2", "porque", "El desajuste: más de dos hogares y medio por cada vivienda terminada", f"{mil(HOG_ANUAL)}", f"hogares nuevos al año frente a {mil(TER_2125)} viviendas terminadas (medias 2021-2025)",
     "En la contabilidad, el saldo migratorio y el envejecimiento explican casi todo el aumento de hogares; la producción es menos de una sexta parte de la de 2005-2007."),
    ("3", "donde", "El déficit está donde se crea el empleo", f"{n(c('V19-P5-CUOTA-POB-6AREAS'))} %", f"del aumento de población 2015-2025, en las seis mayores áreas urbanas ({n(c('V19-P5-CUOTA-POB-6AREAS-2020-2025'))} % en 2020-2025)",
     "La aglomeración del empleo es un patrón europeo; la demanda desborda hacia la corona y las provincias limítrofes."),
    ("4", "debate", "Las explicaciones únicas no resisten los datos", "§nok§ de §ndeb§", "afirmaciones del debate público se sostienen sin matices",
     # revisión del autor (pág. 33, «¿el trabajo sí lo explica?»): qué explica el estudio y qué no
     f"Ni el crédito, ni las viviendas turísticas, ni los grandes tenedores, ni la inmigración explican por sí solos la subida nacional. El estudio explica el mecanismo, pero no reparte la subida: con las magnitudes publicadas, un {n(100 * c('V18-C5I-2022T3-2026T2-00-E3-P') / c('V18-C5-2022T3-2026T2-00-NOEXPL-P'))} % se asocia a la inmigración y un {n(100 * c('V18-C5I-2022T3-2026T2-00-E7-P') / c('V18-C5-2022T3-2026T2-00-NOEXPL-P'))} % ({n(100 * c('V18-C5I-2022T3-2026T2-00-E7-P', 'min') / c('V18-C5-2022T3-2026T2-00-NOEXPL-P'))}-{n(100 * c('V18-C5I-2022T3-2026T2-00-E7-P', 'max') / c('V18-C5-2022T3-2026T2-00-NOEXPL-P'))} %) a la bajada de tipos desde 2024 ({n(c('V19-P7-TIPOS-PARTE-VENTANA-COMPLETA'))} % si se cuenta la subida de 2022-2023); el resto, sin reparto fiable."),
    ("5", "funciona", "La solución depende de si el precio cubre el coste", f"{int(N_BANDA['alto'])} de {N_PROV}", "provincias con el precio de la vivienda de hasta 5 años por encima de 1,25 veces el coste de reposición",
     f"Allí, producir más y antes; en {int(N_BANDA['bajo'])}, parque existente, rehabilitación y vivienda protegida. Topes y ayudas no añaden viviendas; el efecto de los topes sobre la oferta de alquiler está en disputa (evidencia mixta en Cataluña)."),
    ("6", "cuando", f"Al ritmo actual la brecha crece; cerrarla en 2041 exige llegar a unas {RMP41} viviendas al año desde 2031", f"{mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} M", "de viviendas de brecha en 2041 al ritmo actual",
     f"Son {XRMP41} veces lo actual, porque lo de 2026-2027 ya está visado o en obra y la subida hasta 2031 es un supuesto; es la misma necesidad que {mil(c('V19-P1-PROD-CIERRE-2041'))} al año repartidas por igual desde 2026. Con los supuestos centrales cierran justo en 2041; no lo hacen en el {TNC_TXT}, sin ponderar. El triple gradual ({mil(3 * PROD)}) da un año de margen ({int(c('V19-P1-CIERRE-X3-RAMPA'))}) y no cierra en 2041 en el {n(NOC)} %. Factible como esfuerzo temporal, no como flujo constante (pág. §pg:factible§)."),
]
idx = "".join(f'<a class="ix" href="#{a_}"><span class="ixn">{k}</span><div><h3>{e(t)}</h3><p class="big">{e(v)}</p><p class="bl2">{e(lb)}</p><p class="bx">{e(x)}</p></div>'
              f'<span class="ixp">pág. §pg:{a_}§</span></a>' for k, a_, t, v, lb, x in IDX)
pagina("", "Resumen ejecutivo e índice", GOV,
       f'<div class="ixs">{idx}</div>',
       F(["mivau_vt", "ine_ecp", "mivau_fo", "bde_si", "mivau_au", "ine_epa"],
         "V10-ATL-A11, V19-P7-VT-REAL-FRENTE-2008, V17-B5-CREDITO-PIB, V19-P7-CREDITO-PIB-PICO, V17-D3-PROD-ACTUAL, V19-P8-HOGARES-CAMBIO-2021-2026, V19-P5-CUOTA-*, V19-P1-*",
         f"{GLOSARIO} Cada bloque enlaza con su sección. Asociaciones y cuentas, no efectos causales medidos."
         ""), "resumen")

# ================================================================== 1 bis. Preguntas y respuestas (el cuerpo se rellena al final, con todas las anclas)
QA_IDX = len(P)
pagina("", "Preguntas y respuestas", "Las preguntas que más se oyen sobre la vivienda, respondidas con los datos del informe",
       "§QA_CUERPO§", "§QA_PIE§", "preguntas")

# ================================================================== 1 bis. Lo que cuesta entrar (página humana)
HUM = [
    (f"{n(c('V10-ATL-A11'), 1)} %", "de las personas de 30 a 34 años vive con al menos uno de sus padres", f"{n(c('V10-ATL-A10'), 1)} % en 2018", "INE, EPA"),
    (f"{n(c('CA-EU-emancipacion-nivel'), 1)} años", "edad media de emancipación", f"mediana de la UE: {n(mediana_ue('CA-EU-emancipacion-nivel'), 1)}", "Eurostat"),
    (f"{n(c('V10-ATL-A1'), 1)} %", "de los inquilinos a precio de mercado soporta sobrecarga: gasta más del 40 % de su renta neta en vivienda (2025)", f"{n(-c('V16-ESF-TEN-alquiler_mercado-S40-2019_2025'), 1)} puntos menos que en 2019", "INE, ECV"),
    (f"{n(c('V10-ATL-A8'), 1)} %", "de la renta del hogar paga en alquiler el inquilino mediano de 18 a 29 años a precio de mercado (2025)", "esfuerzo mediano, no máximo", "INE, ECV"),
    (f"+{n(c('V19-P7-IPVA-NUEVOS-2021-2024'), 1)} %", "subió la renta de los contratos nuevos de alquiler en España, 2021-2024", f"contratos en vigor: +{n(c('V19-P7-IPVA-EXISTENTES-2021-2024'), 1)} %; Comunitat Valenciana, la más alta: +{n(c('A23-A10'), 1)} %", "INE, IPVA; GVA"),
    (f"{n(c('V17-B5-PRECIO-RENTA'), 1)} años", "de renta bruta de un hogar cuesta una vivienda media (precio sobre renta)", f"media histórica: {n(c('V17-B5-PRECIO-RENTA', 'min'), 1)}; 2007: {n(c('V17-B5-PRECIO-RENTA', 'max'), 1)}", "Banco de España"),
]
hum = "".join(f'<div class="hu"><b>{e(v)}</b><p>{e(t)}</p><small>{e(x)} · {e(f_)}</small></div>' for v, t, x, f_ in HUM)
pagina("1", SEC["1"],
       "El problema es de acceso: casi un tercio de los jóvenes de 30 a 34 años vive con sus padres, y el alquiler de los contratos nuevos sube mucho más que el de los vigentes",
       f'<div class="hus">{hum}</div><p class="hux">El esfuerzo teórico de comprar hoy una vivienda media con hipoteca (Banco de España) está cerca de su media histórica; lo que más se ha encarecido es el <b>alquiler para quien entra</b>: en España, la renta de los contratos nuevos subió {n(c("V19-P7-IPVA-NUEVOS-2021-2024") / c("V19-P7-IPC-ALQ-2021-2024"), 1)} veces más que el IPC de alquiler en 2021-2024. '
       f'No es una burbuja de crédito, pero la valoración está tensa: el precio sobre la renta está un {n(-c("V17-AUD-DP-BUR-PRECIO-RENTA-FRENTE-2007"))} % por debajo de 2007 y al menos el {n(c("V17-B5-SIN-HIPOTECA-MIN"))} % de las compras se hace sin hipoteca. '
       f'Frente a 2008, entre {mil(c("latente_convivencia", "min"))} y {mil(c("latente_convivencia", "max"))} hogares jóvenes no se han formado (demanda latente).</p>',
       F(["ine_epa", "ine_ecv", "eu_silc", "bde_si", "bde_do", "ine_ipva", "gva", "ine_ipc"], "V10-ATL-A10, V10-ATL-A11, CA-EU-emancipacion-nivel, V10-ATL-A1, V16-ESF-TEN-alquiler_mercado-S40-2019_2025, V10-ATL-A8, V19-P7-IPVA-*, A23-A10, V19-P7-IPC-ALQ-2021-2024, V17-B5-PRECIO-RENTA, V17-AUD-DP-BUR-PRECIO-RENTA-FRENTE-2007, V17-B5-SIN-HIPOTECA-MIN, latente_convivencia",
         "Cifras nacionales. Compras sin hipoteca: cota inferior (1 menos hipotecas sobre compraventas, INE). La sobrecarga de los inquilinos ya instalados ha bajado desde 2019, en parte por cambios en quién alquila; por eso el informe mide el acceso con la emancipación y los contratos nuevos. Contratos nuevos: IPVA del INE y fianzas de la Generalitat Valenciana."), "entrar")

# ================================================================== I. Qué ha pasado
x1, y1 = serie(T7, "p_tasado", "1995T1", 0)
_, y2 = serie(T7, "vt_real", "1995T1", 0)
g = linea("precio", {"x": x1, "s": [{"k": "Nominal", "v": y1, "c": "var(--cyan)"}, {"k": "Real, en € de 2025", "v": y2, "c": "var(--nv)"}],
                     "y": {"min": 0, "max": 3000, "step": 500}, "xt": [1995, 2000, 2005, 2008, 2013, 2019, 2026],
                     "marks": [{"x": 2008.0, "t": "Máximo 2008"}, {"x": 2014.5, "t": "Mínimo 2014"}]}, 400, "Valor tasado de la vivienda libre, 1995-2026, nominal y real")
pagina("1", SEC["1"],
       f"El precio nominal supera el máximo de 2008; en términos reales (euros de 2025) sigue por debajo: un {n(-c('V19-P7-VT-REAL-FRENTE-2008'))} % con el valor tasado y un {n(-c('V19-P7-IPV-REAL-FRENTE-PICO'))} % con el índice de transacciones del INE",
       ancho(g, [f"{n(c('V19-P7-VT-NOMINAL'))} €/m² en 2026, un {n(c('V19-P7-VT-NOMINAL-DESDE-MINIMO'))} % por encima del mínimo de 2014.",
                f"De 2015 a 2025, en nominal: +{n(c('V19-P7-IPV-2015-2025'), 1)} % el Índice de Precios de Vivienda del INE (nueva y usada); de +{n(c('A23-P2', 'min'), 1)} % (valor tasado) a +{n(c('A23-P2', 'max'), 1)} % en el núcleo Ministerio, Notariado y Registradores; en real, +{n(c('CA-EU-hpi_real-crecimiento'), 1)} % (Eurostat, deflactado por el IPCA). La magnitud depende de la medida; la dirección, no."],
            "Valor tasado de la vivienda libre, €/m², trimestral. Real: deflactado con el deflactor del PIB, en euros de 2025"),
       F(["mivau_vt", "ine_ipv", "notariado", "registradores", "ine_cnt", "eu_hpi"], "V19-P7-VT-NOMINAL, V19-P7-VT-REAL-FRENTE-2008, V19-P7-IPV-REAL-FRENTE-PICO, V19-P7-VT-NOMINAL-DESDE-MINIMO, V19-P7-HPI-ES-DESDE-2015, V19-P7-IPV-2015-2025, CA-EU-hpi_real-crecimiento, A23-P2",
         "Ministerio, Notariado y Registradores coinciden en la dirección y el orden de magnitud."), "historia")
# ================================================================== 1 ter. Alquiler frente a compra (dimensión pedida por el autor, 2026-12-06)
ALQ_A = [("Compra · Índice de Precios de Vivienda del INE, 2015-2025", c("V19-P7-IPV-2015-2025"), "c1", f"+{n(c('V19-P7-IPV-2015-2025'))} %"),
         ("Compra · Ministerio, Notariado y Registradores, 2015-2025", c("A23-P2"), "c1", f"+{n(c('A23-P2'))} % (de {n(c('A23-P2', 'min'))} a {n(c('A23-P2', 'max'))})"),
         ("Alquiler declarado a Hacienda (SERPAVI), 2015-2024", c("A23-A2b"), "c3", f"+{n(c('A23-A2b'))} %"),
         ("Alquiler · contratos nuevos (IPVA del INE), 2015-2024", c("A23-A3"), "c3", f"+{n(c('A23-A3'))} %"),
         ("Alquiler · contratos en vigor (IPC e IPVA), 2015-2024", c("A23-A2", "max"), "c2", f"de +{n(c('A23-A2', 'min'))} a +{n(c('A23-A2', 'max'))} %")]
ALQ_B = [("Contratos nuevos, Comunitat Valenciana", c("A23-A10"), "c3", f"+{n(c('A23-A10'), 1)} %"),
         ("Contratos nuevos, España", c("V19-P7-IPVA-NUEVOS-2021-2024"), "c3", f"+{n(c('V19-P7-IPVA-NUEVOS-2021-2024'), 1)} %"),
         ("Contratos en vigor, España", c("V19-P7-IPVA-EXISTENTES-2021-2024"), "c2", f"+{n(c('V19-P7-IPVA-EXISTENTES-2021-2024'), 1)} %"),
         ("IPC de alquiler (sobre todo contratos en vigor)", c("V19-P7-IPC-ALQ-2021-2024"), "c2", f"+{n(c('V19-P7-IPC-ALQ-2021-2024'), 1)} %")]
g = (f'<div class="g2b bcomp"><div><h4>Variación nominal acumulada desde 2015</h4>{barras(ALQ_A, 85)}</div>'
     f'<div><h4>Variación nominal, 2021-2024: quien entra frente a quien ya alquila</h4>{barras(ALQ_B, 33)}</div></div>')
pagina("1", SEC["1"],
       f"El alquiler no sube más que la compra con todas las medidas; lo que se dispara es el alquiler de quien entra: +{n(c('V19-P7-IPVA-NUEVOS-2021-2024'))} % en los contratos nuevos frente a +{n(c('V19-P7-IPVA-EXISTENTES-2021-2024'))} % en los vigentes (2021-2024)",
       ancho(g, [f"<b>Por qué sube más para quien entra:</b> los contratos en vigor se actualizan con un índice y los nuevos se firman a precio de mercado. En 2024 la renta de un contrato nuevo superaba en un {n(c('A23-A6'), 1)} % a la de uno vigente; sin el tope a la actualización de 2022-2024, los vigentes habrían subido un {n(c('A23-A8'), 1)} % más. Por eso el IPC de alquiler se queda corto para quien busca casa.",
                 f"<b>Por qué hay más demanda de alquiler:</b> desde 2015 la población en alquiler a precio de mercado sube {n(c('CA-EU-alquiler_mercado-cambio_desde_2015'), 1)} puntos y la que vive en propiedad baja {n(-c('CA-EU-propiedad-cambio_desde_2015'), 1)}. Alquila el {n(c('V17-D3-TENENCIA-ALQUILER-EXTR'))} % de los hogares con persona de referencia nacida fuera, frente al {n(c('V17-D3-TENENCIA-ALQUILER-ESP'))} % del resto, y comprar exige ahorro: el préstamo cubre de media el {n(c('V17-B5-LTV'))} % del valor.",
                 f"<b>Quién lo soporta:</b> el {n(c('V16-ESF-TEN-alquiler_mercado-S40-2025'))} % de los inquilinos a precio de mercado dedica más del 40 % de su renta a la vivienda, frente al {n(c('V16-ESF-TEN-prop_con_hipoteca-S40-2025'), 1)} % de los propietarios con hipoteca (2025). Frente a la compra, la dirección depende de la medida: con el valor tasado, una vivienda costaba {n(c('K3-RATIO-2015'), 1)} años de alquiler en 2015 y {n(c('K3-RATIO-2023'), 1)} en 2023 (el alquiler subió más); con el IPV, la compra subió más."],
             "Barras azul oscuro: precio de compra. Azul claro: alquiler de los contratos nuevos o declarados. Gris: alquiler de los contratos en vigor"),
       F(["ine_ipv", "mivau_vt", "notariado", "registradores", "serpavi", "ine_ipva", "ine_ipc", "gva", "eu_silc", "ine_censo", "bde_si", "ine_ecv"],
         "V19-P7-IPV-2015-2025, A23-P2, A23-A2, A23-A2b, A23-A3, A23-A6, A23-A8, A23-A10, V19-P7-IPVA-*, V19-P7-IPC-ALQ-2021-2024, CA-EU-alquiler_mercado-cambio_desde_2015, CA-EU-propiedad-cambio_desde_2015, V17-D3-TENENCIA-*, V17-B5-LTV, V16-ESF-TEN-*-S40-2025, K3-RATIO-*",
         "Ventanas distintas para compra (2015-2025) y alquiler (2015-2024): la última edición de cada fuente. Contratos nuevos de la Comunitat Valenciana: IPVA y fianzas de la Generalitat (de "
         f"{n(c('A23-A10', 'min'), 1)} a {n(c('A23-A10', 'max'), 1)} %). Tenencia: % de la población (Eurostat). Años de alquiler: valor tasado sobre alquiler de los contratos en vigor, por provincia; con otras medidas de precio, de {n(c('K3-RATIO-2015', 'min'), 1)} a {n(c('K3-RATIO-2015', 'max'), 1)} años en 2015."), "alquiler")


# ---------------- cuatro épocas comparadas (V8, V12); CICLOS (las cinco de V8) se usa en el anexo de econometría
CICLOS = [("P1", "1995-2007", "Expansión"), ("P2", "2008-2013", "Crisis"), ("P3", "2014-2019", "Recuperación"), ("P4", "2020-2022", "Pandemia"), ("P5", "2022-2026", "Tipos y demografía")]
EPOCAS = [("1995-2007", "Expansión", "P1", 0), ("2008-2013", "Crisis", "P2", 1), ("2014-2019", "Recuperación", "P3", 2), ("2022-2026", "Ciclo actual", "P5", 4)]
TERM_ = {k: A7.loc[a:b].terminadas.mean() for k, (a, b) in {"P1": (1995, 2007), "P2": (2008, 2013), "P3": (2014, 2019), "P5": (2022, 2025)}.items()}
CRED_ = {"P1": float(T7.credito_pib.dropna().loc["2007T4"]), "P2": float(T7.credito_pib.dropna().loc["2013T4"]), "P3": float(T7.credito_pib.dropna().loc["2019T4"]),
         "P5": c("V17-B5-CREDITO-PIB")}
MIG_ = {"P1": c("V12-B1-2003-2007-saldo_exterior") / 5, "P2": c("V19-P9-FLUJO-MEDIA-2008-2013"), "P3": c("V19-P9-FLUJO-MEDIA-2014-2019"),
        "P5": c("V19-P9-FLUJO-MEDIA-RECIENTE")}   # K34: Estadística de Migraciones (la serie de la pág. de horizonte); la expansión, sin esa serie, de V12-B1 (2003-2007)
# K33: precio real con el deflactor del PIB y las ventanas de la contabilidad (las mismas de la pág. de la subida y del gráfico de la pág. 4)
VEN18 = {"P1": "1995T1-2007T4", "P2": "2008T1-2013T4", "P3": "2014T1-2019T4", "P5": "2022T3-2026T2"}
REAL_ = {k: pct_real(c(f"V18-C5-{v}-00-NOEXPL-P")) for k, v in VEN18.items()}
FILAS_EP = [
    ("Precio real de compra", REAL_, lambda v: signo(v) + " %", "variación acumulada en el periodo"),
    ("Viviendas terminadas", {k: TERM_[k] / 1000 for _, _, k, _ in EPOCAS}, lambda v: n(v) + " mil", "media anual"),
    ("Saldo migratorio exterior", {k: MIG_[k] / 1000 for _, _, k, _ in EPOCAS}, lambda v: signo(v) + " mil", "media anual, Estadística de Migraciones; expansión: 2003-2007, otra fuente*"),
    ("Crédito para vivienda", CRED_, lambda v: n(v) + " %", f"% del PIB al final del periodo (máximo: {n(c('V19-P7-CREDITO-PIB-PICO'))} % en 2010)"),
]
ep = ['<table class="ep"><thead><tr><th></th>' + "".join(f"<th><span>{e(t)}</span><small>{e(a_)}</small></th>" for a_, t, _, _ in EPOCAS) + "</tr></thead><tbody>"]
for preg, vals, fmt, uni in FILAS_EP:
    mx = max(abs(v) for v in vals.values())
    celdas = "".join(f'<td><i class="{"neg" if vals[k] < 0 else ""}" style="width:{60 * abs(vals[k]) / mx:.0f}%"></i><b>{e(fmt(vals[k]))}</b></td>' for _, _, k, _ in EPOCAS)
    ep.append(f'<tr><th scope="row">{e(preg)}<small>{e(uni)}</small></th>{celdas}</tr>')
ep.append("</tbody></table>")
pagina("1", SEC["1"],
       f"No es 2007: frente a la expansión de 1995-2007 se terminan {n(TERM_['P1'] / TERM_['P5'], 1)} veces menos viviendas y el crédito pesa la mitad; lo que se repite es un saldo migratorio alto",
       "".join(ep) + '<ul class="row3">'
       f'<li><b>1995-2007:</b> subida financiada con crédito ({n(CRED_["P1"])} % del PIB al final de 2007, que siguió subiendo hasta el {n(c("V19-P7-CREDITO-PIB-PICO"))} % en 2010) y con {n(TERM_["P1"] / 1000)} mil viviendas terminadas al año.</li>'
       f'<li><b>2022-2026:</b> subida con producción baja ({n(TERM_["P5"] / 1000)} mil al año de media en 2022-2025) y desapalancamiento ({n(CRED_["P5"])} % del PIB); al menos un {n(c("V17-B5-SIN-HIPOTECA-MIN"))} % de las compras, sin hipoteca.</li>'
       f'<li><b>Común a ambos:</b> saldo migratorio alto, {n(MIG_["P5"] / 1000)} mil personas al año en 2022-2025 frente a {n(MIG_["P1"] / 1000)} mil en 2003-2007. La prueba de exuberancia GSADF (2007T1-2026T2) no detecta una aceleración explosiva en ninguna de las ocho ratios nacionales tras corregir las comparaciones múltiples (prueba de poca potencia: no descarta una sobrevaloración).</li></ul>',
       F(["mivau_vt", "mivau_fo", "mivau_prot", "ine_em", "ine_ecp", "ecb_bsi", "bde_si", "bde_ief26", "psy2015"], "V18-C5-*-00-NOEXPL-P, V12-B1-2003-2007-saldo_exterior, V19-P9-FLUJO-MEDIA-*, V19-P7-TERMINADAS-*, V19-P7-CREDITO-PIB-PICO, V17-B5-CREDITO-PIB, R1B-G-*",
         "Periodos fijados antes de estimar (1995T1-2007T4, 2008T1-2013T4, 2014T1-2019T4, 2022T3-2026T2); se omite 2020-2022 (pandemia). Precio real: valor tasado deflactado con el deflactor del PIB, como en la pág. §pg:historia§ y en la de la subida; "
         "% = 100 × (e<sup>Δ</sup> − 1) de la variación logarítmica. "
         "Terminadas: libres y protegidas. *Saldo migratorio: Estadística de Migraciones desde 2008; la expansión, con el crecimiento de la población menos el saldo vegetativo (con ajustes), en 2003-2007. "
         "GSADF (Phillips, Shi y Yu, 2015): el cociente IPV/renta da p = 0,01 sin corregir y q = 0,08 tras Benjamini-Hochberg, una señal débil."), "ciclos")

EUP = pd.read_csv(MAPAS / "europa_paises.csv").set_index("pais")
pagina("1", SEC["1"],
       f"Desde 2015, España es {int(c('V19-P9-EU-RANGO-PRECIO'))}.ª de 26 países de la UE en subida del precio real y {int(c('V19-P9-EU-RANGO-MIGRACION'))}.ª de 27 en saldo migratorio por habitante: destaca más por la migración que por el precio",
       abajo(mapa("europa_paises"),
             [f"Precio real 2015-2025: España ocupa el puesto {int(c('V19-P9-EU-RANGO-PRECIO'))} de 26 países con dato (+{n(EUP.loc['ES', 'precio_real_desde_2015_pct'])} %), por detrás de Portugal, Países Bajos, Hungría o Chequia.",
              f"Saldo migratorio por habitante: puesto {int(c('V19-P9-EU-RANGO-MIGRACION'))} de 27 ({n(EUP.loc['ES', 'migracion_neta_por_mil'], 1)} por 1.000 habitantes, último año). El orden depende de la ventana: en 2022-2025, España es {int(c('V19-P9-EU-RANGO-PRECIO-2022'))}.ª de {int(c('V19-P9-EU-N-PRECIO-2022'))} en precio y {int(c('V19-P9-EU-RANGO-MIGRACION-2022'))}.ª de {int(c('V19-P9-EU-N-MIGRACION-2022'))} en saldo migratorio.",
              f"Licencias algo por encima de la mediana de la UE ({n(c('CA-EU-permisos_1000-nivel'), 1)} frente a {n(mediana_ue('CA-EU-permisos_1000-nivel'), 1)} por 1.000 habitantes): licencias en la media con una población que crece como pocas."],
             ""),
       F(["eu_hpi", "eu_silc", "eu_k32"], "V19-P9-EU-RANGO-*, V19-P9-EU-N-*, CA-EU-permisos_1000-nivel",
         "Índice de precios de Eurostat deflactado por el IPCA de cada país; migración neta con ajustes estadísticos."), "europa")

# ================================================================== II. Por qué
an = A7.loc[1995:2025]
TOPE_C = 100000 * (int(an.terminadas.max() / 100000) + 1.15)   # escala con holgura sobre el máximo (el rótulo del pico no invade el título)
cols = "".join(f'<div class="col" title="{a_}: {n(v)}"><i style="height:{100 * v / TOPE_C:.1f}%"></i><span>{a_ if a_ % 5 == 0 else ""}</span></div>'
               for a_, v in an.terminadas.items())
# revisión del autor (pág. 7): cada línea discontinua con su nombre, su cifra y su origen junto a ella, y el hueco de 2021-2025 sombreado y rotulado
NC_ = len(an)
I0_ = list(an.index).index(2012) / NC_ * 100                        # rótulos de las líneas sobre la zona baja (2012-2025), sin barras debajo
I21_ = list(an.index).index(2021) / NC_ * 100
refs = (f'<div class="hl" style="bottom:{100 * HOG_ANUAL / TOPE_C:.2f}%"></div><div class="hl h2" style="bottom:{100 * NEC10 / TOPE_C:.2f}%"></div>'
        f'<div class="hlab" style="left:{I0_:.2f}%;bottom:{100 * HOG_ANUAL / TOPE_C:.2f}%"><b class="cy">Línea azul: hogares nuevos al año, media 2021-2025 (INE): {mil(HOG_ANUAL)}</b></div>'
        f'<div class="hlab" style="left:{I0_:.2f}%;bottom:{100 * NEC10 / TOPE_C:.2f}%"><b>Línea gris: necesaria para cerrar en 2036 (no en 2041): {mil(NEC10)}</b><br>'
        f'cubre los hogares que proyecta el INE, la reposición del parque y la brecha acumulada (cálculo del estudio)</div>'
        f'<div class="hueco" style="left:{I21_:.2f}%;bottom:{100 * TER_2125 / TOPE_C:.2f}%;height:{100 * (HOG_ANUAL - TER_2125) / TOPE_C:.2f}%">'
        '<svg aria-hidden="true"><defs><pattern id="phueco" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
        '<rect width="3" height="7" fill="#0096D6" fill-opacity=".3"/></pattern></defs><rect width="100%" height="100%" fill="url(#phueco)"/></svg>'   # rayado en SVG, no degradado CSS
        f'<span><b>Hueco 2021-2025: {mil(round(HOG_ANUAL, -3) - round(TER_2125, -3))} al año</b> →<br>hogares nuevos sin vivienda terminada</span></div>')
ejes = "".join(f'<div class="gl" style="bottom:{100 * v / TOPE_C:.2f}%"><span>{mil(v)}</span></div>' for v in (100000, 200000, 300000, 400000, 500000, 600000, 700000))
pico_ = an.terminadas.idxmax()
g = (f'<div class="cols">{ejes}{refs}{cols}'
     f'<div class="vl" style="left:{100 * (list(an.index).index(pico_) + .5) / len(an):.2f}%;bottom:{100 * an.terminadas.max() / TOPE_C:.2f}%">'
     f'Máximo: {mil(an.terminadas.max())} en {pico_}</div>'
     '<div class="bleg"><i></i>Barras: viviendas terminadas cada año</div>'   # revisión del autor (pág. 7): leyenda aparte y el máximo pegado a su barra
     # revisión del autor (pág. 7): el déficit acumulado se ve en el gráfico, ligado al hueco rayado
     f'<div class="defc"><b>Déficit acumulado 2021-2025: unas {mil(c("V19-P7-DEFICIT-2021-2025"))} viviendas</b><br>'
     f'De {mil(c("V19-P7-DEFICIT-2021-2025", "min"))} a {mil(c("V19-P7-DEFICIT-2021-2025", "max"))} según cómo se midan hogares y oferta; '
     f'con los hogares de la ECP (los del gráfico), unas {mil(c("V19-P7-DEFICIT-ECP-2021-2025"))}.</div>'
     '</div>')                                               # sin rótulo de 2025 sobre la última barra: lo tapaba el hueco (la cifra está en la nota 1)
pagina("2", SEC["2"],
       "Se forman más de dos hogares y medio por cada vivienda terminada: la producción es menos de una sexta parte de la de 2005-2007",
       ancho(g, [f"{mil(TER_2125)} viviendas terminadas al año frente a {mil(HOG_ANUAL)} hogares nuevos al año, medias del mismo periodo (2021-2025). El ritmo de 2024-2025, {mil(PROD)}, es la base de los escenarios.",
                f"Sumado por provincias con las bajas estimadas y con la demanda latente de los jóvenes que siguen en el hogar familiar, el atraso es de {mill(c('B1-H2'), 1)} millones de viviendas (glosario, pág. 2).",
                f"La línea gris ({mil(NEC10)}, cerrar en diez años) queda por encima de la azul ({mil(HOG_ANUAL)}) aunque el INE proyecta menos hogares nuevos en 2026-2035: además de esos hogares, cubre la reposición y el déficit. Cerrar en 2041 exige {RMP41} al año desde 2031 (pág. §pg:cuando§)."],
            "Barras: viviendas terminadas al año (libres con certificado de fin de obra y protegidas con calificación definitiva), 1995-2025. Línea azul discontinua: hogares nuevos al año, media 2021-2025 (INE, Estadística Continua de Población). Línea gris discontinua (cálculo del estudio): producción anual constante que en 2026-2035 absorbería los hogares nuevos proyectados por el INE y la reposición del parque y cerraría la brecha a 1-1-2036. Zona rayada: hueco de 2021-2025 entre los hogares nuevos y las viviendas terminadas. Ambas líneas son medias anuales, no series anuales."),
       F(["mivau_fo", "mivau_prot", "ine_ecp", "bde_ia25"], "V19-P7-TERMINADAS-MEDIA-*, V19-P7-TERMINADAS-LIBRES-MEDIA-2021-2025, V19-P8-HOGARES-CAMBIO-2021-2026, V19-P1-PROD-CIERRE-2036, B1-H2, V19-P7-DEFICIT-2021-2025",
         f"Terminadas: libres (certificados de fin de obra) más protegidas (calificaciones definitivas), la misma oferta que descuenta el déficit; solo libres, {mil(c('V19-P7-TERMINADAS-LIBRES-MEDIA-2021-2025'))} al año en 2021-2025. Las terminadas no descuentan la reposición del parque ni la vivienda secundaria; el déficit es una cota con supuestos explícitos."), "porque")
# ---------------- por qué no se construye más (dimensión pedida por el autor, 2026-12-06)
CMPF = [("Viviendas terminadas al año: 2024-2025 sobre 2005-2007", 100 * PROD / BOOM, "c1"),
        ("Crédito a construcción e inmobiliarias: 2025 sobre el máximo de 2008", 100 * c("CA-CR-saldo-2025") / c("CA-CR-saldo-pico"), "c1"),
        ("Ocupados en la construcción: 2025 sobre 2007", 100 * c("V17-D3-OCUPADOS-CONSTRUCCION") / c("V17-D3-OCUPADOS-CONSTRUCCION", "max"), "c1"),
        ("Coste laboral real de la construcción: 2025 sobre 2007", 100 * c("V17-D3-COSTE-MANO-OBRA-REAL"), "c2"),
        ("Solares (suelo urbano vacante): 2026 sobre 2012", 100 + c("V19-P4-SOLARES-VAR"), "c2")]
FREN = [("Margen: precio frente a coste",
         f"Solo en {int(N_BANDA['alto'])} de {N_PROV} provincias la vivienda de hasta 5 años se vende por encima de 1,25 veces el coste mínimo de producirla; en {int(N_BANDA['bajo'])}, por debajo de 0,75. Desde 2014 el coste de construcción subió {n(-c('R1C-013'), 1)} puntos menos que el precio.",
         "En la mayor parte del territorio: sin margen no se promueve vivienda libre", "funciona"),
        ("Suelo y planeamiento",
         f"El suelo urbano se encareció más que la vivienda en {int(c('V19-P4-PROV-SUELO-SUBE-MAS'))} provincias (2014-2016 a 2022-2024); el planeamiento prevé {SUELO_TXT}; transformar suelo lleva 10-15 años (CNMC).",
         "En las grandes áreas donde sí hay margen", "largo"),
        ("Financiación del promotor",
         f"El crédito a construcción e inmobiliarias suma {n(c('CA-CR-saldo-2025') / 1, 1)} mil millones de euros, un {n(-c('CA-CR-saldo-caida'))} % menos que en 2008. Con cien puntos básicos más de tipo, la estimación de visados a dos años es negativa ({n(c('V18-E7-A1-vis'), 1)} y {n(c('V18-E7-R3-vis'), 1)} % según la muestra), pero no significativa: los intervalos incluyen el cero.",
         "En todo el territorio", ""),
        ("Mano de obra",
         f"{n(c('V17-D3-OCUPADOS-CONSTRUCCION') / 1000, 2)} millones de ocupados en la construcción frente a {n(c('V17-D3-OCUPADOS-CONSTRUCCION', 'max') / 1000, 2)} en 2007; cerrar la brecha en 2041 exige unos {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041'))} más. El coste laboral real apenas ha subido ({n(c('V17-D3-COSTE-MANO-OBRA-REAL'), 2)} veces el de 2007).",
         "Al multiplicar la producción", "cuando"),
        ("Licencias y plazos", "Sin estadística pública homogénea de plazos de licencia: pendiente de medir.", "Sin medir", "")]
tbf = "".join(f"<tr><td><b>{e(a_)}</b></td><td>{e(b_)}</td><td>{e(d_)}" + (f' <span class="pgr">(pág. §pg:{k_}§)</span>' if k_ else "") + "</td></tr>" for a_, b_, d_, k_ in FREN)
pagina("2", SEC["2"],
       f"Se construye poco donde la vivienda nueva no supera su coste de reposición en más de un 25 % ({N_PROV - int(N_BANDA['alto'])} de {N_PROV} provincias); donde sí lo supera, las restricciones señaladas son el suelo y los plazos, y el saldo nominal del crédito al promotor es un {n(-c('CA-CR-saldo-caida'))} % menor que en 2008",
       f'<div class="bcomp"><h4>Lo que hay hoy frente al ciclo anterior (ciclo anterior = 100)</h4>{barras(CMPF, 125, marca=100, marca_txt="Ciclo anterior = 100")}</div>'
       f'<table class="stack med frn"><thead><tr><th>Qué frena</th><th>Qué muestran los datos</th><th>Dónde frena</th></tr></thead><tbody>{tbf}</tbody></table>'
       '',
       F(["mivau_fo", "mivau_prot", "bde_cr", "ine_epa", "ine_imm", "catastro", "mivau_suelo", "mivau_vt", "eu_cc", "mivau_siu", "cnmc"],
         "V19-P7-TERMINADAS-MEDIA-*, CA-CR-saldo-*, V17-D3-OCUPADOS-CONSTRUCCION, V17-D3-COSTE-MANO-OBRA-REAL, V19-P4-*, V19-P6-PROV-Q-*, R1C-013, V19-P5-SIU-PENDIENTES-*, V18-E7-A1-vis, V18-E7-R3-vis, V19-P1-EMPLEO-INCREMENTO-2041",
         "<b>Orden:</b> no hay un reparto causal medido entre estos frenos; lo que ordena los datos es el territorio: donde no hay margen se construye poco y, donde lo hay, las restricciones señaladas son el suelo, los plazos y la mano de obra. Solares: territorio común. Coste laboral: mano de obra de la construcción, deflactado. Coste frente a precio: costes de Eurostat frente al valor tasado (con otras medidas, hasta "
         f"{n(-c('R1C-013', 'min'), 1)} puntos). Visados: vectores autorregresivos, muestras 2008-2026 y 2008-2022."), "noconstruye")


# ---------------- de cada 100 hogares nuevos (aclaración pedida por el autor)
H_POB, H_EDAD, H_JEF = c("V17-D3-HOGARES-MOTOR-POBLACION"), c("V17-D3-HOGARES-MOTOR-EDAD"), c("V17-D3-HOGARES-MOTOR-JEFATURA")
H_EXT = c("V17-D3-HOGARES-ORIGEN-NACIDOS-EXTRANJERO")
H_TOT = c("V19-P8-HOGARES-CAMBIO-2021-2026")                 # cifra de referencia: ECP revisada (K29)
H_TOT16 = c("V17-D3-HOGARES-CAMBIO-2021-2026")              # edición de la ECP con la que se hizo la descomposición
H_COMP = H_TOT16 - H_POB - H_EDAD - H_JEF                     # composición por nacionalidad (resto de la identidad contable de V16)
base100 = H_POB + H_EDAD                                     # componentes positivos; la jefatura resta poco (se dice en el texto)
K_EXT = round(100 * H_EXT / base100)
K_ESP = round(100 * (H_POB - H_EXT) / base100)
K_EDAD = 100 - K_EXT - K_ESP
waf = "".join(f'<i class="{cl}"></i>' for cl in ["w1"] * K_EXT + ["w2"] * K_ESP + ["w3"] * K_EDAD)
leyw = (f'<div class="wl"><span><i class="w1"></i><b>{K_EXT}</b> crecimiento de la población nacida en el extranjero</span>'
        f'<span><i class="w2"></i><b>{K_ESP}</b> crecimiento de la población nacida en España</span>'
        f'<span><i class="w3"></i><b>{K_EDAD}</b> envejecimiento: más personas en edades con hogares pequeños</span></div>')
SEG100 = ('<div class="s100">'
          + "".join(f'<div class="sgx {k}" style="flex:{v} 1 0"><span>{v}</span></div>' for k, v in [("w1", K_EXT), ("w2", K_ESP), ("w3", K_EDAD)])
          + '</div><div class="s100l">'
          + "".join(f'<div><i class="{k}"></i><b>{v}</b> {t}</div>' for k, v, t in [
              ("w1", K_EXT, "más población nacida en el extranjero"),
              ("w2", K_ESP, "más población nacida en España"),
              ("w3", K_EDAD, "envejecimiento: más personas en edades en que se vive solo o en pareja")]) + "</div>")
pagina("2", SEC["2"],
       f"Entre el 1-1-2021 y el 1-1-2026 se formaron {mill(H_TOT, 2)} millones de hogares más: de cada 100 que aportan los componentes positivos, unos {K_EXT} corresponden a la población nacida en el extranjero y unos {K_EDAD} al envejecimiento",
       ancho(SEG100,
            [f"El saldo vegetativo es negativo desde 2017: la población creció {mill(c('V19-P8-POB-CRECIMIENTO'), 1)} millones desde 2015 porque el saldo migratorio (con ajustes estadísticos) aportó {mill(c('V19-P8-RESIDUO-MIGRACION'), 1)} y el vegetativo restó {mill(c('V19-P8-RESIDUO-MIGRACION') - c('V19-P8-POB-CRECIMIENTO'), 1)}.",
             "Es una descomposición contable, no una atribución causal: cada hogar demanda una vivienda con independencia de su origen, y ningún dato indica que un hogar inmigrante presione más que otro equivalente.",
             f"Difiere la tenencia: vive de alquiler el {n(c('V17-D3-TENENCIA-ALQUILER-EXTR'))} % de los hogares con persona de referencia nacida fuera y el {n(c('V17-D3-TENENCIA-ALQUILER-ESP'))} % del resto, por lo que la presión se concentra en el alquiler."],
            f"Componentes positivos del aumento de hogares del 1-1-2021 al 1-1-2026 ({mill(H_POB + H_EDAD, 2)} millones), sobre 100. Restan la composición por nacionalidad ({mil(H_COMP)}) y la jefatura ({mil(H_JEF)}): aumento neto, {mill(H_TOT, 2)} millones"),
       F(["ine_ecp", "ine_censo"], "V19-P8-HOGARES-CAMBIO-2021-2026, V17-D3-HOGARES-CAMBIO-2021-2026, V17-D3-HOGARES-MOTOR-POBLACION, V17-D3-HOGARES-MOTOR-EDAD, V17-D3-HOGARES-MOTOR-JEFATURA, V17-D3-HOGARES-ORIGEN-NACIDOS-EXTRANJERO, V19-P8-RESIDUO-MIGRACION, V17-D3-TENENCIA-*",
         f"Descomposición de Shapley anual: {mil(H_POB)} hogares por tamaño de la población, {mil(H_EDAD)} por estructura por edad, {mil(H_COMP)} por composición por nacionalidad y {mil(H_JEF)} por tasas de jefatura (suma: {mil(H_TOT16)}, con la edición de la ECP de la descomposición; la ECP revisada da {mil(H_TOT)}); base 100 = suma de los dos componentes positivos. "
         f"La parte de la población nacida en el extranjero ({mil(H_EXT)}; de {mil(c('V17-D3-HOGARES-ORIGEN-NACIDOS-EXTRANJERO', 'min'))} a {mil(c('V17-D3-HOGARES-ORIGEN-NACIDOS-EXTRANJERO', 'max'))}) es ilustrativa: aplica las mismas tasas de jefatura por edad a toda la población. "
         f"Hogares con persona de referencia de nacionalidad extranjera en 2021: {n(c('V12-B3-hogares-ext'), 1)} %."), "hogares")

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


acc = '<div class="acc"><div class="acl"><span><i class="c1"></i>Inmigración (elasticidad de la literatura)</span><span><i class="c3"></i>Tipos de interés (literatura)</span><span><i class="c2"></i>No atribuible a estos factores</span></div>'
for et, ob, e3, e7, ne in filas_c:
    pos = [(v, cl) for v, cl in ((e3, "c1"), (e7, "c3"), (ne, "c2")) if v > 0]
    neg = [(v, cl) for v, cl in ((e3, "c1"), (e7, "c3"), (ne, "c2")) if v < 0]
    acc += (f'<div class="ar"><span class="an">{et}<small>variación real {("+" if ob > 0 else "") + n(ob, 1)} puntos de variación logarítmica</small></span><span class="at">'
            f'<span class="neg" style="width:{100 * IZQ / (IZQ + DER):.2f}%">{"".join(seg(v, cl) for v, cl in neg)}</span><span class="pos" style="width:{100 * DER / (IZQ + DER):.2f}%">{"".join(seg(v, cl) for v, cl in pos)}</span></span></div>')
acc += (f'<div class="aax"><span></span><span class="at" style="--z:{100 * IZQ / (IZQ + DER):.2f}%"><em style="left:0">−{IZQ}</em><em style="left:var(--z)">0</em>'
        f'<em style="left:100%">+{DER} puntos log</em></span></div></div>')
f22 = filas_c[-1]
SUB = pct_real(f22[1])                                # subida real 2022T3-2026T2, en %
CU = {k: 100 * v / f22[1] for k, v in (("e3", f22[2]), ("e7", f22[3]), ("ne", f22[4]))}   # parte de la subida (log) asociada a cada bloque
CI = {"e3": [100 * c("V18-C5I-2022T3-2026T2-00-E3-P", m_) / f22[1] for m_ in ("min", "max")],
      "e7": [100 * c("V18-C5I-2022T3-2026T2-00-E7-P", m_) / f22[1] for m_ in ("min", "max")]}
# revisión del autor (pág. 9, «¿cómo puede ir de -20 a 42?»): los estudios del metaanálisis de la inmigración (B5, factor E3) y su signo
E3_ = pd.read_csv(RAIZ / "output" / "v18" / "f5" / "magnitudes_estudios.csv").query("factor == 'E3' and entra_en_B5 == 'sí'")
_PAIS = {"España": "España", "EE. UU.": "Estados Unidos", "Alemania": "Alemania", "Reino Unido": "Inglaterra y Gales"}
def _paises(t):
    p = list(dict.fromkeys(_PAIS.get(x, x) for x in t.pais))
    return ", ".join(p[:-1]) + " y " + p[-1] if len(p) > 1 else p[0]
E3_POS, E3_NEG = E3_[E3_.valor > 0].valor, E3_[E3_.valor < 0].valor
E3_POS_PAISES, E3_NEG_PAISES = _paises(E3_[E3_.valor > 0]), _paises(E3_[E3_.valor < 0])
BIG = ('<div class="bigb">'
       + "".join(f'<div class="bgs {k}" style="flex:{v} 1 0"><b>{n(v)} %</b><span>{t}</span></div>' for k, v, t in [
           ("c1", CU["e3"], "Inmigración"),
           ("c3", CU["e7"], "Tipos de interés (solo la bajada desde 2024)"),
           ("c2", CU["ne"], "Sin reparto fiable: oferta, renta, crédito más allá de los tipos, expectativas")])
       + "</div>"
       + f'<p class="cmpx"><b>Por qué la inmigración va de {n(CI["e3"][0])} % a +{n(CI["e3"][1])} %:</b> los estudios publicados no coinciden ni en el signo (abajo, 1 y 2). Con el más bajo, la inmigración restaría un {n(-CI["e3"][0])} % a la subida; con el más alto, explicaría el {n(CI["e3"][1])} %. El {n(CU["e3"])} % es la estimación central: es desacuerdo entre estudios, no un intervalo de confianza.</p>')
CANDS = [("Oferta escasa", f"Se terminan {mil(TER_2125)} viviendas al año frente a {mil(HOG_ANUAL)} hogares nuevos (2021-2025); sin elasticidad válida para España", "Hecho; sin magnitud en el precio"),
         ("Crédito, más allá de los tipos", f"El crédito para vivienda está en el {n(c('V17-B5-CREDITO-PIB'))} % del PIB, lejos del máximo del {n(c('V19-P7-CREDITO-PIB-PICO'))} % en 2010", "Hecho; sin magnitud en el precio"),
         ("Empleo y renta", f"A corto plazo, un 1 % más de renta va con un {n(c('V18-F1-R1'), 2)} % más de precio", "Asociación débil"),
         ("Expectativas", "No hay datos públicos para medirlas; encajan con una subida común a todo el país", "No medido")]
CAND = ('<table class="cand cand2"><thead><tr><th>Candidatos para el 69 % restante</th><th>Qué indican los datos (fuerza de la evidencia)</th></tr></thead><tbody>'
        + "".join(f"<tr><td><b>{e(a_)}</b></td><td>{e(b_)} <span class=\"fz\">({e(c_[0].lower() + c_[1:])})</span></td></tr>" for a_, b_, c_ in CANDS) + "</tbody></table>")
pagina("2", SEC["2"],
       f"Del +{n(SUB, 1)} % real desde 2022, la literatura asocia un {n(CU['e3'])} % a la inmigración y un {n(CU['e7'])} % ({n(CI['e7'][0])}-{n(CI['e7'][1])} %) a la bajada de tipos desde 2024; el resto no tiene un reparto fiable",
       ancho(f'<h4>Parte de la subida real del precio de la vivienda (2022T3-2026T2, +{n(SUB, 1)} %) asociada a cada factor con las magnitudes de la literatura</h4>{BIG}{CAND}',
             [f"<b>Cuándo sube el precio.</b> Los inmigrantes que llegan forman hogares y demandan vivienda. Si esa demanda se suma a la de los residentes en un mercado con poca oferta, el precio sube: en {E3_POS_PAISES}, de +{n(E3_POS.min(), 1)} a +{n(E3_POS.max(), 1)} % por cada 1 % más de población.",
              f"<b>Cuándo no.</b> Si parte de los residentes se va a otras zonas: en {E3_NEG_PAISES} ({n(E3_NEG.max(), 1)} %) se marcharon sobre todo los de renta alta (Sá, 2015); dentro de una ciudad sube el conjunto y bajan los barrios con más llegadas (Accetturo et al., 2014). En España el signo cambió con el ciclo y entre regiones (Torres-Téllez y Montero-Soler, 2023).",
              f"<b>Lo que sí se sabe.</b> Entre el {n(c('V17-D3-VARIANZA-COMUN-VALOR-TASADO'))} % y el {n(c('V17-D3-VARIANZA-COMUN-IPV-CCAA'))} % de la variación anual del precio es común a todo el país (cuota de la varianza de las variaciones anuales): los factores locales (turísticos, grandes tenedores) difícilmente explican por sí solos la subida nacional."],
             ""),
       F(["go2013", "saiz2007", "sa2015", "acc2014", "tm2023", "mivau_vt", "ine_cnt", "ine_ipv"], "V18-C5-*-00-NOEXPL-P, V18-C5I-*-00-E3-P, V18-C5I-*-00-E7-P, V18-C5I-2022T3-2026T2-00-E9-P, V19-P7-TIPOS-PARTE-VENTANA-COMPLETA, V19-P7-IPV-REAL-2022T3-2026T2, V18-AUX-JE-NOEXPL-*-P, V17-B5-CREDITO-PIB, V19-P7-CREDITO-PIB-PICO, V18-F1-R1, V17-D3-VARIANZA-COMUN-*",
         f"Contabilidad con elasticidades publicadas, no una atribución causal; las partes se miden sobre la variación logarítmica ({n(f22[1], 1)} puntos log), la que se puede sumar. Inmigración: {n(f22[2], 1)} puntos log ({n(c('V18-C5I-2022T3-2026T2-00-E3-P', 'min'), 1)} a {n(c('V18-C5I-2022T3-2026T2-00-E3-P', 'max'), 1)}); "
         f"tipos: {n(f22[3], 1)} ({n(c('V18-C5I-2022T3-2026T2-00-E7-P', 'min'), 1)} a {n(c('V18-C5I-2022T3-2026T2-00-E7-P', 'max'), 1)}); sin reparto: {n(f22[4], 1)}. Precio: valor tasado deflactado con el deflactor del PIB. "
         f"La ventana empieza en 2022T3, fijada antes de estimar; no se han probado otras para no elegir la que más convenga. La parte de los tipos solo recoge la bajada del tipo hipotecario de los ocho últimos trimestres de la ventana; con la subida anterior incluida sería negativa. La de la inmigración usa la variación de la población extranjera de 2022-2024, último dato provincial; no incluye 2025. Tipos: de {n(CI['e7'][0])} a {n(CI['e7'][1])} % con solo la bajada desde 2024 y {n(c('V19-P7-TIPOS-PARTE-VENTANA-COMPLETA'))} % con la subida de 2022-2023. Con el IPV del INE la subida real es del +{n(c('V19-P7-IPV-REAL-2022T3-2026T2'), 1)} % y las partes son menores. El modelo macroeconómico del anexo usa otro método y no se suma a esta contabilidad. Componente común: bootstrap de provincias."), "subida")

# ================================================================== III. Dónde
TP = pd.read_csv(MAPAS / "espana_poblacion_viviendas.csv", dtype={"cod_prov": str}).set_index("cod_prov")
pagina("3", SEC["3"],
       f"La población crece en Madrid, el arco mediterráneo y Andalucía oriental: las seis mayores áreas urbanas suman el {n(c('V19-P5-CUOTA-POB-6AREAS'))} % del aumento de 2015-2025 ({n(c('V19-P5-CUOTA-POB-6AREAS-2020-2025'))} % en 2020-2025)",
       abajo(mapa("espana_poblacion_viviendas"),
             [f"<b>Por qué ahí:</b> la población crece donde crece el empleo. Las seis grandes áreas captaron el {n(c('V19-P5-CUOTA-EMP-6AREAS'))} % de los afiliados nuevos (diciembre de 2015 a diciembre de 2024, último dato por área) y la inmigración va a donde hay trabajo (pág. siguiente). En el interior, muchas provincias pierden población: allí el problema es de demanda.",
              f"<b>Misma escala, mismo periodo:</b> de 2015 a 2024 la población de Madrid crece un {n(TP.loc['28', 'pob_crec_pct'], 1)} % y la de Málaga un {n(TP.loc['29', 'pob_crec_pct'], 1)} %; su parque, por viviendas libres terminadas, un {n(TP.loc['28', 'parque_crec_pct'], 1)} % y un {n(TP.loc['29', 'parque_crec_pct'], 1)} %. En {n(c('V19-P9-PROV-PARQUE-CREC-MENOS-4'), 0)} de 52 provincias el parque crece menos de un 4 % (mediana, {n(c('V19-P9-PROV-PARQUE-CREC-MEDIANA'), 1)} %).",
              f"<b>Por cada 100 habitantes nuevos,</b> viviendas libres terminadas: Madrid {n(TP.loc['28', 'viv_por_100_hab_nuevos'])}, Barcelona {n(TP.loc['08', 'viv_por_100_hab_nuevos'])}, Valencia {n(TP.loc['46', 'viv_por_100_hab_nuevos'])} y Málaga {n(TP.loc['29', 'viv_por_100_hab_nuevos'])}. Viviendas nuevas del Catastro: {n(c('V19-P5-VIV-POR-100-HAB-6AREAS'))} en las seis áreas y {n(c('V19-P5-VIV-POR-100-HAB-RESTO'))} en el resto en 2015-2025, pero {n(c('V19-P5-VIV-POR-100-HAB-6AREAS-2020-2025'))} y {n(c('V19-P5-VIV-POR-100-HAB-RESTO-2020-2025'))} en 2020-2025: la diferencia viene de los primeros años.",
              ],
             ""),
       F(["ine_ecp", "ine_c2011", "segsoc", "mivau_fo", "mivau_au", "catastro"], "V19-P5-CUOTA-*, V19-P5-VIV-POR-100-HAB-*, V19-P9-PROV-*",
         f"Mapas: población a 1 de enero de 2015 y de 2024; derecha, libres terminadas en 2015-2023 sobre el parque de 2015 (Censo 2011 más libres terminadas en 2011-2014), mismos tramos; sin bajas, que lo sobrestiman, ni protegidas, que lo subestiman. Seis mayores áreas: las seis más pobladas del Atlas de las Áreas Urbanas ({SEIS_TXT}), con todos los municipios. Viviendas nuevas: aumento del Catastro, sin el área de Bilbao (territorio foral)."), "donde")

CAPS = pd.read_csv(MAPAS / "europa_capitales.csv")
NOM_P = {"FI": "Finlandia (Helsinki)", "IE": "Irlanda (Dublín)", "DK": "Dinamarca (Copenhague)", "CZ": "Chequia (Praga)", "SK": "Eslovaquia (Bratislava)", "AT": "Austria (Viena)",
         "EL": "Grecia (Atenas)", "SE": "Suecia (Estocolmo)", "PL": "Polonia (Varsovia)", "HU": "Hungría (Budapest)", "NL": "Países Bajos (Ámsterdam)", "ES": "España (Madrid)",
         "FR": "Francia (París)", "BE": "Bélgica (Bruselas)", "DE": "Alemania (Berlín)", "IT": "Italia (Roma)", "PT": "Portugal (Lisboa)", "RO": "Rumanía (Bucarest)", "BG": "Bulgaria (Sofía)"}
CAPS = CAPS.assign(dif=CAPS.parte_empleo_creado_pct - CAPS.peso_empleo_2015_pct).sort_values("dif", ascending=False)
ESC = 62.0
cb = ['<div class="dmb"><h4>Región de la capital: peso en el empleo del país en 2015 (○) y parte del empleo creado en 2015-2025 (●)</h4>'
      '<div class="dmr ax"><span></span><span class="dmt">' + "".join(f'<em style="left:{100 * v / ESC:.1f}%">{v} %</em>' for v in (0, 10, 20, 30, 40, 50, 60)) + '</span><span></span></div>']
REJ = "".join(f'<i class="gv" style="left:{100 * v / ESC:.1f}%"></i>' for v in (0, 10, 20, 30, 40, 50, 60))   # rejilla con líneas, sin degradado (el autor no quiere fondo de color)
for r in CAPS.itertuples():
    a_, b_ = r.peso_empleo_2015_pct, max(r.parte_empleo_creado_pct, 0)
    lo, hi = sorted((a_, b_))
    cl = " es" if r.pais == "ES" else (" men" if b_ < a_ else "")
    cb.append(f'<div class="dmr{cl}"><span>{e(NOM_P.get(r.pais, r.nombre))}</span><span class="dmt">{REJ}<i class="ln" style="left:{100 * lo / ESC:.1f}%;width:{100 * (hi - lo) / ESC:.1f}%"></i>'
              f'<i class="pa" style="left:{100 * a_ / ESC:.1f}%"></i><i class="pb" style="left:{100 * b_ / ESC:.1f}%"></i></span>'
              f'<b>{n(a_, 1)} → {n(r.parte_empleo_creado_pct, 1)} %</b></div>')
cb.append('<p class="dmn">Ordenado por lo que la capital capta por encima de su peso. En gris claro, los países donde capta menos que su peso.</p></div>')
pagina("3", SEC["3"],
       f"La concentración del empleo es un patrón europeo: en {int(c('V19-P9-EU-CAPITALES-MAS-QUE-SU-PESO'))} de {len(CAPS)} países, la región de la capital capta más empleo nuevo que su peso",
       f'<div class="ex wide dmw">{"".join(cb)}</div>'
       '<ul class="row3">'
       f'<li><b>Por qué, según la literatura: economías de aglomeración.</b> Mercados de trabajo más grandes mejoran el emparejamiento entre empresas y trabajadores y aceleran el aprendizaje; en España, la prima salarial de las grandes ciudades crece con la experiencia acumulada en ellas (De la Roca y Puga, 2017).</li>'
       f'<li><b>Qué empleo:</b> servicios intensivos en conocimiento, el {n(c("V19-P9-EU-MADRID-KIS"))} % del empleo en Madrid frente al {n(c("V19-P9-EU-ESPANA-KIS"))} % en España. Las cinco provincias con más empleo en 2015 tenían el {n(c("V19-P9-PROV-TOP5FIJO-PESO-EMPLEO-2015"))} % y captaron el {n(c("V19-P9-PROV-TOP5FIJO-CUOTA-EMPLEO-NUEVO"))} % del empleo nuevo en 2015-2025 (el {n(c("V19-P9-PROV-TOP5FIJO-PESO-EMPLEO-FINAL"))} % en 2025): el empleo se concentra más.</li>'
       f'<li><b>España, menos extrema:</b> Madrid tenía el {n(c("V19-P9-EU-MADRID-PESO-EMPLEO"))} % del empleo y captó el {n(c("V19-P9-EU-MADRID-PARTE-EMPLEO-CREADO"))} % del nuevo; Praga, Viena o Varsovia, de dos a más de tres veces su peso. El problema español es que la vivienda no acompaña al empleo.</li></ul>',
       F(["eu_k32", "drp2017", "hm2019", "ec_plan"], "V19-P9-EU-*, V19-P9-PROV-TOP5FIJO-*",
         ""
         "Capital: región NUTS 2 que la contiene; empleo de 15 a 64 años (encuesta europea de población activa). Países con empleo creciente y dato completo."), "concentra")

pagina("3", SEC["3"],
       f"Madrid no cabe en Madrid: el municipio prevé {n(c('V19-P9-MAD-PENDIENTES-CAPITAL'), 2)} viviendas por hogar nuevo, y quien se muda dentro de España va a Guadalajara y Toledo, con suelo pero lejos del empleo",
       abajo(mapa("madrid_municipios"),
             [f"Población 2015-2025: municipio de Madrid +{n(c('V19-P9-MAD-POB-CAPITAL'))} %, resto de la provincia +{n(c('V19-P9-MAD-POB-RESTO-PROVINCIA'))} %, Guadalajara y Toledo +{n(c('V19-P9-MAD-POB-GUADALAJARA-TOLEDO'))} %. Saldo interior 2015-2023: Guadalajara {signo(c('V19-P9-PROV-GUADALAJARA-SALDO-INTERIOR'))} y Toledo {signo(c('V19-P9-PROV-TOLEDO-SALDO-INTERIOR'))} por 1.000 habitantes.",
              f"Municipio de Madrid: {n(c('V19-P9-MAD-PENDIENTES-CAPITAL'), 2)} viviendas pendientes en el planeamiento (SIU) por hogar nuevo proyectado 2026-2040, sin contar el déficit acumulado.",
              f"<b>Qué implica:</b> el problema de Madrid no se resuelve dentro de Madrid. El {n(c('V19-P10-DESPL-40MIN-MADRID'))} % de quienes viven en la capital y se desplazan tardan 40 minutos o más al día (España, {n(c('V19-P10-DESPL-40MIN-ESPANA'))} %); en Guadalajara y Toledo, el {n(c('V19-P10-DESPL-40MIN-GUADALAJARA-TOLEDO'))} %: la mayoría trabaja o estudia cerca. Que su suelo sirva a Madrid depende del transporte o de que el empleo se mueva."],
             ""),
       F(["ine_ecp", "ine_em", "mivau_siu", "ine_proh", "mivau_au", "ine_ecepov", "imf_wp26"], "V19-P9-MAD-*, V19-P9-PROV-GUADALAJARA-*, V19-P9-PROV-TOLEDO-*, V19-P10-DESPL-*",
         f"Desplazamiento: tiempo diario de ida y vuelta al trabajo o al estudio (2021), municipios de más de 50.000 habitantes; en los de la periferia madrileña, el {n(c('V19-P10-DESPL-40MIN-MADRID', 'min'))}-{n(c('V19-P10-DESPL-40MIN-MADRID', 'max'))} %. Provincias de Madrid, Guadalajara y Toledo. Saldo interior: altas menos bajas por cambio de residencia entre provincias (EVR/EMCR)."), "madrid")

pagina("3", SEC["3"],
       f"El alquiler por m² varía mucho dentro de cada ciudad: en Madrid, las secciones más caras pagan {n(c('V19-P9-BARRIOS-MADRID-P90-P10'), 1)} veces más por m² que las más baratas",
       abajo(mapa("barrios_alquiler"),
             [f"Madrid: el percentil 90 de las secciones paga {n(c('V19-P9-BARRIOS-MADRID-P90-P10'), 1)} veces el alquiler por m² del percentil 10 ({n(c('V19-P9-BARRIOS-MADRID-P90'), 1)} frente a {n(c('V19-P9-BARRIOS-MADRID-P10'), 1)} €/m² al mes).",
              f"Barcelona: {n(c('V19-P9-BARRIOS-BARCELONA-P90-P10'), 1)} veces; València: {n(c('V19-P9-BARRIOS-VALENCIA-P90-P10'), 1)} veces.",
              f"<b>Qué factores locales:</b> turísticos, grandes propietarios, cercanía al empleo. En Barcelona, un punto más de densidad turística se asocia a un alquiler un {n(100 * c('V18-E1-R3'), 1)} % más alto: pesa en el barrio, no explica la subida del país."],
             ""),
       F(["serpavi", "glo2020"], "V19-P9-BARRIOS-*, V18-E1-R3",
         "Alquiler mediano por m² de los contratos declarados, por sección censal (unas 1.500 personas). Secciones con pocos contratos, o de distritos excluidos de este análisis, en gris rayado."), "barrios")
# ---------------- costa e islas: compradores extranjeros no residentes (dimensión pedida por el autor, 2026-12-06)
NR = pd.read_csv(RAIZ / "output" / "v5" / "R1A" / "tablas" / "no_residentes_peso_2015_2025.csv").set_index("unidad")
NR_FIL = [("Alicante/Alacant", "Alicante"), ("Málaga", "Málaga"), ("Balears, Illes", "Illes Balears"), ("Santa Cruz de Tenerife", "Santa Cruz de Tenerife"),
          ("Palmas (Las)", "Las Palmas"), ("Murcia", "Región de Murcia"), ("Girona", "Girona"), ("Almería", "Almería")]
ESC_NR = 42.0
NR_REJ = "".join(f'<i class="gv" style="left:{100 * v / ESC_NR:.1f}%"></i>' for v in (0, 10, 20, 30, 40))
nb = ['<div class="dmb"><h4>Compras de vivienda por extranjeros no residentes, % del total: 2015 (○) y 2025 (●)</h4>'
      '<div class="dmr ax"><span></span><span class="dmt">' + "".join(f'<em style="left:{100 * v / ESC_NR:.1f}%">{v} %</em>' for v in (0, 10, 20, 30, 40)) + '</span><span></span></div>']
for k_, nom_ in NR_FIL + [("España", "España")]:
    a_, b_ = (NR.loc[k_, "nr2015"], NR.loc[k_, "nr2025"]) if k_ != "España" else (c("R1A-H2"), c("R1A-H1"))
    lo, hi = sorted((a_, b_))
    nb.append(f'<div class="dmr{" es" if k_ == "España" else ""}"><span>{e(nom_)}</span><span class="dmt">{NR_REJ}<i class="ln" style="left:{100 * lo / ESC_NR:.1f}%;width:{100 * (hi - lo) / ESC_NR:.1f}%"></i>'
              f'<i class="pa" style="left:{100 * a_ / ESC_NR:.1f}%"></i><i class="pb" style="left:{100 * b_ / ESC_NR:.1f}%"></i></span><b>{n(a_, 1)} → {n(b_, 1)} %</b></div>')
nb.append("</div>")
SHP = {k: c(f"B4-b3-shapley-{k}") for k in ("oferta_suelo", "demografica", "turismo_no_residentes", "financiacion_tipos", "renta_empleo")}
QP = PROV.set_index("provincia").q_central_obra_nueva
pagina("3", SEC["3"],
       f"En la costa y las islas compran extranjeros no residentes (hasta el {n(c('R1A-H3'))} % de las compras en Alicante), pero su peso ha bajado desde 2015 y, con la misma renta, población y litoral, no se asocia a una subida mayor",
       ancho(f'<div class="ex wide dmw">{"".join(nb)}</div>',
             [f"<b>Por qué la costa y las islas son caras:</b> a la demanda de quien trabaja allí se suma otra que no depende del empleo local: compradores no residentes, uso turístico y segunda residencia: {mill(c('V19-P10-SEGUNDA-RESIDENCIA-HOGARES'), 1)} millones de hogares residentes ({n(c('V19-P10-SEGUNDA-RESIDENCIA-SOBRE-NO-PRINCIPALES'))} % de las viviendas no principales) tienen una, el {n(c('V19-P10-SEGUNDA-RESIDENCIA-OTRA-CCAA'))} % en otra comunidad; por provincia de destino no hay dato. En la costa, el peso de los no residentes bajó y subió el de los extranjeros residentes (Almería: del {n(NR.loc['Almería', 're2015'], 1)} al {n(NR.loc['Almería', 're2025'], 1)} %).",
              f"<b>Cuánto pesa en el precio:</b> las provincias con más compradores no residentes en 2015 subieron más en 2015-2025 (valor tasado nominal) ({n(c('R1A-H4'), 2)} % de precio por punto de peso). Con la misma renta, población, costa e islas, la asociación desaparece ({n(c('R1A-H5'), 2)}; de {n(c('R1A-H5', 'min'), 2)} a {n(c('R1A-H5', 'max'), 2)}): el comprador extranjero no añade nada medible a ser costa o isla. Es una asociación, no un efecto.",
              f"<b>Qué separa a unas provincias de otras</b> (cuota de las diferencias entre provincias en la subida 2015-2025, sin valor causal; no reparte la subida nacional de la pág. §pg:subida§): oferta y suelo {n(SHP['oferta_suelo'])} %, demografía {n(SHP['demografica'])} %, turismo y no residentes {n(SHP['turismo_no_residentes'])} %, financiación {n(SHP['financiacion_tipos'])} %, renta y empleo {n(SHP['renta_empleo'])} %. La vivienda reciente se vende a {n(QP['Balears, Illes'], 2)} veces su coste en Illes Balears y a {n(QP['Málaga'], 2)} en Málaga."],
             ""),
       F(["mivau_tx", "mivau_vt", "ine_ecp", "ine_vut", "ine_ecepov"], "V19-P10-SEGUNDA-RESIDENCIA-*, R1A-H1, R1A-H2, R1A-H3, R1A-H4, R1A-H5, B4-b3-shapley-*, V19-P6-PROV-Q-*",
         "No residentes: transacciones de vivienda según residencia del comprador (extranjeros no residentes sobre el total), 50 provincias; la Región de Murcia e Illes Balears, como comunidad uniprovincial. "
         "Asociación: regresión entre provincias de la subida del valor tasado 2015-2025 sobre el peso de 2015, con y sin controles (renta por habitante, población, costa, islas). Bloques: descomposición de Shapley del R² entre provincias; el resto corresponde a otros tres bloques. "
         f"Viviendas turísticas: {n(c('V17-AUD-DP-TUR-NAC-STOCK-2026M05'), 1)} % del parque de alquiler en España (mayo de 2026) y un {n(c('V17-AUD-DP-TUR-SEC-P90-2026M05'))} % o más en el 10 % de las secciones censales más expuestas."), "costa")

# ---------------- grandes ciudades: por qué cada una (dimensión pedida por el autor, 2026-12-06)
AR = AREAS.set_index("area")
CIU = [("Área de Madrid", "Madrid"), ("Área de Barcelona", "Barcelona"), ("Área de Valencia", "Valencia"), ("Área de Málaga", "Málaga"), ("Área de Palma De Mallorca", "Palma"),
       ("Área de Alicante - Elche", "Alicante-Elche"), ("Área de Sevilla", "Sevilla"), ("Área de Zaragoza", "Zaragoza"), ("Área de Bilbao", "Bilbao")]


def _p(v, d=1, s=True):
    return "s. d." if pd.isna(v) else ((signo(v, d) if s else n(v, d)) + " %")


def _sub(r):
    return "s. d." if pd.isna(r.dlog_precio_2015_2024) else f"+{n(100 * (math.exp(r.dlog_precio_2015_2024) - 1))} %"


fc = []
for k_, nom_ in CIU:
    r = AR.loc[k_]
    fc.append(f"<tr><td><b>{e(nom_)}</b></td><td>{_p(100 * r.d_pob / r.pob_0)}</td><td>{_p(100 * r.d_viv / r.viv_0) if not pd.isna(r.d_viv) else 's. d.'}</td>"
              f"<td>{n(r.siu_pendientes_sobre_hogares, 2)}</td><td>{_sub(r)}</td><td>{'s. d.' if pd.isna(r.valor_tasado_ponderado) else n(r.valor_tasado_ponderado)}</td></tr>")
M_, B_, V_, S_, MA_, Z_ = (AR.loc[f"Área de {x}"] for x in ("Madrid", "Barcelona", "Valencia", "Sevilla", "Málaga", "Zaragoza"))
BAR_R = [c(f"V19-P9-BARRIOS-{x}-P90-P10") for x in ("MADRID", "BARCELONA", "VALENCIA")]
pagina("3", SEC["3"],
       "Cada gran ciudad es cara por una razón: en Madrid, Barcelona y Valencia la población crece casi el doble o más que las viviendas, y el suelo previsto no llega en Barcelona y Valencia y queda justo en Madrid; Málaga y Palma suman la demanda exterior; en Sevilla las viviendas crecen más que la población",
       '<table class="stack med ciu"><thead><tr><th>Gran área urbana</th><th>Población 2015-2025</th><th>Viviendas 2015-2025</th><th>Viviendas pendientes en el plan general de cada municipio, por hogar nuevo (2026-2040)*</th>'
       f'<th>Subida nominal del valor tasado 2015-2024</th><th>Valor tasado 2024, €/m²</th></tr></thead><tbody>{"".join(fc)}</tbody></table>'
       '<ul class="row3">'
       f'<li><b>Madrid, Barcelona y Valencia:</b> la población crece {n(100 * M_.d_pob / M_.pob_0, 1)}, {n(100 * B_.d_pob / B_.pob_0, 1)} y {n(100 * V_.d_pob / V_.pob_0, 1)} % y las viviendas {n(100 * M_.d_viv / M_.viv_0, 1)}, {n(100 * B_.d_viv / B_.viv_0, 1)} y {n(100 * V_.d_viv / V_.viv_0, 1)} %. El empleo se concentra en ellas (pág. §pg:concentra§) y el suelo en desarrollo no cubre los hogares nuevos en Barcelona ({n(B_.siu_pendientes_sobre_hogares, 2)}) y Valencia ({n(V_.siu_pendientes_sobre_hogares, 2)}) y queda justo en Madrid ({n(M_.siu_pendientes_sobre_hogares, 2)}) viviendas por hogar.</li>'
       f'<li><b>Málaga y Palma:</b> al mismo desajuste (población +{n(100 * MA_.d_pob / MA_.pob_0, 1)} %, viviendas +{n(100 * MA_.d_viv / MA_.viv_0, 1)} % en Málaga) se suma la demanda exterior: en sus provincias, los no residentes hacen el {n(NR.loc["Málaga", "nr2025"])} y el {n(NR.loc["Balears, Illes", "nr2025"])} % de las compras. Málaga tiene la mayor subida del valor tasado de las grandes áreas.</li>'
       f'<li><b>Sevilla, Zaragoza y Bilbao:</b> la población crece poco y las viviendas casi al mismo ritmo (Sevilla: +{n(100 * S_.d_pob / S_.pob_0, 1)} % frente a +{n(100 * S_.d_viv / S_.viv_0, 1)} %; Zaragoza: +{n(100 * Z_.d_pob / Z_.pob_0, 1)} % frente a +{n(100 * Z_.d_viv / Z_.viv_0, 1)} %); las subidas son la mitad o menos que en Madrid. Dentro de cada ciudad, el barrio añade otra capa: el alquiler por m² del 10 % de secciones más caras es de {n(min(BAR_R), 1)} a {n(max(BAR_R), 1)} veces el del 10 % más barato (pág. §pg:barrios§).</li></ul>',
       F(["ine_ecp", "catastro", "mivau_siu", "ine_proh", "mivau_vt", "mivau_au", "mivau_tx"], "V19-P5-*, V19-P9-BARRIOS-*",
         "Gran área urbana: delimitación del Atlas de las Áreas Urbanas 2026, todos sus municipios. Viviendas: aumento del Catastro (Bilbao, territorio foral, sin dato). *Viviendas pendientes: viviendas que el plan general de ordenación vigente de cada municipio prevé en sus ámbitos de desarrollo (suelo urbanizable y urbano no consolidado) y aún no se han construido, según el Sistema de Información Urbana del Ministerio (edición de 26-11-2026), sumadas en el área y divididas por los hogares nuevos que proyecta el INE para 2026-2040. "
         "Subida y valor tasado: media de los municipios con dato ponderada por población (Alicante-Elche y Palma, sin dato suficiente). Descripción, sin valor causal."), "ciudades")


# ---------------- el debate público
DEBATE = [
    ("«Es una burbuja como la de 2007»", "engañosa", "", f"{n(c('V17-B5-CREDITO-PIB'))} %", f"del PIB en crédito para vivienda (máximo: {n(c('V19-P7-CREDITO-PIB-PICO'))} % en 2010)",
     f"Precio sobre renta un {n(-c('V17-AUD-DP-BUR-PRECIO-RENTA-FRENTE-2007'), 1)} % por debajo de 2007, dudosidad del crédito a vivienda del {n(c('V17-B5-DUDOSIDAD'), 2)} % y la prueba de exuberancia (GSADF, 2007-2026) no detecta aceleración explosiva tras corregir las comparaciones múltiples. "
     "«No hay ningún desequilibrio» también es engañosa: el nivel es alto frente a la renta."),
    # revisión del autor (pág. 14, «parece que un poco sí»): contribuye, pero es una parte menor de la subida; de «engañosa» a «exagerada»
    ("«La culpa es de la inmigración»", "exagerada", "", f"{n(CU['e3'])} %", f"de la subida real desde 2022, estimación central (de {n(CI['e3'][0])} a {n(CI['e3'][1])} % según el estudio)",
     "Es la mayor fuente contable del aumento de población y de hogares. Se asocia a más precio donde los recién llegados se suman a residentes que se quedan "
     "y la oferta no responde; no, donde parte de los residentes se va (pág. §pg:subida§). Lo exagerado es hacerla la causa principal."),
    ("«La culpa es de los pisos turísticos»", "engañosa", "", f"{n(c('V17-AUD-DP-TUR-NAC-AUMENTO-2020-2024'), 1)} %", "del parque de alquiler: su aumento en 2020-2024",
     f"En el 10 % de las secciones más expuestas llegan al {n(c('V17-AUD-DP-TUR-SEC-P90'))} % o más del alquiler (2024). En Barcelona, el freno a los anuncios equivaldría (traslación orientativa) a un {n(c('V17-AUD-RA-TUR-BCN-TRASLACION'), 1)} % del alquiler medio de la ciudad; por punto de densidad turística, un {n(100 * c('V18-E1-R3'), 1)} % más de alquiler. Efecto local, no nacional."),
    ("«Los fondos controlan el mercado»", "engañosa a escala nacional", "", f"{n(c('V17-AUD-OT-CAT-GT-PARQUE-2026'), 1)} %", "del parque es de titulares con más de diez viviendas",
     f"El {n(c('V12-B5-pct_PF'), 1)} % es de personas físicas. Del alquiler habitual privado, entre el {n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'min'), 1)} y el {n(c('V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS', 'max'), 1)} %. "
     f"En Barcelona ciudad, el {n(c('V17-AUD-OT-CAT-GT-BCN-2024'), 1)} % del parque y el {n(c('V17-AUD-OT-OHB-BCN-GT-SIN-ADMINISTRACIONES'), 1)} % del alquiler habitual. El Catastro no agrupa titulares vinculados ni cubre el País Vasco y Navarra, así que la cifra nacional es un mínimo."),
    ("«Hay millones de vacías: no falta vivienda»", "engañosa", "", f"{mil(c('B1-H6'))}", "vacías movilizables en zonas con presión en diez años",
     f"El Censo cuenta hasta {mill(c('V17-AUD-OT-VAC-COBERTURA', 'max'), 1)} millones, el {n(c('V17-AUD-OT-VAC-CUOTA-MUN-PEQUENOS'))} % en municipios pequeños. Movilizadas en diez años con el triple desde 2026, adelantan el cierre a {int(c('V19-P1-CIERRE-X3-VACIAS-10A'))}, frente a {int(c('V19-P1-CIERRE-X3'))}; con el triple gradual, a {int(c('V19-P1-CIERRE-X3-RAMPA-VACIAS-10A'))} frente a {int(c('V19-P1-CIERRE-X3-RAMPA'))}: ayudan, no sustituyen."),
    ("«El suelo se ha agotado»", "engañosa a escala nacional", "", f"{mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} M", "de viviendas pendientes en el planeamiento",
     f"Más que lo necesario hasta 2041 en el conjunto, pero no donde hace falta: {SUELO_TXT}; {int(c('V19-P5-SIU-AREAS-BAJO-1'))} grandes áreas quedan por debajo de 1 (de {int(c('V19-P5-SIU-AREAS-BAJO-1', 'min'))} a {int(c('V19-P5-SIU-AREAS-BAJO-1', 'max'))}; {int(c('V19-P5-SIU-AREAS-BAJO-1-CON-SOLARES'))} con los solares). En Sevilla y Málaga sobra. Tarda de 10 a 15 años."),
    ("«Construir más no baja los precios»", "contradicha por la literatura; sin medir en España", "", f"{n(c('V18-B5-E6'), 2)}", "elasticidad del alquiler a la oferta nueva cercana (Mense, 2025)",
     "Fuera de España, los edificios nuevos bajan un 6 % el alquiler cercano (Asquith, Mast y Reed, 2023). El Banco de España estima que la oferta responde poco al precio (0,45). En España no se ha medido."),
    ("«Con tipos altos bajarán los precios»", "exagerada", "", f"+{n(c('V17-AUD-DP-TIP-IPV-2022-2024'), 1)} %", f"el IPV de 2021T4 a 2024T4, con el tipo de las nuevas hipotecas {n(c('V17-AUD-DP-TIP-DELTA-TAE'), 1)} puntos más alto",
     f"La literatura estima de {n(c('V18-B5-E7', 'min'))} a {n(c('V18-B5-E7', 'max'))} % del precio por 100 puntos básicos del tipo hipotecario (el del BCE subió {n(c('V17-AUD-DP-TIP-DELTA-POLITICA'), 1)} puntos). Con oferta escasa y al menos un {n(c('V17-B5-SIN-HIPOTECA-MIN'))} % de compras sin hipoteca, el alza de tipos coincidió con una desaceleración, no con una caída. Los tipos altos frenan la subida; no la han invertido."),
    ("«La vivienda ha subido mucho más que la renta»", "se sostiene con matices", "", f"+{n(c('V17-AUD-DP-PRE-IPV-REAL-RENTA'), 1)} % y −{n(-c('V17-AUD-DP-ALQ-IPC-REAL-RENTA'), 1)} %", "compra (IPV) y alquiler en vigor (IPC) frente a la renta por hogar, 2019-2025",
     "Los contratos nuevos, mientras, subían más que el conjunto. Una cifra sin su medida no es un dato."),
]
tarjetas = [f'<div class="cl"><div class="ch">{chip(v)}</div><h3>{e(t)}</h3><p class="bn">{e(b)}</p><p class="bnl">{e(bl)}</p><p>{e(txt)}</p></div>' for t, v, o, b, bl, txt in DEBATE]
pagina("4", SEC["4"],
       "Las afirmaciones más repetidas del debate, contrastadas con los datos: ninguna explicación única resiste por sí sola",
       f'<div class="cls c3x">{"".join(tarjetas)}</div>',
       F(["bde_si", "ine_ecp", "ine_vut", "fedea_str", "catastro", "ine_censo", "mivau_siu", "mense", "amr2023", "saiz2010", "hv2016", "ine_ipv"],
         "V17-B5-*, V17-AUD-DP-*, V18-C5I-2022T3-2026T2-00-E3-P, V17-AUD-OT-*, V12-B5-pct_PF, V17-AUD-RA-TUR-BCN-TRASLACION, B1-H6, V19-P1-CIERRE-X3-VACIAS-10A, V19-P1-CIERRE-X3-RAMPA-VACIAS-10A, V19-P5-SIU-*, V18-B5-E6, V18-B5-E7",
         "Veredicto sobre la afirmación, nunca sobre quien la formula. Con el mismo criterio, el déficit de oferta tampoco tiene una magnitud medida en el precio en España: es la explicación con más respaldo, no un efecto estimado."), "debate")

# ================================================================== IV. Qué funciona
PCG = "".join(f'<div class="pcc {k}"><div class="pch"><b>{v}</b><span>{t}</span></div><p>{d}</p></div>' for k, v, t, d in [
    ("hi", f"{n(ATRASO_BANDA['alto'])} %", f"del atraso · {int(N_BANDA['alto'])} provincias con el precio claramente por encima del coste ({', '.join(ALTAS[:-1])} y {ALTAS[-1]})",
     "La restricción es la oferta: suelo ya urbanizado, planeamiento y licencias más ágiles, densidad donde el suelo no llega y transporte hacia la corona."),
    ("md", f"{n(ATRASO_BANDA['medio'])} %", f"del atraso · {int(N_BANDA['medio'])} provincias en torno al coste (0,75 a 1,25), entre ellas Valencia, Alicante y Sevilla",
     "Pesan el coste de construir, la financiación del promotor y la productividad del sector."),
    ("lo", f"{n(ATRASO_BANDA['bajo'])} %", f"del atraso · {int(N_BANDA['bajo'])} provincias con el precio claramente por debajo del coste",
     "La promoción libre no se financia: parque existente (vacías, rehabilitación), vivienda protegida y ayudas a la renta.")])
pagina("5", SEC["5"],
       f"La vivienda reciente se vende muy por encima de su coste de reposición en {int(N_BANDA['alto'])} de {N_PROV} provincias, que reúnen el {n(ATRASO_BANDA['alto'])} % del atraso; el {n(ATRASO_BANDA['medio'])} % está donde el precio ronda el coste: la solución no es la misma en todo el país",
       f'<div class="pcm"><div class="pcmap">{mapa("espana_precio_coste")}</div><div class="pcg">{PCG}</div></div>',
       F(["mivau_vt", "gg2018", "gg2017"], "V19-P6-PROV-Q-*, V19-P6-ATRASO-CUOTA-*, V19-P11-BANDA-*, V19-P1-PROV-Q-*, V19-P1-ATRASO-CUOTA-Q-BAJO*, V19-P1-Q-NACIONAL",
         f"Atraso: déficit de viviendas hasta 2025 más la demanda latente de los jóvenes que siguen en el hogar familiar. Cociente entre el valor tasado de la vivienda libre de hasta 5 años (2024) y el coste mínimo de producir: construcción (unos 1.375 €/m²), suelo y margen del promotor; regla de Glaeser y Gyourko, costes de UVE, IVE y APCE. "
         f"Sin ese precio: {N_SIN} ({n(c('V19-P6-ATRASO-CUOTA-SIN-DATO-OBRA-NUEVA'), 1)} % del atraso). Sensibilidad con el valor tasado medio de todas las viviendas: {int(c('V19-P1-PROV-Q-SOBRE-GG'))} de {int(PROV.q_central.notna().sum())} provincias por encima de 1,25 y {int(c('V19-P1-PROV-Q-BAJO-075'))} por debajo de 0,75, con el {n(c('V19-P1-ATRASO-CUOTA-Q-BAJO'))} % de la necesidad "
         f"(Valencia, con un cociente de {n(PROV.set_index('cod_prov').loc['46', 'q_central'], 3)}, aporta el {n(c('V19-P1-ATRASO-CUOTA-Q-BAJO-VALENCIA'))} % de ese tramo). "
         f"Según el coste supuesto: alto del {n(c('V19-P6-ATRASO-CUOTA-Q-ALTO-OBRA-NUEVA', 'min'))} al {n(c('V19-P6-ATRASO-CUOTA-Q-ALTO-OBRA-NUEVA', 'max'))} %, medio del {n(c('V19-P6-ATRASO-CUOTA-Q-MEDIO-OBRA-NUEVA', 'min'))} al {n(c('V19-P6-ATRASO-CUOTA-Q-MEDIO-OBRA-NUEVA', 'max'))} %, bajo del {n(c('V19-P6-ATRASO-CUOTA-Q-BAJO-OBRA-NUEVA', 'min'))} al {n(c('V19-P6-ATRASO-CUOTA-Q-BAJO-OBRA-NUEVA', 'max'))} %. Con un coste de 1.100 a 1.645 €/m² y un suelo del 15 al 30 % del coste, las provincias por encima de 1,25 van de {int(c('V19-P11-BANDA-ALTO-SENS', 'min'))} a {int(c('V19-P11-BANDA-ALTO-SENS', 'max'))} y las de por debajo de 0,75, de {int(c('V19-P11-BANDA-BAJO-SENS', 'min'))} a {int(c('V19-P11-BANDA-BAJO-SENS', 'max'))}: el reparto depende del coste supuesto."),
       "funciona")

MED = [
    ("Más oferta donde hay presión", f"Baja el alquiler cercano: {n(c('V18-B5-E6'), 2)} % por cada 1 % más de oferta (fuera de España); exige volumen durante años", "", "Polos con precio por encima del coste"),
    ("Movilizar vivienda vacía", f"Un impuesto reduce la vacancia (Francia); sin efecto probado en precios. Movilizables: {mil(c('B1-H6'))} en diez años", "", "Todos, sobre todo mercados intermedios"),
    ("Vivienda pública o social", f"Abarata a quien la ocupa; su efecto en el mercado, sin medir. Igualar la UE: {mill(c('V17-AUD-OT-PUB-BRECHA-UE'), 2)} millones de viviendas", "", "Mercados bajo el coste y rentas bajas"),
    ("Regular la vivienda turística", "Las normas reducen los anuncios y algo el alquiler (fuera de España)", "", "Barrios muy expuestos"),
    ("Rebajar el impuesto de transmisiones (ITP)", "Una rebaja no baja el precio: adelanta compras", "", "Neutral; reduce la recaudación"),
    ("Topes a la renta de los contratos nuevos", f"Renta un {n(-100 * c('V18-E2-R1'), 1)} % menor en Cataluña (Ley 11/2020), diferencia que se reduce; zonas tensionadas de la Ley 12/2023: renta {n(c('V9-D1a-renta-att'), 1)} % y contratos {n(c('V9-D1a-contratos-att'), 1)} % (intervalo con el cero), sin tendencias previas paralelas: asociación, no efecto", "", "Contratos nuevos en zonas tensionadas; no añade viviendas"),
    ("Ayudas a la demanda (bono joven, avales)", f"En mediana, el {n(c('V17-AUD-RA-AYU-TRASLACION-MEDIANA'))} % de la ayuda acaba en la renta (fuera de España), más con oferta rígida", "", "Hogares con rentas bajas; no añade viviendas"),
]
EVAL_ES = {"Más oferta donde hay presión": ["Pendiente: sin instrumento válido", ["mense", "bde_ia25"]], "Movilizar vivienda vacía": ["Pendiente: sin registro de recargos", ["ine_censo", "docfinal"]], "Vivienda pública o social": ["Pendiente: sin datos de adjudicatarios", ["oecd_ahd", "dp26"]], "Regular la vivienda turística": ["Asociación local (Barcelona)", ["glo2020"]], "Rebajar el impuesto de transmisiones (ITP)": ["Asociación de signo inestable", ["docfinal"]], "Topes a la renta de los contratos nuevos": ["Señal sugestiva en la renta", ["mgm2023", "jms2023", "pg2026", "khol2024"]], "Ayudas a la demanda (bono joven, avales)": ["Pendiente: sin datos de perceptores", ["kang2010", "docfinal"]]}
assert set(EVAL_ES) == {x[0] for x in MED}


def citas(ks):
    return " ".join(f'<a class="cit" href="#r{NUM[k]}">[{NUM[k]}]</a>' for k in ks)


tb = "".join(f"<tr><td><b>{e(a_)}</b></td><td>{e(b_)} {citas(EVAL_ES[a_][1])}</td><td>{e(EVAL_ES[a_][0])}</td><td>{e(d_)}</td></tr>" for a_, b_, _m, d_ in MED)
pagina("5", SEC["5"],
       "Ampliar la oferta donde hay presión es la medida con más respaldo; topes y ayudas no añaden viviendas, y el efecto de los topes sobre la oferta de alquiler está en disputa",
       f'<table class="stack med"><thead><tr><th>Medida</th><th>Qué dice la evidencia</th><th>Evaluación en España</th><th>Dónde encaja</th></tr></thead><tbody>{tb}</tbody></table>'
       '<p class="note">«Pendiente» significa que faltan datos públicos para evaluarla en España, no que no funcione. Estudio reciente: Pérez García (2026) halla en Cataluña menos contratos con los topes de 2024 (sin revisión por pares); la estimación propia de la Ley 12/2023 no ve un cambio claro en el número de contratos.</p>',
       F(["mense", "sj2013", "khol2024", "jms2023", "mgm2023", "pg2026", "dmq2019", "kang2010", "oecd_ahd", "oecd_bbb", "ine_censo", "dp26"],
         "V18-B5-E6, V18-B5-E8, V18-E2-R1, V9-D1a-renta-att, V17-AUD-RA-AYU-TRASLACION-MEDIANA, V17-AUD-OT-PUB-*, B1-H6, V17-AUD-OT-COTA-GT-ALQUILER-PRIVADOS",
         "Detalle por fila en el documento técnico, parte VII. «Pendiente» significa que faltan los datos públicos para evaluarla, no que la medida no funcione."), "medidas")
# ---------------- vivienda protegida y social (dimensión pedida por el autor, 2026-12-06)
SAL = c("CC-C2-salidas-base") / 10
PRB = [("Calificadas cada año, media 2021-2025", c("CC-C2-nuevas5a"), "c1", mil(c("CC-C2-nuevas5a"))),
       ("Pueden salir del régimen cada año, 2026-2035 (escenario ilustrativo)", SAL, "c4",
        f"{mil(SAL)} (de {mil(c('CC-C2-salidas-bajo') / 10)} a {mil(c('CC-C2-salidas-alto') / 10)})")]
# revisión del autor (pág. 22, «diseño raro»): balance de entradas y salidas en diez años, a todo el ancho y con el rango del escenario
ENT10 = 10 * c("CC-C2-nuevas5a")
SAL10, SLO, SHI = c("CC-C2-salidas-base"), c("CC-C2-salidas-bajo"), c("CC-C2-salidas-alto")
TOPB = SHI * 1.04
BAL = ('<div class="bal"><h4>Vivienda protegida en 2026-2035: lo que entra y lo que puede salir del régimen, en diez años</h4>'
       f'<div class="balr"><span class="balt"><b>{mil(ENT10)}</b> entran: calificadas si se mantiene el ritmo de 2021-2025 ({mil(c("CC-C2-nuevas5a"))} al año)</span>'
       f'<span class="balb"><i class="en" style="width:{100 * ENT10 / TOPB:.1f}%"></i></span></div>'
       f'<div class="balr"><span class="balt"><b>{mil(SAL10)}</b> pueden salir: su protección vence (escenario ilustrativo; la línea negra marca el rango, de {mil(SLO)} a {mil(SHI)})</span>'
       f'<span class="balb"><i class="sa" style="width:{100 * SAL10 / TOPB:.1f}%"></i><em style="left:{100 * SLO / TOPB:.1f}%;width:{100 * (SHI - SLO) / TOPB:.1f}%"></em></span></div>'
       f'<p class="baln">Balance central: <b>{mil(SAL10 - ENT10)}</b> viviendas protegidas menos en diez años si no cambia el ritmo.</p></div>')
pagina("5", SEC["5"],
       f"La vivienda protegida se pierde más deprisa de lo que se crea: por cada vivienda que se califica, unas {n(c('CC-C2-ratio'))} pueden salir del régimen en 2026-2035; igualar el parque social de la UE exige {mill(c('V17-AUD-OT-PUB-BRECHA-UE'), 2)} millones de viviendas más",
       '<div class="kfig">'
       f'<div><b>{mil(c("CC-C2-nuevas5a"))}</b><span>viviendas protegidas calificadas al año (2021-2025), frente a {mil(TER_2125)} terminadas en total</span></div>'
       f'<div><b>{n(c("CC-C2-ratio"), 1)} por 1</b><span>viviendas que pueden salir del régimen por cada una calificada, 2026-2035 (de {n(c("CC-C2-ratio", "min"), 1)} a {n(c("CC-C2-ratio", "max"), 1)})</span></div>'
       f'<div><b>{mill(c("V17-AUD-OT-PUB-BRECHA-UE"), 2)} M</b><span>viviendas sociales de alquiler más para igualar la media de la UE ({n(c("V17-AUD-OT-PUB-UE-MEDIA-SIMPLE"), 1)} % del parque)</span></div>'
       f'<div><b>{n(c("V17-AUD-OT-PUB-ANIOS-1PP"))} años</b><span>para sumar un punto de parque social al ritmo actual, aunque todo lo calificado fuera alquiler social permanente</span></div>'
       '</div>'
       + ancho(BAL,
               ["<b>Por qué se pierde:</b> buena parte de la vivienda protegida lo es por un plazo; cumplido, pasa al mercado libre. Lo que sale en 2026-2035 depende de las calificaciones de los planes de las décadas pasadas, por eso es un escenario y no un recuento.",
                f"<b>Qué aporta:</b> abarata la vivienda a quien la ocupa. Su efecto en el precio de mercado no está medido en España (pendiente). Con supuestos explícitos, destinar a vivienda pública o asequible una quinta parte de la necesidad anual dejaría, en el escenario, el alquiler de mercado un {n(-c('V71-S3-R6-c_vivienda_publica-alquiler-precio10a'), 1)} % más bajo a diez años en la comunidad mediana, frente a no hacerlo.",
                f"<b>Por qué importa:</b> en las {int(N_BANDA['bajo'])} provincias donde la vivienda reciente vale menos de 0,75 veces su coste, la promoción libre no se financia: allí la vivienda protegida, la rehabilitación y el parque existente son la vía (pág. §pg:funciona§)."],
               ""),
       F(["mivau_prot", "oecd_ahd", "ine_censo", "mivau_vt"], "CC-C2-*, V17-AUD-OT-PUB-*, V71-S3-R6-c_vivienda_publica-*, V19-P6-PROV-Q-BAJO-075-OBRA-NUEVA",
         "Calificaciones definitivas de planes estatales y autonómicos. Salidas del régimen: escenario ilustrativo con los plazos de protección de los planes (cota inferior lógica: cero). Parque social: OCDE (España, 2019; UE, 2022 o último), con el parque constante. "
         "Escenario de vivienda pública: calibración con elasticidades publicadas y desplazamiento de la vivienda privada del 0 al 50 %; no es un efecto medido."), "protegida")

# ---------------- medidas a 1-3 años: quién actúa y cuánto cuesta (dimensión pedida por el autor, 2026-12-06)


def _r6(k, m):
    i = f"V71-S3-R6-{k}-{m}-precio10a"
    return "—" if i not in CK.index or c(i) == 0 else f"{signo(c(i), 1)} %"


def _coste(k):
    i = f"V71-S1-{k}-compra-coste_anual_meur"
    return f"{n(c(i))} M€ al año por comunidad (mediana; de {n(c(i, 'min'))} a {n(c(i, 'max'))})"


DOSIS = {"a_construccion": "50-100 % de la capacidad", "b_vacias": "1/10 de las movilizables al año", "c_vivienda_publica": "1/5 de la necesidad anual",
         "d_turisticos": "5-30 % de las existentes", "e_ayuda_demanda": "5-15 % del precio", "f1_rebaja_ITP_IVA_vivienda_nueva": "1-4 puntos menos"}
CORTO_M = [("Construir más sobre suelo ya urbanizado y dar licencias antes", "Ayuntamientos (licencias) y comunidades (urbanismo)", "Desde 2028: lo ya visado no se adelanta", "a_construccion", "Pendiente: sin coste por vivienda verificado"),
           ("Movilizar viviendas vacías", "Ayuntamientos (recargo del IBI) y comunidades", "1 a 3 años", "b_vacias", "Pendiente: sin coste por vivienda verificado"),
           ("Vivienda pública o asequible", "Comunidades, ayuntamientos y Estado (plan estatal)", "Rápido si se compra o rehabilita; años si se construye", "c_vivienda_publica", f"Construir, unos {mil(round(c('V19-P10-PEV-COSTE-VIVIENDA'), -3))} € por vivienda sin suelo"),
           ("Devolver viviendas turísticas al uso residencial", "Ayuntamientos y comunidades", "1 a 2 años", "d_turisticos", "Sin coste fiscal directo verificable"),
           ("Ayudas a la demanda (bono, avales)", "Estado y comunidades", "Inmediato", "e_ayuda_demanda", _coste("e_ayuda_demanda")),
           ("Rebajar el ITP o el IVA de la compra", "Comunidades (ITP) y Estado (IVA)", "Inmediato", "f1_rebaja_ITP_IVA_vivienda_nueva", _coste("f1_rebaja_ITP_IVA_vivienda_nueva"))]
tco = "".join(f"<tr><td><b>{e(a_)}</b><br><small>Dosis: {e(DOSIS[k_])}</small></td><td>{e(q_)}</td><td>{e(t_)}</td><td class=\"fe\">{_r6(k_, 'compra')}</td><td class=\"fe\">{_r6(k_, 'alquiler')}</td><td>{e(co_)}</td></tr>"
              for a_, q_, t_, k_, co_ in CORTO_M)
pagina("5", SEC["5"],
       "En 1 a 3 años se puede movilizar vivienda vacía y turística y agilizar licencias sobre suelo ya urbanizado; construir más tarda en notarse, y en los escenarios calibrados las ayudas a la demanda se asocian a un precio de mercado más alto",
       '<table class="stack med cor"><thead><tr><th>Medida</th><th>Quién decide</th><th>Cuándo se nota*</th><th>Compra, a 10 años**</th><th>Alquiler, a 10 años**</th><th>Coste público</th></tr></thead>'
       f'<tbody>{tco}</tbody></table>'
       '<ul class="row3">'
       f'<li><b>En los escenarios, las de oferta se asocian a un precio menor</b> que sin ellas; ninguna lo baja más de un {n(-min(c(f"V71-S3-R6-{k}-{m}-precio10a") for k in ("a_construccion", "b_vacias", "c_vivienda_publica", "d_turisticos") for m in ("compra", "alquiler")), 1)} % en diez años en la comunidad mediana. Juntas suman, pero no se ha calculado cuánto.</li>'
       f'<li><b>Las de demanda se asocian a un precio de mercado más alto:</b> en el escenario, una ayuda general a la compra deja el precio de mercado un {n(c("V71-S3-R6-e_ayuda_demanda-compra-precio10a"), 1)} % más alto en la comunidad mediana, si la oferta no responde. En el alquiler, en mediana, el {n(c("V17-AUD-RA-AYU-TRASLACION-MEDIANA"))} % de la ayuda acaba en la renta (fuera de España).</li>'
       f'<li><b>Coste:</b> con los {n(7000 * 0.40 / 5)} M€ anuales de su línea de construcción, el plan estatal pagaría a coste completo unas {n(round(c("V19-P10-PEV-VIVIENDAS-ANIO"), -2))} viviendas al año; su alcance real depende de la cofinanciación y del suelo público, que no se publican por vivienda. </li></ul>',
       F(["ce", "pev26", "mivau_vt", "ine_ipva", "ine_censo", "ine_vut", "mense", "kang2010", "docfinal"], "V71-S3-R6-*-precio10a, V71-S1-*, V17-AUD-RA-AYU-TRASLACION-MEDIANA, V19-P10-PEV-*",
         f"Coste: 1.375 €/m² (1.100-1.645) por 90 m², sin suelo. *Plazo: lectura de este informe, no una estimación. Escenarios condicionales calibrados con elasticidades publicadas, por comunidad autónoma (mediana de las 17), frente a no aplicar la medida; no son efectos medidos. **Cada fila supone una dosis distinta: las filas no son comparables entre sí. "
         f"Por cada 10.000 viviendas: construcción, {n(c('V71-S1-a_construccion-compra-efecto_10k'), 1)} % la compra y {n(c('V71-S1-a_construccion-alquiler-efecto_10k'), 1)} % el alquiler."), "corto")


# ================================================================== V. Hasta cuándo
tr = {k: [round(v / 1e3) for v in TRAY[k]] for k in TRAY.columns if k != "a_1_de_enero"}
g = linea("lineas", {"x": TRAY.a_1_de_enero.tolist(), "s": [
    {"k": "Ritmo actual", "v": tr["ritmo_actual_constante"], "c": "var(--g2)"}, {"k": "El doble", "v": tr["x2_constante"], "c": "var(--g1)"},
    {"k": "El triple, gradual", "v": tr["x3_rampa"], "c": "var(--nv)", "d": 1}, {"k": "El triple desde 2026", "v": tr["x3_constante"], "c": "var(--cyan)"}],
    "y": {"step": 500, "auto": 1}, "xt": [2026, 2029, 2032, 2035, 2038, 2041], "zero": 1}, 370, "Brecha de vivienda 2026-2041 según la producción")
pagina("6", SEC["6"],
       f"Al ritmo actual, la brecha alcanza {mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} millones de viviendas en 2041; triplicar la producción de forma gradual la cierra a 1 de enero de {int(c('V19-P1-CIERRE-X3-RAMPA'))} con los supuestos centrales, pero no en 2041 en el {n(NOC)} % de las combinaciones",
       ancho('<h4>Brecha de vivienda a 1 de enero, miles (negativa: superávit contable)</h4>' + g, [f"<b>Escenario central, el triple gradual:</b> la actual hasta 2027 (ya visado o en obra) y subida lineal hasta el triple en 2031, un supuesto del informe (mano de obra, crédito y suelo). Cerrada a 1 de enero de {int(c('V19-P1-CIERRE-X3-RAMPA'))} ({int(c('V19-P1-CIERRE-X3-RAMPA', 'min'))}-{int(c('V19-P1-CIERRE-X3-RAMPA', 'max'))} según el atraso); no en 2041 en el {n(NOC)} % de las combinaciones ({n(c('V19-P1-CIERRE-X3-RAMPA-NO-CIERRA-RANGO', 'min'))}-{n(c('V19-P1-CIERRE-X3-RAMPA-NO-CIERRA-RANGO', 'max'))} %). Llegar a unas {RMP41} al año en 2031 la cierra justo en 2041 con los supuestos centrales, pero no en el {TNC_TXT}.",
                f"<b>Cota optimista, el triple desde 2026:</b> la brecha está cerrada a 1 de enero de {int(c('V19-P1-CIERRE-X3'))} con los supuestos centrales ({int(c('V19-P1-CIERRE-X3', 'min'))}-{int(c('V19-P1-CIERRE-X3', 'max'))} según el atraso inicial; no lo está en 2041 en el {n(c('V19-P1-CIERRE-X3-NO-CIERRA'))} % de las combinaciones). Con el doble, quedan unas {mil(c('V19-P1-BRECHA-2041-X2'))} viviendas en 2041.",
                f"<b>Fuera de esas combinaciones,</b> tampoco cierra en 2041 si la subida se retrasa dos años (quedan unas {mil(c('V19-P1-X3-RAMPA-FUERA-RAMPA-RETRASADA-2'))}), si un 10 % de lo nuevo no es vivienda principal ({mil(c('V19-P1-X3-RAMPA-FUERA-NO-PRINCIPAL-10'))}) o con una reposición del 0,15 % del parque ({mil(c('V19-P1-X3-RAMPA-FUERA-REPOSICION-015'))}). "
                f"Producir lo que cierra la brecha en 2041 exige unos {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041'))} ocupados más en construcción ({mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041', 'min'))} a {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041', 'max'))}); cerrarla en 10 años, unos {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-10A'))}, o un salto de productividad."],
            ""),
       F(["ine_proh", "ine_ecp", "mivau_fo", "mivau_prot", "ine_epa"], "V19-P1-BRECHA-2041-*, V19-P1-CIERRE-X3*, V19-P1-PROD-*, V19-P1-HUECO-HOGARES, V19-P1-X3-RAMPA-FUERA-*, V19-P1-EMPLEO-INCREMENTO-*, V19-P11-*",
         f"Calibración con supuestos. La brecha parte del atraso ({mill(BRECHA0, 1)} millones: {mil(c('E-B1-A1'))} de déficit provincial con bajas más {mil(c('E-B1-A2'))} de emancipación retrasada). Producción de partida: {mil(PROD)} viviendas al año (2024-2025, libres y protegidas). El atraso inicial incluye los {mil(c('V19-P1-HUECO-HOGARES'))} hogares formados entre el 1-10-2025 y el 1-1-2026. Combinaciones: hogares del INE ×0,8, ×1 y ×1,2; reposición ×1, ×3 y ×5 (solo al alza); atraso mínimo, central y máximo; recuento sin ponderar, no una probabilidad. Año de cierre: año a cuyo 1 de enero la brecha está cerrada. El texto redondea a decenas de millar; el gráfico muestra miles sin redondear. {VIS_TXT}"), "cuando")
# ---------------- ¿es factible y sostenible? (revisión del autor, pág. 33: «¿es factible llegar? ¿hay suelo? si es un flujo constante, ¿es sostenible?»)
RMP_V = c("V19-P1-PROD-CIERRE-2041-RAMPA")
MED_V = c("V19-P1-PROD-CIERRE-2041")
POST = c("V19-P1-HOGARES-2036-2040") / 5 + c("B1-H3") / 10
# sensibilidad (pregunta del autor, «¿qué no estamos viendo?»): reposición del 0,15 % del parque (Censo 2021: déficit 2021-2025 entre su peso en el parque)
PARQUE_F = c("L3-DEF-2125") / (c("V17-AUD-OT-OFERTA-DEFICIT-SOBRE-PARQUE") / 100)
POST_HI = c("V19-P1-HOGARES-2036-2040") / 5 + c("V19-P10-REPOSICION-POTENCIAL")   # K39: reponer las viviendas que cumplen 80-100 años (Censo 2021)
REP_POT = c("V19-P10-REPOSICION-POTENCIAL")
FAC = [("Terminadas al año en 2005-2007", BOOM, "c2", mil(BOOM)),
       ("Necesarias al año desde 2031 para cerrar la brecha en 2041 (con la rampa)", RMP_V, "c3", mil(RMP_V)),
       ("Necesarias repartidas por igual en 2026-2040", MED_V, "c3", mil(MED_V)),
       ("Necesarias tras el cierre: hogares nuevos de 2036-2040 y reposición", POST, "c2", mil(POST)),
       ("Terminadas al año hoy (2024-2025)", PROD, "c1", mil(PROD))]
# revisión del autor (pág. 25, «mejora el diseño»): perfil temporal comparable, de lo producido (1995-2025) a lo necesario (2026-2040) y después
def _rampa_fac(a_):
    return PROD if a_ <= 2027 else PROD + (RMP_V - PROD) * min(1.0, (a_ - 2027) / 4)


SER_F = [(a_, float(v), "h") for a_, v in A7.loc[1995:2025].terminadas.items()] + [(a_, _rampa_fac(a_), "n") for a_ in range(2026, 2041)] + [(a_, POST, "p") for a_ in range(2041, 2046)]
W_, H_, X0_, Y0_, TOPF = 1000, 230, 56, 16, 700000
bw_ = (W_ - X0_ - 6) / len(SER_F)
yy = lambda v: Y0_ + (H_ - Y0_) * (1 - v / TOPF)
COLF = {"h": "#0B2545", "n": "#0096D6", "p": "#A9B4C0"}
sv = [f'<svg class="facsvg" viewBox="0 0 {W_} {H_ + 26}" role="img" aria-label="Viviendas al año, 1995-2045: terminadas, necesarias y después del cierre">']
for v in range(0, TOPF + 1, 100000):
    sv.append(f'<line x1="{X0_}" x2="{W_}" y1="{yy(v):.1f}" y2="{yy(v):.1f}" stroke="#D5DAE0" stroke-width="1"/><text x="{X0_ - 6}" y="{yy(v) + 4:.1f}" text-anchor="end" font-size="12" fill="#5B6573">{mil(v)}</text>')
for i, (a_, v, k) in enumerate(SER_F):
    x = X0_ + i * bw_
    sv.append(f'<rect x="{x + 1:.1f}" y="{yy(v):.1f}" width="{bw_ - 2:.1f}" height="{yy(0) - yy(v):.1f}" fill="{COLF[k]}"><title>{a_}: {mil(v) if k == "h" else format(round(v, -2), ",.0f").replace(",", ".")}</title></rect>')
    if a_ % 5 == 0:
        sv.append(f'<text x="{x + bw_ / 2:.1f}" y="{H_ + 18}" text-anchor="middle" font-size="12" fill="#5B6573">{a_}</text>')
ip = [a_ for a_, _, _ in SER_F].index(int(A7.loc[1995:2025].terminadas.idxmax()))
i31, i41 = [a_ for a_, _, _ in SER_F].index(2031), [a_ for a_, _, _ in SER_F].index(2041)
sv.append(f'<text x="{X0_ + (ip + 1.2) * bw_:.1f}" y="{yy(A7.terminadas.max()) + 4:.1f}" font-size="13" fill="#1B2430">Máximo: {mil(A7.terminadas.max())} en {A7.loc[1995:2025].terminadas.idxmax()}</text>')
sv.append(f'<text x="{X0_ + i31 * bw_:.1f}" y="{yy(RMP_V) - 8:.1f}" font-size="13" font-weight="600" fill="#0077AA">Necesarias desde 2031: {RMP41} al año</text>')
sv.append(f'<line x1="{X0_ + i41 * bw_:.1f}" x2="{W_:.1f}" y1="{yy(POST_HI):.1f}" y2="{yy(POST_HI):.1f}" stroke="#5B6573" stroke-width="2" stroke-dasharray="5 4"/>')
i21 = [a_ for a_, _, _ in SER_F].index(2021)
sv.append(f'<text x="{X0_ + i21 * bw_:.1f}" y="{yy(PROD) - 10:.1f}" font-size="13" fill="#1B2430">Hoy: {mil(PROD)}</text>')
sv.append("</svg>")
LEYF = ('<div class="facl"><span><i style="background:#0B2545"></i>Viviendas terminadas (libres y protegidas)</span><span><i style="background:#0096D6"></i>Necesarias para cerrar la brecha en 2041: la actual hasta 2027 (ya visada o en obra) y subida gradual supuesta hasta 2031</span>'
        f'<span><i style="background:#A9B4C0"></i>Tras el cierre, con reposición mínima: {mil(POST)}</span>'
        f'<span><i style="background:none;border-top:2px dashed #5B6573;height:0;margin-top:6px"></i>Tras el cierre, reponiendo las que cumplen 80-100 años: {mil(POST_HI)}</span></div>')
FSVG = f'<h4>Viviendas al año: lo que se hizo, lo que hace falta (el máximo, desde 2031: lo de 2026-2027 ya está visado o en obra) y lo que bastará después</h4>{LEYF}' + "".join(sv)
pagina("6", SEC["6"],
       f"Es factible como esfuerzo temporal, no como flujo constante: {RMP41} viviendas al año son el {n(100 * RMP_V / BOOM)} % de lo que se terminaba en 2005-2007, y cerrada la brecha bastan de {mil(POST)} a {mil(POST_HI)}",
       ancho(FSVG,
             [f"<b>Capacidad:</b> ya se hizo: en 2005-2007 se terminaban {mil(BOOM)} al año. Faltan medios: cerrar la brecha exige unos {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041'))} ocupados más en la construcción (de {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041', 'min'))} a {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041', 'max'))}), que tiene {mill(1000 * (c('V17-D3-OCUPADOS-CONSTRUCCION', 'max') - c('V17-D3-OCUPADOS-CONSTRUCCION')), 1)} millones menos que en 2007, y el crédito al promotor es un {n(-c('CA-CR-saldo-caida'))} % menor. Solo la obra costaría unos {mil(c('V19-P11-COSTE-TITULAR-ANUAL'))} millones de euros al año, sin suelo ({mil(c('V19-P11-COSTE-TITULAR-ANUAL', 'min'))}-{mil(c('V19-P11-COSTE-TITULAR-ANUAL', 'max'))}), frente a {n(7000 * 0.40 / 5)} de la línea de construcción del plan estatal.",
              f"<b>Suelo:</b> en el conjunto, sí: el planeamiento prevé {mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} millones de viviendas pendientes, el doble de las {mill(15 * MED_V, 1)} que hacen falta en 2026-2040. Donde hace falta, no: {SUELO_TXT}; {int(c('V19-P5-SIU-AREAS-BAJO-1'))} grandes áreas no llegan a una por hogar nuevo, y transformar suelo lleva de 10 a 15 años.",
              f"<b>Sostenibilidad:</b> los hogares nuevos bajan de {mill(c('V19-P1-HOGARES-2026-2030'), 2)} millones (2026-2030) a {mill(c('V19-P1-HOGARES-2036-2040'), 2)} (2036-2040). Un sector de {RMP41} al año tendría que reducirse después entre un tercio y más de la mitad: a {mil(POST)} con la reposición mínima o a {mil(POST_HI)} reponiendo las viviendas que cumplen 80-100 años ({mil(REP_POT)} al año). Empezar ya baja el pico ({mil(MED_V)} de media) y lo que sobre puede pasar a reponer y rehabilitar."],
             ""),
       F(["mivau_fo", "mivau_prot", "ine_proh", "ine_epa", "bde_cr", "mivau_siu", "cnmc", "ine_censo"],
         "V19-P7-TERMINADAS-MEDIA-*, V19-P1-PROD-CIERRE-2041*, V19-P11-COSTE-TITULAR-ANUAL, V19-P1-HOGARES-*, B1-H3, V19-P1-EMPLEO-INCREMENTO-2041, V17-D3-OCUPADOS-CONSTRUCCION, CA-CR-saldo-caida, V19-P5-SIU-*, L3-DEF-2125, V17-AUD-OT-OFERTA-DEFICIT-SOBRE-PARQUE, V19-P10-REPOSICION-POTENCIAL",
         f"Necesaria tras el cierre: hogares nuevos proyectados por el INE en 2036-2040 ({mil(c('V19-P1-HOGARES-2036-2040') / 5)} al año) más la reposición del parque ({mil(c('B1-H3') / 10)} al año, cota inferior por residuo: en {int(c('E-B1-Rnopos'))} provincias la tasa de baja medida no es positiva; línea discontinua: viviendas que cumplen 80 o 100 años de vida en 2026-2040 según el año de construcción del Censo 2021, media de los dos supuestos; no es una previsión de derribos); no incluye vivienda secundaria. Suelo necesario: producción media de 2026-2040 por 15 años. Subida de 2028 a 2031: supuesto del informe. {EQUIV} Calibraciones con supuestos, no previsiones."), "factible")

# revisión del autor («expande la parte de la mano de obra y licencias»): de la licencia a la vivienda terminada, y quién la construye
LIC_U = c("V19-P7-LICENCIAS-2024")
INI_M = c("V19-P7-INICIADAS-LIBRES-MEDIA-2024-2025")
OCU, OCU07 = 1000 * c("V17-D3-OCUPADOS-CONSTRUCCION"), 1000 * c("V17-D3-OCUPADOS-CONSTRUCCION", "max")
SER_L = {"lic": ("Viviendas con licencia de nueva planta", "#7FB8E0", "licencias_nueva_planta"), "ini": ("Viviendas libres iniciadas", "#0096D6", "visados"),
         "ter": ("Viviendas terminadas (libres y protegidas)", "#0B2545", "terminadas")}
WL, HL, XL0, YL0, TOPL = 1000, 250, 56, 14, 800000
_al = A7.loc[2000:2025]
xl = lambda a_: XL0 + (WL - XL0 - 40) * (a_ - 2000) / 25
yl = lambda v: YL0 + (HL - YL0) * (1 - v / TOPL)
sl = [f'<svg class="facsvg" viewBox="0 0 {WL} {HL + 26}" role="img" aria-label="Viviendas con licencia, iniciadas y terminadas, 2000-2025">']
for v in range(0, TOPL + 1, 200000):
    sl.append(f'<line x1="{XL0}" x2="{WL - 40}" y1="{yl(v):.1f}" y2="{yl(v):.1f}" stroke="#D5DAE0" stroke-width="1"/><text x="{XL0 - 6}" y="{yl(v) + 4:.1f}" text-anchor="end" font-size="12" fill="#5B6573">{mil(v)}</text>')
for a_ in range(2000, 2026, 5):
    sl.append(f'<text x="{xl(a_):.1f}" y="{HL + 18}" text-anchor="middle" font-size="12" fill="#5B6573">{a_}</text>')
for k, (et, col, var) in SER_L.items():
    ser = _al[var].dropna()
    pts = " ".join(f"{xl(a_):.1f},{yl(v):.1f}" for a_, v in ser.items())
    sl.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="{3 if k == "ter" else 2.5}"' + (' stroke-dasharray="6 4"' if k == "lic" else "") + "/>")
    for a_, v in ser.items():
        sl.append(f'<circle cx="{xl(a_):.1f}" cy="{yl(v):.1f}" r="7" fill="transparent"><title>{et}, {a_}: {mil(v)}</title></circle>')
    a_u = int(ser.index.max())
    sl.append(f'<text x="{xl(a_u) + 6:.1f}" y="{yl(ser.loc[a_u]) + (-6 if k == "lic" else 14 if k == "ter" else 4):.1f}" font-size="12.5" fill="#1B2430">{mil(ser.loc[a_u])}</text>')
sl.append("</svg>")
LEYL = '<div class="facl">' + "".join(f'<span><i style="background:{col}"></i>{e(et)}</span>' for et, col, _ in SER_L.values()) + "</div>"
LSVG = f'<h4>Viviendas al año en cada fase: licencia, inicio de obra y fin de obra, 2000-2025</h4>{LEYL}' + "".join(sl)
pagina("6", SEC["6"],
       f"Producir más depende de licencias y mano de obra: se inician unas {mil(INI_M)} viviendas libres al año, el {n(100 * INI_M / c('V19-P7-INICIADAS-LIBRES-MEDIA-2024-2025', 'max'))} % de las de 2006, y la construcción tiene {mill(OCU07 - OCU, 1)} millones de ocupados menos que en 2007",
       ancho(LSVG,
             [f"<b>Licencias e inicios:</b> en 2024 se concedió licencia para {mil(LIC_U)} viviendas de nueva planta, más del doble que en 2021-2022 ({mil(c('V19-P7-LICENCIAS-2024', 'min'))}); se iniciaron {mil(INI_M)} libres al año en 2024-2025. De la licencia al fin de obra pasan años: entre el inicio y el final, {n(c('B2-H5'), 1)} de media, y se iniciaron unas {mil(c('B1-H7'))} viviendas más de las que se terminaron en 2023-2025. Lo que se termine hasta 2027 ya está, en su mayor parte, iniciado.",
              f"<b>Mano de obra:</b> la construcción ocupa a {mill(OCU, 2)} millones de personas, frente a {mill(OCU07, 2)} en 2007. Producir lo necesario de media hasta 2041 exige unos {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041'))} ocupados más (de {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041', 'min'))} a {mil(1000 * c('V19-P1-EMPLEO-INCREMENTO-2041', 'max'))}, según los ocupados por vivienda). El sector envejece: edad media de unos {n(c('V19-P10-CONSTR-EDAD-MEDIA'))} años (unos {n(c('V19-P10-CONSTR-EDAD-MEDIA', 'min'))} en 2008) y solo un {n(c('V19-P10-CONSTR-MENOS-30'))} % menor de 30 años (un {n(c('V19-P10-CONSTR-MENOS-30', 'min'))} % en 2008). Los extranjeros son el {n(c('V19-P10-CONSTR-EXTRANJERA'))} % de los ocupados y aportaron el {n(c('V19-P10-CONSTR-AUMENTO-EXTRANJERA'))} % del aumento desde 2015.",
              f"<b>Por qué importa:</b> las vacantes declaradas son pocas ({n(round(c('V19-P10-CONSTR-VACANTES'), -2))} al trimestre en 2025, {n(c('V19-P10-CONSTR-VACANTES') / c('V19-P10-CONSTR-VACANTES', 'min'), 1)} veces las de 2016; la encuesta no cubre a los autónomos) frente a los ocupados que faltarían: lo que sí se mide es que las plantillas no se renuevan. No hay estadística oficial del plazo de licencia; el sector cifra el camino del suelo a la llave en 10-12 años (BBVA Research, 2024). Por eso no se cuantifica cuánto adelantaría el cierre agilizar licencias."],
             ""),
       F(["mivau_lic", "mivau_ini", "mivau_fo", "mivau_prot", "ine_epa", "ine_etcl", "ine_imm", "bbvar24"],
         "V19-P10-CONSTR-*, V19-P7-LICENCIAS-2024, V19-P7-INICIADAS-LIBRES-MEDIA-2024-2025, V19-P7-LICENCIAS-POR-INICIADA-2015-2024, B2-H5, B1-H7, V17-D3-OCUPADOS-CONSTRUCCION, V19-P1-EMPLEO-INCREMENTO-2041, V17-D3-COSTE-MANO-OBRA-REAL",
         "Licencias: viviendas en edificación de nueva planta, libres y protegidas, según las licencias que comunican los ayuntamientos. Iniciadas: viviendas libres. "
         "Duración de la obra: retardo medio entre iniciadas y terminadas (ventanas de 2008-2025 a 2022-2025). Ocupados por vivienda terminada: de 2,1 a 6,6 según el año de referencia (2007, 2015-2019 o 2025), con cuota residencial supuesta. "
         "Coste de la mano de obra: índice nacional del INE deflactado con el deflactor del PIB."), "manoobra")


FL = pd.read_csv(MAPAS / "flujos_exterior.csv")
obs_ = FL[FL.tipo.str.startswith("observado")]
pro_ = FL[FL.tipo.str.startswith("proyección")]
xs_ = FL.anio.tolist()
vo = [round(v / 1e3) if a_ in set(obs_.anio) else None for a_, v in zip(FL.anio, FL.saldo_exterior)]
vp = [round(v / 1e3) if a_ in set(pro_.anio) else None for a_, v in zip(FL.anio, FL.saldo_exterior)]
ANIO_FIN = 2045
corte = [i for i, a_ in enumerate(xs_) if a_ <= ANIO_FIN]
g = linea("graf_flujo", {"x": [xs_[i] for i in corte], "s": [{"k": f"Observado: {max(obs_.anio)}", "v": [vo[i] for i in corte], "c": "var(--nv)"},
                                                      {"k": "Proyección INE", "v": [vp[i] for i in corte], "c": "var(--cyan)", "d": 1}],
                    "y": {"min": -300, "max": 800, "step": 100}, "xt": [2008, 2013, 2018, 2022, 2026, 2030, 2035, 2040, 2045], "zero": 1,
                    "marks": [{"x": 2013.0, "t": "Saldo negativo en la crisis"}, {"x": 2026.0, "t": "Proyección"}]}, 400,
          "Saldo migratorio exterior, 2008-2025, y proyección del INE hasta 2045")
pagina("6", SEC["6"],
       f"El INE proyecta que el saldo migratorio exterior se reduzca a la mitad hacia {int(c('V19-P9-FLUJO-PROY-ANIO-MITAD'))}; es un supuesto, y en el pasado el flujo se ha movido con el empleo",
       ancho(g, [f"De {mil(c('V19-P9-FLUJO-MEDIA-RECIENTE'))} personas al año (media 2022-2025) a {mil(c('V19-P9-FLUJO-PROY-2035'))} en 2035 y {mil(c('V19-P9-FLUJO-PROY-2040'))} en 2040. El INE supone una convergencia gradual a su media; no es una previsión condicionada a la economía.",
                f"El flujo es procíclico: en 2013, con la destrucción de empleo, el saldo fue de {mil(c('V19-P9-FLUJO-MINIMO-CRISIS'))} personas. En el pasado el saldo se ha movido con el empleo; si este sigue creciendo, el supuesto del INE podría quedarse corto.",
                f"Objetivo de cierre en 2041: producir cada año de {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'min'))} a {mil(c('V19-P6-PROD-CIERRE-2041-MIGR', 'max'))} viviendas según el escenario migratorio del INE ({mil(c('V19-P6-PROD-CIERRE-2041-MIGR'))} con el central si se produce lo mismo cada año desde 2026), frente a {mil(PROD)} en 2024-2025. Objetivo distinto del de la pág. §pg:porque§ ({mil(NEC10)}: cerrar la brecha en 2036)."],
            "Saldo migratorio exterior (inmigraciones menos emigraciones), miles de personas al año"),
       F(["ine_em", "ine_prop", "ine_proh"], "V19-P9-FLUJO-*, V19-P6-PROD-CIERRE-2041-MIGR",
         "Estadística de Migraciones hasta 2020 y de Migraciones y Cambios de Residencia desde 2021 (dos operaciones distintas). Proyección: inmigraciones menos emigraciones de las Proyecciones de Población 2026-2075 en el gráfico; el punto 3 usa los escenarios migratorios de sensibilidad del INE."), "flujo")
# ---------------- ¿bajarán los precios? Respuesta condicional (dimensión pedida por el autor, 2026-12-06)
BJ = [("Que suban los tipos de interés", f"De {n(c('V18-B5-E7', 'min'))} a {n(c('V18-B5-E7', 'max'))} % del precio por cada 100 puntos básicos, a dos años (literatura); en este estudio, {n(c('V18-E7-R3'), 1)} % el precio nominal con datos hasta 2022 y {n(c('V18-E7-A1'), 1)} %, no significativo, hasta 2026",
       "El tipo de las nuevas hipotecas baja desde 2024: se asocia a más precio, no a menos"),
      ("Que se construya mucho más", f"Construcción adicional: {_r6('a_construccion', 'compra')} la compra y {_r6('a_construccion', 'alquiler')} el alquiler a diez años, frente a no hacerlo (comunidad mediana)",
       f"Se terminan {mil(PROD)} viviendas al año y lo que se termina hasta 2027 ya está visado o en obra; al ritmo actual la brecha crece hasta {mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} millones en 2041"),
      ("Que llegue menos población", f"De +{n(E3_POS.min(), 1)} a +{n(E3_POS.max(), 1)} % de precio por cada 1 % más de población donde se suma a la de los residentes (fuera de España)",
       f"El INE supone que el saldo migratorio se reduce a la mitad hacia {int(c('V19-P9-FLUJO-PROY-ANIO-MITAD'))}; los hogares nuevos pasan de {mill(c('V19-P1-HOGARES-2026-2030'), 2)} millones en 2026-2030 a {mill(c('V19-P1-HOGARES-2036-2040'), 2)} en 2036-2040"),
      ("Una recesión con paro y crédito cortado, como en 2008-2013", f"El precio real cayó un {n(-REAL_['P2'])} % entre 2008 y 2013",
       f"Crédito para vivienda en el {n(c('V17-B5-CREDITO-PIB'))} % del PIB (máximo: {n(c('V19-P7-CREDITO-PIB-PICO'))} %) y dudosidad del {n(c('V17-B5-DUDOSIDAD'), 2)} %: no hay un sobreendeudamiento como el de 2008"),
      ("Más ayudas a la compra o rebajas de impuestos", f"En los escenarios, precio de mercado más alto: {_r6('e_ayuda_demanda', 'compra')} las ayudas y {_r6('f1_rebaja_ITP_IVA_vivienda_nueva', 'compra')} la rebaja del ITP o el IVA (comunidad mediana, diez años)",
       "Ya existen (bono joven, avales): no añaden viviendas")]
tbj = "".join(f"<tr><td><b>{e(a_)}</b></td><td>{e(b_)}</td><td>{e(d_)}</td></tr>" for a_, b_, d_ in BJ)
pagina("6", SEC["6"],
       "¿Bajarán los precios? Sin un choque como el de 2008-2013, ningún dato apunta a una bajada nominal general; lo alcanzable es que suban menos que la renta, y eso depende de producir más donde falta",
       '<table class="stack med bjr"><thead><tr><th>Qué tendría que pasar</th><th>Cuánto mueve el precio</th><th>Qué indican los datos hoy</th></tr></thead>'
       f'<tbody>{tbj}</tbody></table>'
       '<ul class="row3">'
       f'<li><b>Respuesta corta:</b> no hay una presión a la baja a la vista. La demanda sigue ({mill(c("V19-P1-HOGARES-2026-2030"), 2)} millones de hogares nuevos en 2026-2030), la oferta tarda y los tipos bajan. El precio nominal solo cayó de forma general con paro masivo y crédito cortado.</li>'
       f'<li><b>Lo que sí puede pasar:</b> que el precio suba menos que la renta. Producir el triple de forma gradual cierra la brecha a 1 de enero de {int(c("V19-P1-CIERRE-X3-RAMPA"))} con los supuestos centrales (pág. §pg:cuando§); en real, el precio ya está un {n(-c("V19-P7-VT-REAL-FRENTE-2008"))} % por debajo de 2008 con el valor tasado (un {n(-c("V19-P7-IPV-REAL-FRENTE-PICO"))} % por debajo de su máximo de 2007 con el IPV del INE).</li>'
       '<li><b>Dónde puede bajar:</b> en las provincias que pierden población el problema es de demanda, no de oferta (pág. §pg:donde§). En los mercados con más presión, solo si la oferta crece durante años más deprisa que los hogares.</li></ul>',
       F(["bde_si", "mivau_vt", "ine_cnt", "ine_prop", "ine_proh", "go2013", "saiz2007", "docfinal"],
         "V18-B5-E7, V18-E7-R3, V71-S3-R6-*-compra-precio10a, V71-S3-R6-*-alquiler-precio10a, V19-P1-*, V19-P9-FLUJO-PROY-ANIO-MITAD, V18-C5-2008T1-2013T4-00-NOEXPL-P, V17-B5-*, V19-P7-*",
         "Respuesta condicional, no una previsión: este estudio no tiene un modelo de previsión del precio. Tipos: estimación propia con un modelo de vectores autorregresivos (intervalo de "
         f"{n(c('V18-E7-R3', 'min'), 1)} a {n(c('V18-E7-R3', 'max'), 1)} %). Escenarios de medidas: calibraciones por comunidad autónoma frente a no aplicarlas (pág. §pg:corto§). Precio real: valor tasado deflactado con el deflactor del PIB."), "bajaran")


LP = [
    ("1", "Densificar y regenerar", f"En el municipio de Madrid el planeamiento permite {n(c('V19-P9-MAD-PENDIENTES-CAPITAL'), 2)} viviendas por hogar nuevo. En el conjunto de las seis grandes áreas, con un 50 % más de densidad, el suelo previsto pasa de {n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} a {n(c('V19-P5-SIU-PENDIENTES-6AREAS', 'max'), 2)} viviendas por hogar nuevo.",
     "Decisiones: edificabilidad, regeneración de tejidos obsoletos y cambios de uso de oficinas y suelo terciario."),
    ("2", "Ampliar el mercado metropolitano", f"Ya ocurre sin planificación: saldo migratorio interior de {signo(c('V19-P9-PROV-GUADALAJARA-SALDO-INTERIOR'))} por 1.000 habitantes en Guadalajara y {signo(c('V19-P9-PROV-TOLEDO-SALDO-INTERIOR'))} en Toledo. El suelo disponible está fuera del núcleo.",
     "Condición: transporte público que sitúe ese suelo a menos de una hora del empleo; sin él, el coste se traslada a la movilidad."),
    ("3", "Diversificar los polos de empleo", f"Hoy el empleo se concentra más: las cinco provincias con más empleo en 2015 captaron el {n(c('V19-P9-PROV-TOP5FIJO-CUOTA-EMPLEO-NUEVO'))} % del empleo nuevo con el {n(c('V19-P9-PROV-TOP5FIJO-PESO-EMPLEO-2015'))} % del de 2015. El interior tiene parque disponible.",
     "Límite: la aglomeración del empleo cualificado es una tendencia europea de décadas; no sustituye a las dos primeras vías."),
]
lp = "".join(f'<div class="lp"><span class="lpn">{a_}</span><h3>{e(t)}</h3><p>{e(x)}</p><p class="lpx">{e(y)}</p></div>' for a_, t, x, y in LP)
pagina("6", SEC["6"],
       f"El suelo en desarrollo no cubre los hogares nuevos en Palma ({n(PALMA, 2)}), Barcelona ({n(SIU['BARCELONA'], 2)}) ni Valencia ({n(SIU['VALENCIA'], 2)}), y en Madrid queda justo en {n(SIU['MADRID'], 2)}; allí, las alternativas (densificar, ampliar el mercado metropolitano o repartir el empleo) tardan más de una década en dar viviendas",
       '<div class="kfig">'
       f'<div><b>{n(PALMA, 2)} a {n(SIU["MADRID"], 2)}</b><span>viviendas previstas en el suelo en desarrollo por hogar nuevo proyectado en Palma, Barcelona, Valencia y Madrid (Sevilla, {n(SIU["SEVILLA"], 2)}). Con los solares del Catastro, Barcelona, Valencia y Madrid superan 1 (de {n(c("V19-P5-SIU-MAS-SOLARES-VALENCIA"), 2)} a {n(c("V19-P5-SIU-MAS-SOLARES-MADRID"), 2)}); Palma, no ({n(PALMA_SOL, 2)})</span></div>'
       '<div><b>10-15 años</b><span>lo que tarda en transformarse el suelo, según la CNMC</span></div>'
       f'<div><b>{mill(c("V19-P5-SIU-PENDIENTES-ESPANA"), 1)} M</b><span>viviendas previstas en el conjunto de España: el suelo escasea donde hace falta, no en el agregado</span></div>'
       f'<div><b>{mill(c("V19-P1-HOGARES-2026-2030"), 2)} M → {mill(c("V19-P1-HOGARES-2036-2040"), 2)} M</b><span>hogares nuevos proyectados en 2026-2030 y en 2036-2040: la demanda baja, pero sigue</span></div>'
       '</div>'
       f'<div class="lps">{lp}</div>',
       F(["mivau_siu", "cnmc", "ine_proh", "ine_epa", "hm2019", "bde_ia25"], "V19-P9-MAD-PENDIENTES-CAPITAL, V19-P5-SIU-PENDIENTES-*, V19-P5-SIU-MAS-SOLARES-*, V19-P9-PROV-*, V19-P1-HOGARES-*",
         "Caminos compatibles con los datos donde el suelo escasea; su efecto no está medido. El Banco de España propone también suelo, planeamiento más ágil, rehabilitación y transporte metropolitano."), "largo")


# ================================================================== Contraste, confianza y fuentes
inst = [
    ("Déficit acumulado reciente", f"{mil(c('V19-P7-DEFICIT-2021-2025', 'min'))}-{mil(c('V19-P7-DEFICIT-2021-2025', 'max'))} (2021-2025; central {mil(c('V19-P7-DEFICIT-2021-2025'))})", "Banco de España: unas 750.000 (2021-2025); Comisión Europea: unas 600.000", "Coherente", "bde_ia25"),
    ("Dónde se concentra la escasez", f"Seis mayores áreas urbanas: {n(c('V19-P5-CUOTA-POB-6AREAS'))} % del aumento de población (2015-2025); las cinco provincias con más déficit, el {n(c('V19-P2-CUOTA-HOGARES-TOP5-DEFICIT'))} % de los hogares nuevos proyectados (2026-2030)", "JRC: casi el 70 % en cinco áreas metropolitanas; FMI: grandes áreas y zonas turísticas", "Mismo patrón; la cuota depende de cómo se delimite cada área", "ec_plan"),
    ("Respuesta de la oferta", f"Producción (2024-2025) menos de una sexta parte de la de 2005-2007; triplicarla de forma gradual no cierra la brecha en 2041 en el {n(NOC)} % de las combinaciones de supuestos (sin ponderar)", "Banco de España: elasticidad a largo plazo en torno a 0,45; oferta «sistemáticamente por debajo de la demanda»", "Coherente", "bde_ia25"),
    ("Suelo", f"{mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} millones de viviendas pendientes en el SIU; {n(c('V19-P5-SIU-PENDIENTES-6AREAS'), 2)} por hogar nuevo en las seis mayores áreas", "Banco de España: unos 7 millones en el planeamiento y 1,1 en las seis áreas; CNMC: 10-15 años de proceso", "Coherente; aquí se usa solo la parte pendiente", "cnmc"),
    ("Sobrevaloración", "No se publica medida propia (sin cointegración)", "Banco de España: rango de indicadores con incertidumbre alta", "No se publica cifra propia", "bde_si"),
    ("Esfuerzo del inquilino", f"{n(c('V10-ATL-A1'), 1)} % de los inquilinos de mercado en sobrecarga (más del 40 % de la renta, 2025)", "Banco de España: esfuerzo medio por encima del 25 %; un tercio en sobresfuerzo", "Coherente (umbrales distintos)", "bde_nunez"),
]
tb = "".join(f'<tr><td>{e(a_)}</td><td>{e(b_)}</td><td>{e(c_)} <a href="#r{NUM[k]}">[{NUM[k]}]</a></td><td>{e(d_)}</td></tr>' for a_, b_, c_, d_, k in inst[1:])
lo_, ce_, hi_ = c("V19-P7-DEFICIT-2021-2025", "min"), c("V19-P7-DEFICIT-2021-2025"), c("V19-P7-DEFICIT-2021-2025", "max")
esc = lambda v: f"{100 * v / 1_000_000:.1f}%"
dfx = ('<div class="dfr"><span>Este informe (rango por supuestos)</span><span class="dft"><i class="rgb" style="left:' + esc(lo_) + ';width:' + esc(hi_ - lo_) + '"></i>'
       '<i class="pt" style="left:' + esc(ce_) + '"></i></span><b>' + mil(lo_) + '-' + mil(hi_) + '</b></div>'
       '<div class="dfr"><span>Banco de España (2026)</span><span class="dft"><i class="pt o" style="left:' + esc(750_000) + '"></i></span><b>unas 750.000</b></div>'
       '<div class="dfr"><span>Comisión Europea (2025)</span><span class="dft"><i class="pt o" style="left:' + esc(600_000) + '"></i></span><b>unas 600.000</b></div>'
       '<div class="dfr ax"><span></span><span class="dft"><em style="left:0">0</em><em style="left:50%">500.000</em><em style="left:100%">1.000.000</em></span><b></b></div>')
pagina("", "Contraste con las instituciones",
       "Las cifras coinciden con las del Banco de España, la Comisión Europea y el FMI o caen en su rango; difieren por definición, y en la sobrevaloración este informe no publica cifra propia",
       f'<div class="dfx"><h4>Déficit de vivienda acumulado 2021-2025, viviendas</h4>{dfx}</div>'
       f'<p class="note"><b>Por qué difieren las cifras del déficit:</b> las tres caen en el rango de este informe. La central ({mil(ce_)}) resta las viviendas terminadas y no descuenta las que desaparecen; si se descuentan las bajas estimadas, sube a {mil(c("T1-H10"))} (hogares hasta el 1-10-2025), cerca de la del Banco de España. El rango sale de cómo se miden los hogares (EPA con distintas correcciones o ECP) y la oferta (terminadas o aumento del Catastro); con los hogares de la ECP hasta el 1-1-2026 sale {mil(c("V19-P7-DEFICIT-ECP-2021-2025"))}, sin bajas. Las instituciones no publican su cálculo con detalle suficiente para reproducirlo.</p>'
       f'<table class="stack inst"><thead><tr><th>Pregunta</th><th>Este informe</th><th>Instituciones</th><th>Lectura</th></tr></thead><tbody>{tb}</tbody></table>',
       F(["bde_ia25", "bde_ia23", "ec", "ec_plan", "imf", "cnmc", "bde_nunez"], "V19-P7-DEFICIT-2021-2025, T1-H10, V19-P5-*, V19-P1-*, V10-ATL-A1",
         "Las cifras de las instituciones se citan como las publican; las del Banco de España de 2024 y de la Comisión de 2025 se tomaron del original o de su resumen, según consta en el anexo de bibliografía del estudio."), "contraste")

# ---- Contraste con otros análisis: centros de análisis, ensayo y opinión de expertos
N10, N10L, N10H = c("E-B1-N10"), c("E-B1-N10", "min"), c("E-B1-N10", "max")
otros = [
    ("Déficit desde 2021", f"{mil(c('V19-P7-DEFICIT-2021-2025'))} (2021-2025; de {mil(c('V19-P7-DEFICIT-2021-2025', 'min'))} a {mil(c('V19-P7-DEFICIT-2021-2025', 'max'))}); cinco provincias, el {n(c('V19-P2-CUOTA-HOGARES-TOP5-DEFICIT'))} % de los hogares nuevos proyectados", "CaixaBank Research: déficit de al menos 734.000 viviendas (hasta 2025); el 49 % en Madrid, Barcelona, Valencia, Alicante y Murcia", "Coherente: misma cuenta (hogares menos terminadas)", "cbr26"),
    ("Hogares nuevos en diez años", f"{mill(c('B1-H4'), 2)} millones en 2026-2035 (proyección del INE 2026-2041)", "Galindo: 2,8 millones en 2025-2034 (proyección del INE 2024-2039)", "Difiere por la edición: la proyección vigente del INE es más baja", "galindo25"),
    ("Atraso acumulado", f"{mill(c('B1-H2'), 2)} millones (déficit 2021-2025 más emancipación retrasada; {mill(c('B1-H2', 'min'), 2)}-{mill(c('B1-H2', 'max'), 2)})", "Galindo: unos 700.000 hogares si la emancipación se igualara a la media de la UE", "Difiere por concepto: la suya es un objetivo, la nuestra una medida", "galindo25"),
    ("Suelo en desarrollo", f"{mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} millones de viviendas pendientes en el SIU", "BBVA Research: 6,8 millones, menos donde hay más presión", "Coherente", "bbvar24"),
    ("Plazos del suelo a la llave", "Sin estadística oficial de plazos: no se mide", "BBVA Research: 10-12 años (planeamiento 5-6, urbanización 3,5, licencia y obra 2-2,5)", "Fuente sectorial, sin contraste oficial", "bbvar24"),
    ("Mano de obra", f"Edad media de los ocupados de la construcción: unos {n(c('V19-P10-CONSTR-EDAD-MEDIA'))} años en 2025 ({n(c('V19-P10-CONSTR-EDAD-MEDIA', 'min'))} en 2008)", "BBVA Research: de 37,3 años (2007) a 45,1 (2022)", "Coherente", "bbvar24"),
    ("Qué frena la oferta", "Donde no hay margen se construye poco; donde lo hay, las restricciones señaladas son el suelo, los plazos y la mano de obra. Grandes tenedores: sin relación clara con el alquiler", "Economistas valencianos: costes y burocracia 4,09 sobre 5; fondos e inversión 3,49 (el factor menos señalado)", "Coherente; es opinión, no evidencia", "ccecv26"),
    ("Medidas de demanda", f"En los escenarios, las ayudas a la compra se asocian a un precio de mercado {n(c('V71-S3-R6-e_ayuda_demanda-compra-precio10a'), 1)} % más alto", "Funcas: efectos «dudosos a corto plazo y negativos a largo plazo»; Hilber: reformar el planeamiento y ampliar la oferta", "Coherente", "funcas26"),
    ("Topes al alquiler", f"Renta de los contratos nuevos un {n(-100 * c('V18-E2-R1'), 1)} % menor en Cataluña (sugestivo); sin efecto claro en el número de contratos; la calidad no se mide", "Economistas valencianos: el 48,0 % espera deterioro del parque; el 20,1 %, precios más bajos", "En parte distinto: la evidencia muestra rentas algo menores; el deterioro no está medido", "ccecv26"),
]
tbo = "".join(f'<tr><td>{e(a_)}</td><td>{e(b_)}</td><td>{e(c_)} <a href="#r{NUM[k]}">[{NUM[k]}]</a></td><td>{e(d_)}</td></tr>' for a_, b_, c_, d_, k in otros)
esc4 = lambda v: f"{100 * v / 4_000_000:.1f}%"
dfo = ('<div class="dfr"><span>Este informe (rango por supuestos)</span><span class="dft"><i class="rgb" style="left:' + esc4(N10L) + ';width:' + esc4(N10H - N10L) + '"></i>'
       '<i class="pt" style="left:' + esc4(N10) + '"></i></span><b>' + mill(N10, 2) + ' M (' + mill(N10L, 1) + '-' + mill(N10H, 1) + ')</b></div>'
       '<div class="dfr"><span>Este informe, sin restar vacías ni obra en curso (' + mil(c("V19-P1-PROD-CIERRE-2036")) + ' × 10)</span><span class="dft"><i class="pt" style="left:' + esc4(10 * c("V19-P1-PROD-CIERRE-2036")) + '"></i></span><b>' + mill(10 * c("V19-P1-PROD-CIERRE-2036"), 1) + ' M</b></div>'
       '<div class="dfr"><span>Galindo (2025)</span><span class="dft"><i class="pt o" style="left:' + esc4(3_000_000) + '"></i></span><b>3 M</b></div>'
       '<div class="dfr ax"><span></span><span class="dft"><em style="left:0">0</em><em style="left:25%">1</em><em style="left:50%">2</em><em style="left:75%">3</em><em style="left:100%">4</em></span><b></b></div>')
pagina("", "Contraste con otros análisis",
       f"Otros análisis dan cifras del mismo orden: el déficit de CaixaBank Research cae en el rango del informe, y los 3 millones de Galindo equivalen a nuestra cifra sin restar las vacías movilizables ({mill(10 * c('V19-P1-PROD-CIERRE-2036'), 1)} M)",
       f'<div class="dfx"><h4>Viviendas necesarias en diez años (2026-2035), millones</h4>{dfo}</div>'
       f'<p class="note"><b>Por qué difiere Galindo:</b> usa la proyección de hogares del INE de 2024 (2,8 millones en 2025-2034, frente a {mill(c("B1-H4"), 2)} en la vigente) y suma unos 700.000 hogares como objetivo de emancipación; su cifra es «un horizonte». Este informe resta las vacías movilizables y la obra en curso; sin restarlas, producir para cerrar en diez años ({mil(c("V19-P1-PROD-CIERRE-2036"))} al año) suma {mill(10 * c("V19-P1-PROD-CIERRE-2036"), 1)} millones. La encuesta a economistas es opinión, no prueba.</p>'
       f'<table class="stack inst ot"><thead><tr><th>Pregunta</th><th>Este informe</th><th>Otros análisis</th><th>Lectura</th></tr></thead><tbody>{tbo}</tbody></table>',
       F(["galindo25", "bbvar24", "cbr26", "funcas26", "ccecv26", "ine_proh", "mivau_siu"], "V19-P7-DEFICIT-2021-2025, V19-P2-CUOTA-HOGARES-TOP5-DEFICIT, V71-S3-R6-e_ayuda_demanda-compra-precio10a, E-B1-N10, B1-H2, B1-H4, B1-H6, V19-P5-SIU-PENDIENTES-ESPANA, V17-D3-OCUPADOS-CONSTRUCCION, V18-E2-R1, V19-P1-PROD-CIERRE-2036",
         "Necesidad en diez años: hogares nuevos, atraso, reposición y vacancia friccional, menos vacías movilizables y obra en curso, sumada por provincias. Las cifras de los otros análisis se citan como las publican; la encuesta es de autoselección, ponderada por sus autores."), "contraste2")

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


LEE = {"Viviendas turísticas": "Más densidad turística, alquiler algo más alto (Barcelona)", "Topes al alquiler, renta": "Renta de los contratos nuevos un 3,8 % menor", "Topes al alquiler, contratos": "Sin efecto claro en el número de contratos", "Inmigración": "Intervalo demasiado amplio para concluir", "Tipos de interés": f"+100 puntos básicos: precio un {n(-c('V18-E7-R3'), 1)} % menor a dos años con datos hasta 2022; con la muestra hasta 2026, {n(-c('V18-E7-A1'), 1)} % menor y sin significación", "ITP": "Asociación pequeña y de signo inestable", "Grandes tenedores": "Sin relación clara con el alquiler", "Renta (corto plazo)": "Relación débil a corto plazo"}
# revisión del autor (pág. 29, «¿son puntos porcentuales?»): cada valor con su unidad; los log × 100 equivalen aproximadamente a %
UNI = {"Viviendas turísticas": "log del alquiler por punto de densidad turística (×100 ≈ %)", "Topes al alquiler, renta": "log de la renta (×100 ≈ %): −0,038 ≈ −3,8 %",
       "Topes al alquiler, contratos": "log de los contratos (×100 ≈ %)", "Inmigración": "€/m² por punto de población",
       "Tipos de interés": "% del precio por +100 pb", "ITP": "log del precio por punto del tipo (×100 ≈ %)",
       "Grandes tenedores": "% del alquiler por punto de cuota", "Renta (corto plazo)": "% del precio por 1 % de renta"}
filas_e = []
for fac, dis, k, pv, cl, nota, li in DIS:
    if not k:
        continue
    g_ = forest(k)
    est = fmt_est(k)
    pt = "—" if pv is None else ("&lt; 0,001" if pv < 0.001 else n(pv, 3))
    filas_e.append(f'<tr><td><b>{e(fac)}</b></td><td class="fc">{g_}</td><td class="fe">{est}</td><td>{e(LEE[fac])}<span class="un">Unidad: {e(UNI[fac])}</span></td><td>{pt}</td>'
                   f'<td><span class="cs {CLASE[cl]}">{e(cl.capitalize())}</span></td><td>{e(li)}</td></tr>')
# Reestimación con todos los municipios (revisión de diciembre de 2026, exploratoria): la tabla sigue con las estimaciones pre-registradas.
_K37 = pd.read_csv(RAIZ / "output" / "v19" / "reestimacion_k37" / "comparacion.csv")
_K37C = _K37[(_K37.pasada == "municipios V15/V16 abiertos") & _K37.cambia_clase.astype(bool)]
assert set(_K37C.id) <= {"V18-E1-R1", "V18-E1-R4", "V18-E6-R1"}, f"K37: cambia de clase algo no previsto en el texto: {sorted(set(_K37C.id))}"
assert CK.loc["V19-K37-E2-R1", "clasificacion_v18"] == "SUGESTIVO" and CK.loc["V19-K37-E10-A1", "clasificacion_v18"] == "ASOCIACIÓN"
assert {CK.loc[k, "clasificacion_v18"] for k in ("V19-K37-E6-R1", "V19-K37-E1-R1")} == {"ASOCIACIÓN"}, "K37: revisar la nota (clase de E1-R1 o E6-R1)"
K37_NOTA = (f'<p class="note"><b>Con todos los municipios</b> (reestimación exploratoria, diciembre de 2026): '
            f'topes, {n(c("V19-K37-E2-R1"), 3)} ({n(c("V19-K37-E2-R1", "min"), 3)} a {n(c("V19-K37-E2-R1", "max"), 3)}), sigue sugestivo; '
            f'grandes tenedores, {n(c("V19-K37-E10-A1"), 2)} ({n(c("V19-K37-E10-A1", "min"), 2)} a {n(c("V19-K37-E10-A1", "max"), 2)}), el intervalo ya no cruza el cero, pero en la variación 2019-2024 no hay relación; '
            "la obra nueva en València y las viviendas turísticas por barrio pasan a estimarse, sin relación detectable. Ninguna identifica un efecto.</p>")
CUENTA = {k: sum(1 for x in DIS if x[4] == k) for k in CLASE}
NOEST = [x for x in DIS if not x[2]]
LLANO = {"Ayudas a la demanda": "No hay datos públicos de quién recibe las ayudas.",
         "Oferta (elasticidad)": "El instrumento apenas se mueve con la oferta: cualquier cifra sería ruido.",
         "Oferta nueva cercana": "Con la muestra fijada antes de estimar, muy pocas zonas con obra nueva; con todos los municipios ya se puede estimar (ver nota).",
         "Compradores no residentes": "Muy pocos orígenes distintos para separar su efecto.",
         "Recargo a las vacías": "No hay registro público de dónde se aplica el recargo.",
         "Vivienda protegida": f"Instrumento sin fuerza; solo una asociación de +{n(c('V19-K31-E12-A2'))} % en el valor tasado."}
assert set(LLANO) == {x[0] for x in NOEST}
noest = "".join(f'<div><b>{e(fac)}</b><span>{e(LLANO[fac])}</span></div>' for fac, *_ in NOEST)
noest = (f'<div class="ne"><h4>Lo que no se pudo estimar ({len(NOEST)}): se decidió antes de ver ningún resultado y se dice el motivo</h4>'
         f'<div class="neg">{noest}</div></div>')
pagina("", "Anexo técnico · Lo que mide la econometría",
       f"De {len(DIS)} diseños planificados, {len(DIS) - len(NOEST)} se pudieron estimar; solo los topes al alquiler de Cataluña dan una señal, sugestiva, y {len(NOEST)} no se pudieron estimar, por falta de datos o porque el diseño no tenía fuerza",
       '<table class="fr"><thead><tr><th>Factor</th><th>Estimación e intervalo (cero en el centro)</th><th>Valor [intervalo]</th><th>Qué dice</th><th>p ajustado</th><th>Clase</th><th>Literatura</th></tr></thead><tbody>'
       + "".join(filas_e) + "</tbody></table>" + K37_NOTA + noest,
       F(["repo", "docfinal", "glo2020", "mgm2023", "go2013", "mense"], "V18-E*, V18-F1-R1, V18-B5-E*, V19-K31-E12-A2, V19-K37-E2-R1, V19-K37-E10-A1, V19-K37-E10-A1-d, V19-K37-E6-R1, V19-K37-E1-R1",
         "Clases fijadas antes de estimar: IDENTIFICADO (diseño creíble que supera todas las pruebas), SUGESTIVO (alguna prueba débil no decisiva o un tope del diseño), ASOCIACIÓN (sin identificación o con un fallo decisivo), NO CONCLUYENTE (el diseño supera las pruebas, pero no permite descartar un efecto del tamaño de referencia), "
         "NO ESTIMABLE (faltan datos, fuerza o potencia, decidido antes de ver el resultado). p ajustado por Holm dentro de cada familia (BY en grandes tenedores). "
         "Cada fila usa su propia escala: el gráfico solo enseña si el intervalo cruza el cero."), "econometria")

# revisión del autor (pág. 30, «indicar qué se estudió y dónde en cada modelo, citar método, bibliografía y fuente»)
FICHA = {
    "Viviendas turísticas": ("Alquiler mediano por sección según su densidad turística de 2018. Barcelona: 769 de 1.068 secciones, 2011-2019.",
                             "Diferencias en diferencias con dosis continua; sensibilidad a tendencias previas; errores espaciales y bootstrap por barrio", ["cgbs2024", "rr2023", "conley1999", "mw2018"],
                             ["serpavi", "bcn_hut"], ["glo2020", "fedea_str"]),
    "Topes al alquiler, renta": ("Renta de los contratos nuevos: 49 municipios regulados por la Ley 11/2020 y 94 de control en Cataluña, 2019T1-2022T1.",
                                 "Diferencias en diferencias con efectos de municipio y trimestre; bootstrap por municipio; tendencias previas", ["cs2021", "rr2023", "mw2018"],
                                 ["incasol"], ["jms2023", "mgm2023", "khol2024", "pg2026"]),
    "Topes al alquiler, contratos": ("Contratos nuevos por 1.000 habitantes: 49 regulados y 156 de control, 2019T1-2022T1.",
                                     "El mismo diseño; falla el placebo de fecha", ["cs2021", "mw2018"], ["incasol", "ine_padron"], ["mgm2023", "khol2024"]),
    "Inmigración": ("Variación del valor tasado según la entrada de extranjeros: 39 provincias, 2002 y 2004-2008.",
                    "Variable instrumental con el asentamiento histórico por nacionalidad (shift-share); F efectivo e intervalo de Anderson-Rubin", ["gpss2020", "bhj2022", "mop2013"],
                    ["mivau_vt", "ine_padron", "eu_migr"], ["go2013", "saiz2007", "sa2015", "tm2023"]),
    "Tipos de interés": ("Precio a 8 trimestres tras +100 pb del euríbor: España, 2008T1-2022T4 (y hasta 2026T2).",
                         "BVAR recursivo de siete variables (réplica del Banco de España); la proyección local con sorpresas del BCE tiene un instrumento débil", ["bgr2010", "sj2023", "jk2020", "mop2013"],
                         ["mivau_vt", "ine_cnt", "bde_si"], ["sj2023"]),
    "ITP": ("Valor tasado tras cambios del tipo del ITP: 30 provincias de 7 comunidades, 2007T1-2026T2.",
            "Diferencias en diferencias con intensidad variable; calendarios aleatorizados", ["dcdh2026", "sab2021"], ["mivau_vt", "repo"], []),
    "Grandes tenedores": ("Alquiler por m² según el % de viviendas de titulares con más de 10: 1.365 municipios, 2024 y 2019-2024.",
                          "Mínimos cuadrados con efectos de provincia; bootstrap por provincia y errores espaciales", ["mw2018", "conley1999"], ["serpavi", "catastro", "ine_adrh"], []),
    "Renta (corto plazo)": ("Precio real según la renta real de los hogares: España, 1999T1-2026T2.",
                            "Corrección del error y ARDL con contraste de límites; sin relación de largo plazo", ["pss2001"], ["mivau_vt", "ine_cnt"], []),
    "Ayudas a la demanda": ("Qué parte de la ayuda al alquiler (Bono Alquiler Joven) acaba en la renta.", "Comprobación de datos y efecto mínimo detectable, sin estimación", [], ["repo"], ["kang2010"]),
    "Oferta (elasticidad)": ("Respuesta de las viviendas iniciadas al precio: 39 provincias, 2002-2023.", "Variable instrumental con un Bartik de empleo", ["gpss2020", "mop2013"],
                             ["mivau_vt"], ["sj2013", "saiz2010"]),
    "Oferta nueva cercana": ("Alquiler junto a edificios nuevos de 20 viviendas o más (2015-2018): provincia de València, 33 secciones y 74 de control, 2011-2024.",
                             "Diferencias en diferencias apiladas por cohorte, con controles aún no expuestos", ["cs2021"], ["catastro", "serpavi"], ["mense", "amr2023"]),
    "Compradores no residentes": ("Precio según el riesgo en los países de origen, ponderado por la exposición de 2003: 39 provincias.",
                                  "Shift-share por choques; con menos de 10 choques efectivos no se estima", ["bhj2022"], ["ine_padron"], ["br2018"]),
    "Recargo a las vacías": ("Efecto del recargo del IBI sobre las vacías y el alquiler.", "Comprobación de datos, sin estimación: no hay registro de dónde se aplica", [], ["repo"], []),
    "Vivienda protegida": ("Obra libre iniciada y valor tasado según la protegida calificada: provincias, 2002-2024.",
                           "Variable instrumental provincial con efectos de provincia y año, al estilo de Chapelle (2015)", ["chap2015", "mop2013"], ["mivau_prot", "mivau_vt"], []),
}
assert set(FICHA) == {x[0] for x in DIS}, "FICHA: falta o sobra algún diseño"
_cl = {x[0]: x[4] for x in DIS}
filas_f = "".join(
    f'<tr><td><b>{e(fac)}</b><span class="cs {CLASE[_cl[fac]]}">{e(_cl[fac].capitalize())}</span></td><td>{e(q_)}</td><td>{e(m_)}{(" " + citas(mr)) if mr else ""}</td>'
    f'<td>{citas(dr)}</td><td>{citas(lr) if lr else "—"}</td></tr>'
    for fac, (q_, m_, mr, dr, lr) in FICHA.items())
pagina("", "Anexo técnico · Lo que mide la econometría",
       "Cada diseño vale para el territorio y el periodo en que se estimó (Barcelona, Cataluña, València, provincias o España): no se extrapola sin más al conjunto del país",
       '<table class="fich"><thead><tr><th>Factor y clase</th><th>Qué se estudió y dónde</th><th>Método [referencia]</th><th>Datos</th><th>Literatura</th></tr></thead><tbody>' + filas_f + "</tbody></table>",
       F(["repo", "docfinal"], "V18-E*, V18-F1-R1",
         "Los números entre corchetes remiten a la lista de fuentes: métodos econométricos (F), datos (A, B y H) y estudios con los que se compara cada resultado (E y G); «—», sin estudio con magnitud comparable. "
         "Territorio y periodo son los de la estimación principal fijada antes de estimar; las provincias y municipios reservados para la comprobación final no entran. "
         "Otras fuentes: tipos del ITP recopilados por el estudio de las memorias del Ministerio de Hacienda; empleo por rama de Eurostat; riesgo por país de Eurostat y la OCDE."), "ficha")

orden_m = [("Inercia del propio precio, AR(4) (referencia)", "V8-OOS-c-ar4-rmse", "c3"), ("Inercia más factores comunes", "V8-OOS-c-ar_fc-rmse", "c1"),
           ("Modelo macroeconómico estructural (BVAR)", "V8-OOS-c-bvar_m2-rmse", "c1"), ("Modelo de equilibrio de largo plazo (ECM)", "V8-OOS-c-ecm_v1-rmse", "c2")]
rm = barras([(et, c(k), cl) for et, k, cl in orden_m], 2.9, fmt=lambda v: n(v, 2), marca=c("V8-OOS-c-ar4-rmse"), marca_txt="Referencia")
VMAX = max(int(c(f"V8-VOTOS-{mk_}-{p_}")) for mk_ in ("c", "a") for p_, _, _ in CICLOS)
FJ = json.loads((EST / "f_conjunto" / "resultado.json").read_text(encoding="utf-8"))["p_ajustado"]["valores"]
pagina("", "Anexo técnico · Lo que mide la econometría",
       "Ningún modelo predice el precio nacional trimestral mejor que su propia inercia; por eso el informe no publica una «cifra de sobrevaloración» ni nombra un factor dominante",
       f'<div class="ex wide"><h4>Error medio al predecir el precio real fuera de la muestra (puntos porcentuales por trimestre; menor es mejor)</h4>{rm}</div>'
       + ancho("", [f"<b>Sin equilibrio estable.</b> Ninguna de las {len(FJ)} especificaciones encuentra una relación de largo plazo entre precio y fundamentos (la más cercana, p = {n(min(FJ.values()), 3)}). Sin ella, un «% de sobrevaloración» dependería del modelo elegido.",
                    f"<b>El modelo más sencillo predice mejor.</b> El modelo de equilibrio duplica el error de la inercia ({n(c('V8-OOS-c-ecm_v1-rmse'), 2)} frente a {n(c('V8-OOS-c-ar4-rmse'), 2)}); la diferencia es significativa (p = {n(c('V8-OOS-c-ecm_v1-pholm'), 3)}, corregido por comparaciones múltiples).",
                    f"<b>Sin factor dominante.</b> En ninguna de las cinco etapas desde 1995, ni en compra ni en alquiler, coinciden tres de cuatro métodos en el factor principal (como mucho, {VMAX} de 4). En el modelo macroeconómico (SVAR con restricciones de signo), la probabilidad de que crédito y tipos sea el mayor factor desde 2022 es solo del {n(c('V8-PFSTAR-c-P5'))} %, y quedan {n(c('V8-QNA-pp-c-P5'), 1)} puntos log sin atribuir de media (mediana {n(c('V8-QNA-pp-c-P5-med'), 1)}). Es otro método que la contabilidad con la literatura y no se suma a ella."]).split("</div>", 1)[1],
       F(["repo", "docfinal", "bde_si"], "V8-OOS-c-*, V8-VOTOS-*, V8-QNA-pp-c-P5, V8-QNA-pp-c-P5-med, V8-PFSTAR-c-P5, V18-F1-R1, K1-RATIO-PROV_PRECIO_ANUAL",
         "Validación temporal en bloques con la misma muestra para todos los modelos; contraste de Diebold-Mariano frente a la referencia y corrección de Holm. "
         f"A corto plazo, la elasticidad del precio a la renta es {n(c('V18-F1-R1'), 2)} ({n(c('V18-F1-R1', 'min'), 2)} a {n(c('V18-F1-R1', 'max'), 2)}). "
         f"Los datos de precio llegan al segundo trimestre de 2026; la comprobación final reservada ya no se puede hacer, así que ningún diseño puede ya considerarse causal con estos datos."))

FUN = [("diseños causales planificados antes de ver los datos", len(DIS), ""),
       ("con datos suficientes para estimarse", len(DIS) - CUENTA["NO ESTIMABLE"], ""),
       ("con una señal sugestiva (topes al alquiler)", CUENTA["SUGESTIVO"] + CUENTA["IDENTIFICADO"], ""),
       ("identifican un efecto causal", CUENTA["IDENTIFICADO"], "")]
def embudo(pasos):
    return '<div class="emb">' + '<span class="ar">→</span>'.join(f'<div><b>{v}</b><span>{e(t)}</span></div>' for t, v, _ in pasos) + "</div>"


fun = embudo(FUN)
fun2 = embudo([("coeficientes de los modelos de ciclo, 1995-2026", int(c("V8-M0-coef")), ""), ("evaluables con la regla fijada para comparar periodos", int(c("V8-M0-evaluables")), ""), ("cumplen signo, significación y estabilidad (ninguno tras corregir comparaciones múltiples)", int(c("V8-M0-cumplen")), "")])
reg = [("h", "Se da como hecho", "Sale de estadística oficial publicada (y, si hay dos fuentes, coinciden) o es una cota con los supuestos a la vista.", f"Ej.: {mil(TER_2125)} viviendas terminadas al año frente a {mil(HOG_ANUAL)} hogares nuevos (medias 2021-2025)."),
       ("c", "Se da como estimación con supuestos", "Depende de supuestos de la literatura o del sector, que se dicen en el pie de la página.", f"Ej.: el año en que se cierra la brecha si la producción se triplica de forma gradual (hacia {int(c('V19-P1-CIERRE-X3-RAMPA'))})."),
       ("d", "Se descarta y se dice por qué", "No supera las pruebas o faltan datos; nunca se presenta como causa.", "Ej.: el efecto de la inmigración sobre el precio por provincia: el diseño no tiene potencia.")]
rg = "".join(f'<div class="rgx {k}"><h3>{e(t)}</h3><p>{e(r)}</p><small>{e(x)}</small></div>' for k, t, r, x in reg)
pagina("", "Anexo técnico · Lo que mide la econometría",
       "El informe solo da como hecho lo que sale de estadística oficial o es una cota con los supuestos a la vista; lo demás lleva su etiqueta o se descarta con su motivo",
       f'<h4>Cuántos resultados sobreviven a las pruebas fijadas de antemano</h4>{fun}{fun2}<h4 style="margin-top:18px">Cómo entra cada cifra en el informe</h4><div class="rgs">{rg}</div>',
       F(["repo", "docfinal"], "V8-M0-coef, V8-M0-evaluables, V8-M0-cumplen, V19-P1-CIERRE-X3",
         "Reglas, fijadas antes de estimar: diseño y pruebas escritos antes de ver los datos; once provincias y el último año se reservaron para una evaluación única, ya cerrada; estimadores probados antes por simulación; "
         "corrección por comparaciones múltiples (Holm o Benjamini-Yekutieli); réplica independiente de cada resultado; sin lenguaje causal por debajo de un efecto identificado."), "metodo-econ")

conf = [(f"Se terminan {mil(TER_2125)} viviendas al año frente a {mil(HOG_ANUAL)} hogares nuevos (medias 2021-2025)", "Alta", "a", "Estadística oficial (INE y Ministerio), misma ventana.", "Una revisión de la Estadística Continua de Población o de los certificados de fin de obra"),
        (f"El crédito para vivienda es el {n(c('V17-B5-CREDITO-PIB'))} % del PIB, frente al máximo del {n(c('V19-P7-CREDITO-PIB-PICO'))} % en 2010: no hay un auge del crédito", "Alta", "a", "Banco de España y BCE.", "Un repunte sostenido del crédito y de los préstamos con LTV alto"),
        (f"Las seis mayores áreas urbanas reciben el {n(c('V19-P5-CUOTA-POB-6AREAS'))} % del aumento de población 2015-2025 ({n(c('V19-P5-CUOTA-POB-6AREAS-2020-2025'))} % en 2020-2025)", "Alta", "a", "Padrón municipal.", "Un cambio en el reparto territorial de la migración"),
        (f"Entre el {n(c('V17-D3-VARIANZA-COMUN-VALOR-TASADO'))} % y el {n(c('V17-D3-VARIANZA-COMUN-IPV-CCAA'))} % de la variación del precio es común a todo el país", "Media-alta", "m", "Descomposición con intervalo; el reparto exacto depende del método.", "Series locales más largas o con otro método"),
        (f"El planeamiento prevé menos de una vivienda por hogar nuevo en Palma, Barcelona y Valencia, y justo una en Madrid ({n(SIU['MADRID'], 2)})", "Media", "m", "Planeamiento oficial (SIU), con cobertura parcial.", "Localización de los sectores y su ejecución real"),
        (f"Solo en {int(N_BANDA['alto'])} de {N_PROV} provincias el precio de la vivienda reciente supera 1,25 veces el coste de reposición", "Media", "m", f"Coste de construir calibrado, no observado: de {int(c('V19-P11-BANDA-ALTO-SENS', 'min'))} a {int(c('V19-P11-BANDA-ALTO-SENS', 'max'))} provincias según el coste y el suelo.", "Precios de obra nueva por municipio y costes auditados"),
        (f"Triplicando la producción de forma gradual, la brecha está cerrada a 1 de enero de {int(c('V19-P1-CIERRE-X3-RAMPA'))} con los supuestos centrales", "Baja", "b", f"Calendario contable: no lo está en 2041 en el {n(NOC)} % de las combinaciones (sin ponderar); las {RMP41} de titular, en el {n(TNC)} %.", "Migración, reposición y formación de hogares distintas de las del INE"),
        (f"Efecto de construir o de cada medida en España: {CUENTA['IDENTIFICADO']} de {len(DIS)} diseños lo identifican", "No medido", "n", "Ningún diseño supera las pruebas.", "Un diseño con variación exógena, planificado antes de ver los datos")]
BOL = {"a": 4, "m": 3, "b": 1, "n": 0}
BOLM = {"Media": 2}
def bolas(cn, k):
    v = BOLM.get(cn, BOL[k])
    return '<span class="hbs">' + '<i class="on"></i>' * v + '<i></i>' * (4 - v) + f'</span>{e(cn)}'
tb = "".join(f'<tr><td>{e(a_)}</td><td>{bolas(c_, k_)}</td><td>{e(s_)}</td><td>{e(d_)}</td></tr>' for a_, c_, k_, s_, d_ in conf)
pagina("", "Confianza y límites",
       "Lo seguro es la falta de viviendas y dónde se concentra; lo incierto, cuándo se cierra la brecha y qué efecto tiene cada medida",
       f'<table class="stack conf"><thead><tr><th>Afirmación</th><th>Confianza</th><th>Base</th><th>Qué la cambiaría</th></tr></thead><tbody>{tb}</tbody></table>',
       F(["repo", "docfinal"], "V17-D3-PROD-ACTUAL, V19-P8-HOGARES-CAMBIO-2021-2026, V17-B5-CREDITO-PIB, V19-P7-CREDITO-PIB-PICO, V19-P5-CUOTA-*, V17-D3-VARIANZA-COMUN-*, V19-P5-SIU-PENDIENTES-6AREAS, V19-P1-Q-*, V19-P1-CIERRE-X3*",
         "Alta: estadística oficial directa. Media: estimación robusta con supuestos explícitos. Baja: calendario contable sensible a los supuestos. No medido: ningún diseño supera las pruebas. "
         "Todas las provincias entran en las cuentas provinciales y de áreas."),
       "confianza")

SIN = "".join(f'<li><span class="svn">{k}</span><span class="sv">{e(v)}<small>{e(lb)}</small></span><div><a href="#{a_}"><b>{e(t)}.</b></a> {e(x)}</div></li>' for k, a_, t, v, lb, x in IDX)
pagina("", "Síntesis",
       "En síntesis: España tiene un problema de cantidades y de lugar, no una burbuja de crédito; cerrarlo exige un esfuerzo temporal de más de una década, no un flujo constante",
       f'<ol class="sint">{SIN}</ol>'
       '<div class="rgs rgsm" style="margin-top:8px">'
       f'<div class="rgx"><h3>Implicaciones, condicionadas a los datos</h3><p>Sobre 1,25 veces el coste ({n(ATRASO_BANDA["alto"])} % del atraso): suelo, licencias y densidad. Entre 0,75 y 1,25 ({n(ATRASO_BANDA["medio"])} %): abaratar el coste y la financiación del promotor. Bajo 0,75 ({n(ATRASO_BANDA["bajo"])} %): rehabilitación, protegida y vacías. En todas partes: mantener la protegida en el régimen. Sin respaldo como vía principal: ayudas generales a la demanda.</p></div>'
       f'<div class="rgx c"><h3>¿Es sostenible? No como flujo constante</h3><p>{RMP41} al año desde 2031 y después {mil(POST)}-{mil(POST_HI)} obligan a reducir el sector entre un tercio y más de la mitad. Lo suavizan: empezar ya, movilizar las vacías donde hay presión (cierre en {int(c("V19-P1-CIERRE-X3-RAMPA-VACIAS-10A"))}, no {int(c("V19-P1-CIERRE-X3-RAMPA"))}), mantener la protegida en el régimen y pasar lo que sobre a reponer y rehabilitar.</p></div>'
       '<div class="rgx d"><h3>Qué falta saber</h3><p>No hay datos públicos para medir en España el efecto de topes, ayudas o recargos a las vacías. Recomendación: publicar quién paga recargos, quién recibe ayudas y quién accede a vivienda protegida, para evaluarlos.</p></div></div>',
       F(["repo", "docfinal"], "V19-P1-PROD-CIERRE-2041*, V19-P1-CIERRE-X3-RAMPA*, CC-C2-*, V19-P1-HOGARES-2036-2040, B1-H3, V19-P10-REPOSICION-POTENCIAL", nota="Resumen de las seis secciones; cada línea enlaza con su página. Recomendaciones sobre instrumentos, condicionadas a los datos; no sobre partidos ni personas."), "sintesis")

grupos = []
for gtit, items in REFS:
    li = "".join(f'<li id="r{NUM[k]}" value="{NUM[k]}">{e(t)}' + (f' <a href="{e(u)}">{e(u)}</a>' if u else "") + '</li>' for k, t, u in items)
    grupos.append(f"<h3>{e(gtit)}</h3><ol>{li}</ol>")
mitad = 1
pagina("", "Fuentes", "Fuentes numeradas, ordenadas por autoridad",
       f'<div class="refs">{"".join(grupos[:mitad])}</div>',
       "Cada número entre corchetes enlaza aquí. Referencias académicas: DOI comprobado en Crossref (salvo las marcadas) y cuartil de Scimago (o SJR 2025 rotulado).", "fuentes")
pagina("", "Fuentes", "Fuentes (continuación)",
       f'<div class="refs rc">{"".join(grupos[mitad:5])}</div>',
       "Cada número entre corchetes enlaza aquí.")
pagina("", "Fuentes", "Fuentes (continuación): métodos, documentos de trabajo y este estudio",
       f'<div class="refs">{"".join(grupos[5:])}</div>',
       "Autor: Borja Romero, economista (firma individual, independiente). Versión preliminar de diciembre de 2026.",
       "metodo")

nav = [("resumen", "Resumen e índice"), ("entrar", "1 Acceso"), ("porque", "2 Causa"), ("donde", "3 Territorio"), ("debate", "4 Debate"),
       ("funciona", "5 Solución"), ("cuando", "6 Horizonte"), ("contraste", "Instituciones"), ("econometria", "Econometría"), ("confianza", "Confianza"), ("sintesis", "Síntesis"), ("fuentes", "Fuentes")]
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
.pg h2{font-size:clamp(21px,2.3vw,27px);line-height:1.22;margin:0 0 20px;color:var(--nv);font-weight:600;text-wrap:pretty;max-width:none}
.pg h4{margin:0 0 10px;font-size:14px;font-weight:600;color:var(--mut)}
.pf{margin-top:22px;border-top:1px solid var(--ln);padding-top:10px;font-size:12.5px;color:var(--mut);line-height:1.45}
.pf b{font-weight:600}.pf a{color:var(--nv);text-decoration:none}.pf a:hover{text-decoration:underline}
.two{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(0,1fr);gap:clamp(20px,3vw,44px);align-items:start}
.ex.wide .fig,.ex.wide .cols{width:100%}.kt{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:18px 28px;margin-top:18px;border-top:2px solid var(--nv);padding-top:12px}
.kt>div{display:grid;grid-template-columns:2em minmax(0,1fr);gap:10px;align-items:start}.kt p{margin:0;font-size:15px;line-height:1.45}
.ktn{display:inline-grid;place-items:center;width:1.7em;height:1.7em;border-radius:50%;background:var(--nv);color:#fff;font-size:14px;font-weight:600}
.fun{display:grid;gap:8px}.fu{display:grid;grid-template-columns:minmax(0,22em) minmax(0,1fr);gap:14px;align-items:center;font-size:14.5px}
.fb{display:flex;align-items:center;gap:10px;height:30px}.fb i{display:block;height:100%;flex:none}.fb b{font-size:20px;font-weight:600;color:var(--nv)}
.fb .f0{background:var(--g2)}.fb .f1{background:#3E6A9E}.fb .f2{background:var(--cyan)}.fb .f3{background:var(--nv)}.fsep{height:10px}
.rgs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:22px}.rgx{border-top:3px solid var(--nv);padding:10px 2px 0}
.rgsm .rgx p{font-size:13px;margin:0}.rgsm .rgx h3{font-size:15px;margin-bottom:4px}.rgx.c{border-color:var(--cyan)}.rgx.d{border-color:#C8553D}.rgx h3{margin:0 0 6px;font-size:16px;color:var(--nv)}.rgx p{margin:0 0 8px;font-size:14px}.rgx small{font-size:13px;color:var(--mut)}
.sem{display:inline-block;padding:2px 10px;border-radius:12px;font-weight:600;font-size:12.5px;white-space:nowrap;color:#fff}
.sem.a{background:#2E7D4F}.sem.m{background:#B7791F}.sem.b{background:#C8553D}.sem.n{background:var(--g1)}
table.conf td:first-child{font-weight:600;color:var(--nv)}
@media(max-width:900px){.fu,.rgs{grid-template-columns:minmax(0,1fr)}}
.s100{display:flex;gap:3px;margin:30px 0 14px;height:110px}.sgx{display:flex;align-items:center;justify-content:center;min-width:0}.sgx span{font-size:46px;font-weight:600}
.sgx.w1{background:var(--nv)}.sgx.w1 span{color:#fff}.sgx.w2{background:#6FA8DC}.sgx.w2 span{font-size:24px;color:#0A2240}.sgx.w3{background:var(--g2)}.sgx.w3 span{color:#0A2240}
.s100l{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px 24px;font-size:15px}.s100l i{display:inline-block;width:14px;height:14px;margin-right:6px;vertical-align:-2px}.s100l b{font-weight:600}
.s100l i.w1{background:var(--nv)}.s100l i.w2{background:#6FA8DC}.s100l i.w3{background:var(--g2)}
.bigb{display:flex;gap:3px;height:96px;margin:10px 0 8px}.bgs{display:flex;flex-direction:column;justify-content:center;padding:0 10px;min-width:0}
.bgs b{font-size:34px;font-weight:600;line-height:1}.bgs span{font-size:13px;line-height:1.25;margin-top:4px}.bgs.c1{background:var(--nv);color:#fff}.bgs.c3{background:var(--cyan);color:#fff}.bgs.c2{background:var(--g2);color:#0A2240}
.cmpx{font-size:14px;color:var(--mut);margin:6px 0 0}.sg{display:flex;flex-direction:column;min-width:0}.sg b{font-size:44px;font-weight:600;line-height:1;color:var(--nv)}
.sg i{display:block;height:64px;margin:8px 0}.sg.w1 i{background:var(--nv)}.sg.w2 i{background:#6FA8DC}.sg.w3 i{background:var(--g2)}.sg span{font-size:14px;line-height:1.3;color:var(--ink);padding-right:8px}
.sg.w2 span,.sg.w2 b{white-space:nowrap}.sg.w2{position:relative}.sg.w2 span{position:absolute;top:122px;left:0;width:14em;white-space:normal}.sg.w2 b{font-size:28px;padding-top:16px}
.dmb{font-size:13px}.dmb h4{margin:0 0 8px}.dmr>span:first-child{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.dmr{display:grid;grid-template-columns:13em minmax(0,1fr) 7em;gap:8px;align-items:center;height:19px}
.dmr b{text-align:right;font-weight:600;white-space:nowrap}.dmt{position:relative;height:100%}.dmt i{position:absolute;top:50%}
.dmt .ln{height:2px;background:var(--g2);margin-top:-1px}.dmt .pa,.dmt .pb{width:11px;height:11px;margin:-5.5px 0 0 -5.5px;border-radius:50%}
.dmt .pa{background:var(--pg);border:2px solid var(--g1)}.dmt .pb{background:var(--nv)}.dmr.es{font-weight:600}.dmr.es .pb{background:var(--cyan)}.dmr.es .ln{background:var(--cyan)}
.dmr.men{color:var(--mut)}.dmr.men .pb{background:var(--g2)}.dmr.ax{height:16px}.dmr.ax em{white-space:nowrap;position:absolute;transform:translateX(-50%);font-style:normal;font-size:11px;color:var(--mut)}
.dmn{font-size:12px;color:var(--mut);margin:6px 0 0}table.med td:nth-child(3){color:var(--nv)}a.cit{color:var(--cyan);text-decoration:none;font-size:.9em;white-space:nowrap}
.g2b{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:34px}.g2b h4{margin:0 0 10px}td.fe{white-space:nowrap}.pgr{color:var(--mut);white-space:nowrap}table.qa td:first-child{width:20%}.qa td{padding-top:3px!important;padding-bottom:3px!important;line-height:1.35}table.qa td:nth-child(3){width:7%;color:var(--mut)}table.qa td:nth-child(4){width:7%}table.cor td:first-child{width:24%}.cor small{font-size:10.5px;color:#5a6470}table.cor td:nth-child(2){width:17%}table.cor td:nth-child(3){width:15%}table.frn td:first-child{width:17%}table.frn td:nth-child(3){width:24%}table.bjr td:first-child{width:22%}table.bjr td:nth-child(3){width:38%}table.ciu td,table.ciu th{text-align:right}table.ciu td:first-child,table.ciu th:first-child{text-align:left}
.bal h4{margin:0 0 8px}.balr{margin-bottom:10px}.balt{display:block;font-size:14px;margin-bottom:4px}.balt b{font-size:17px;font-weight:600;margin-right:4px}.balb{position:relative;display:flex;align-items:center;height:28px}.balb i{display:block;height:100%;flex:none}.balb i.en{background:var(--navy)}.balb i.sa{background:#C8553D}.balb b{font-size:18px;font-weight:600;white-space:nowrap}.balb em{position:absolute;top:50%;height:0;border-top:2px solid var(--ink);margin-top:-1px}.balb em::before,.balb em::after{content:'';position:absolute;top:-7px;height:12px;border-left:2px solid var(--ink)}.balb em::before{left:0}.balb em::after{right:0}.baln{font-size:14.5px;margin:4px 0 0;border-left:4px solid #C8553D;padding-left:10px}
table.fr .un{display:block;font-size:11px;color:var(--mut);line-height:1.2}
table.fich{font-size:11px;line-height:1.25}table.fich th{font-size:11px;padding:3px 6px!important}table.fich td{padding:2px 6px!important;vertical-align:top}table.fich td:first-child{width:13%}table.fich td:first-child .cs{display:inline-block;margin-top:2px;font-size:10px;padding:0 4px}table.fich td:nth-child(2){width:33%}table.fich td:nth-child(3){width:33%}table.fich td:nth-child(4){width:9%}table.fich td:nth-child(5){width:12%}table.fich .cit{white-space:nowrap}table.fich .fl{display:block;font-size:9.5px;color:var(--mut);text-transform:uppercase;letter-spacing:.03em}
.facsvg{width:100%;height:auto;display:block}.facl{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:13px;margin:0 0 6px}.facl i{display:inline-block;width:12px;height:12px;margin-right:6px;vertical-align:-1px}
.kfig{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin:4px 0 22px;border-bottom:2px solid var(--nv);padding-bottom:16px}
.kfig b{display:block;font-size:30px;font-weight:600;color:var(--nv);line-height:1.1}.kfig span{font-size:13.5px;line-height:1.35;color:var(--ink)}
@media(max-width:900px){.kfig{grid-template-columns:repeat(2,minmax(0,1fr))}}
.cols .gl{position:absolute;left:0;right:0;border-top:1px solid var(--ln);z-index:0}.cols .gl span{position:absolute;left:-4.6em;top:-.7em;font-size:11.5px;color:var(--mut);width:4.2em;text-align:right}
.cols{margin-left:4.8em;width:calc(100% - 4.8em)!important;box-sizing:border-box}.cols .vl.end{transform:translate(-100%,-120%)}.fr td,.fr th{padding-top:4px!important;padding-bottom:4px!important}.fr td.fe{white-space:nowrap;font-variant-numeric:tabular-nums}.fr td.fe small{color:var(--mut)}.cand2 td,.cand2 th{padding-top:3px!important;padding-bottom:3px!important;font-size:12.5px}.cand2 .fz{color:var(--mut)}.cand.cand2 td:last-child{width:auto;color:var(--ink)}.cand.cand2 td:first-child{width:24%}.leyc{position:absolute;right:0;top:2%;z-index:3;font-size:12.5px;color:var(--mut);display:grid;gap:8px}.leyc p{margin:0}.leyc .sw{display:inline-block;width:12px;height:12px;background:var(--nv);margin-right:6px;vertical-align:-1px}.leyc .def{border-left:3px solid var(--nv);padding:2px 0 2px 10px;display:grid}.leyc .def b{font-size:22px;color:var(--ink);line-height:1.2}.cols .vl{position:absolute;transform:translate(-50%,-120%);font-size:12.5px;font-weight:600;color:var(--nv);white-space:nowrap;z-index:2}
table.cand{width:100%;border-collapse:collapse;font-size:13.5px;margin-top:10px}table.cand th{text-align:left;font-size:12.5px;color:var(--mut);border-bottom:1px solid var(--ink);padding:4px 8px}
table.cand td{padding:5px 8px;border-bottom:1px solid var(--ln);vertical-align:top}table.cand td:first-child{width:22%;color:var(--nv)}table.cand td:last-child{width:17%;color:var(--mut)}
.pcm{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(0,1fr);gap:22px;align-items:center;flex:1 1 auto}.pcmap svg{max-height:128mm!important;width:100%}.dmw .dmb{display:flex;flex-direction:column;justify-content:space-between;height:100%;font-size:14.5px}.dmw .dmr{grid-template-columns:15em minmax(0,1fr) 8em!important;padding:3px 0}.dmw .dmt i.pa,.dmw .dmt i.pb{transform:scale(1.25)}.dmw .dmr:not(.ax) .dmt{align-self:stretch;margin:-3px 0}.dmt i.gv{top:0;bottom:0;width:0;border-left:1px solid #C9D1DB}.pcg{display:grid;gap:12px}
.pcc{border-left:8px solid var(--g2);background:var(--g3);padding:12px 14px}.pcc.hi{border-color:#2563A6}.pcc.md{border-color:#E3A189}.pcc.lo{border-color:#B5452F}
.pch{display:grid;grid-template-columns:auto minmax(0,1fr);gap:12px;align-items:center}.pch b{font-size:34px;font-weight:600;color:var(--nv);line-height:1}.pch span{font-size:13.5px;font-weight:600;color:var(--nv);line-height:1.3}
.pcc p{margin:8px 0 0;font-size:14px;line-height:1.4}
@media(max-width:900px){.pcm{grid-template-columns:minmax(0,1fr)}}
.emb{display:flex;align-items:stretch;gap:10px;margin:6px 0 14px;border-bottom:1px solid var(--ln);padding-bottom:14px}.emb>div{flex:1 1 0;min-width:0}
.emb b{display:block;font-size:46px;font-weight:600;line-height:1;color:var(--nv)}.emb>div:last-child b{color:var(--cyan)}.emb span{font-size:14px;line-height:1.3;color:var(--ink)}
.emb .ar{flex:0 0 28px;width:28px!important;min-width:0!important;max-width:28px!important;text-align:center;font-size:28px;color:var(--g2);align-self:center}
.hbs{display:block;white-space:nowrap;margin-bottom:3px}.hbs i{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:3px;background:var(--g3)}.hbs i.on{background:var(--nv)}table.conf td:nth-child(2){min-width:7.5em;font-size:12.5px}
.sint{margin:0;padding:0;list-style:none;display:grid;gap:0;font-size:12.5px;line-height:1.25;flex:1 1 auto;align-content:space-between}.sint li{display:grid;grid-template-columns:1.6em 15em minmax(0,1fr);gap:16px;align-items:start;border-bottom:1px solid var(--ln);padding:3px 0}.svn{font-weight:600;color:var(--cyan);font-size:16px}.sint .sv{font-weight:600;color:var(--nv);font-size:19px;line-height:1;white-space:nowrap}.sint a{color:var(--nv);text-decoration:none}.sint .sv small{display:block;font-size:12px;font-weight:400;color:var(--mut);white-space:normal;line-height:1.3;margin-top:4px}.emb .ar{display:none!important}.emb>div{border-left:3px solid var(--ln);padding-left:12px}.emb>div:first-child{border-left-color:var(--nv)}
.ne{margin-top:14px}.ne h4{margin:0 0 8px}.neg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px 22px}.neg div{font-size:13px;line-height:1.35;border-left:3px solid var(--g2);padding-left:8px}
.neg b{display:block;font-weight:600;color:var(--nv)}.neg span{color:var(--mut)}
@media(max-width:900px){.kt,.neg{grid-template-columns:minmax(0,1fr)}}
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
.bleg{position:absolute;left:1%;top:3%;z-index:3;font-size:12.5px;font-weight:600;color:var(--ink)}.bleg i{display:inline-block;width:12px;height:12px;background:var(--nv);margin-right:6px;vertical-align:-1px}.cols .vl{transform:translate(-50%,-3px);background:var(--pg);padding:0 4px;line-height:1.2}
.defc{position:absolute;right:0;top:3%;width:41%;z-index:3;background:var(--pg);border-left:4px solid var(--cyan);padding:4px 8px;font-size:12px;line-height:1.35;color:var(--mut)}.defc b{color:var(--ink);font-size:13px}
.hlab{position:absolute;right:0;margin-bottom:6px;font-size:12px;line-height:1.3;color:var(--mut);z-index:3}.hlab b{color:var(--ink);background:#fff;padding:0 3px}.hlab b.cy{color:var(--cyan)}.hlab.bajo{transform:translateY(100%);margin-bottom:-4px}.hueco{position:absolute;right:0;z-index:2;border:1.5px solid var(--cyan);border-bottom:0;display:flex}.hueco>svg{position:absolute;inset:0;width:100%;height:100%}.hueco{display:flex;align-items:center;justify-content:center}.hueco span{position:absolute;right:calc(100% + 6px);white-space:nowrap;font-size:12px;line-height:1.3;text-align:right;color:var(--mut)}.hueco span b{color:var(--ink)}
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
.lead{font-size:17px;line-height:1.5;max-width:80ch;margin:0 0 14px}.anade{font-size:14px;line-height:1.5;max-width:110ch;border-left:3px solid #7FC6EE;padding-left:10px}
.full{flex:1;display:flex;flex-direction:column;justify-content:center}
.row3{list-style:none;margin:12px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.row3 li{border-top:3px solid var(--cyan);padding-top:8px;font-size:14.5px;line-height:1.4}
.maps2{display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:start}.maps3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;align-items:start}.maps3 .mapa{display:flex;flex-direction:column-reverse}.maps3 .mapa .mley{margin:0 0 4px}
.mapa{margin:0}.mapa svg{width:100%;height:auto;display:block;max-height:118mm}.mapa svg path:hover{stroke:var(--navy);stroke-width:1.2}
.mley{font-size:11px;color:var(--mut);line-height:1.35;margin-top:4px;display:flex;flex-wrap:wrap;gap:2px 12px}
.mley b{display:block;width:100%;color:var(--nv);font-size:12px;margin-bottom:2px;font-weight:600}
.mley span{display:inline-flex;align-items:center;gap:4px}.mley i{display:inline-block;width:12px;height:12px;border-radius:2px;flex:none}
.mley i.rs{background:repeating-linear-gradient(45deg,#C9CED5 0 3px,#fff 3px 5px)}
.mrot{font:600 10px "IBM Plex Sans",system-ui,sans-serif;fill:#0A2240;text-anchor:middle}.mrot.mh{fill:#fff;stroke:#fff;stroke-width:3.5px;stroke-linejoin:round}
.mley svg.rs,.mapa .mley svg.rs{display:inline-block;width:14px!important;height:14px!important;max-width:14px;vertical-align:-2px;margin-right:6px;flex:none;position:static}
.lg1{justify-content:center;margin-top:6px}
.ep{width:100%;border-collapse:collapse;font-size:15px}.ep th,.ep td{padding:9px 10px;border-bottom:1px solid var(--ln);text-align:left;vertical-align:middle}
.ep thead th{font-size:16px;color:var(--nv)}.ep thead small,.ep tbody th small{display:block;font-weight:400;color:var(--mut);font-size:12.5px}
.ep tbody th{font-weight:500;width:30%}.ep td i{display:block;height:14px;background:var(--nv);margin-bottom:4px}.ep td i.neg{background:#B4462E}.ep td b{font-size:17px}
.waf{display:grid;grid-template-columns:repeat(20,minmax(0,1fr));gap:4px;max-width:560px}.waf i{aspect-ratio:1;border-radius:2px}
.w1{background:var(--nv)}.w2{background:#6FA9D6}.w3{background:#A9B3BF}
.wl{display:grid;gap:8px;margin-top:14px;font-size:15px}.wl span{display:flex;gap:8px;align-items:baseline}.wl i{width:14px;height:14px;border-radius:2px;display:inline-block;flex:none}.wl b{font-size:20px;min-width:1.6em}
.cap2{display:grid;gap:5px;font-size:13px}.c2l{display:flex;gap:16px;color:var(--mut);margin-bottom:4px}.c2l i{display:inline-block;width:12px;height:12px;margin-right:5px;vertical-align:-1px}
.c2r b small{font-weight:400;color:var(--mut);font-size:.9em}.c2r{display:grid;grid-template-columns:12em minmax(0,1fr) 6.2em;gap:8px;align-items:center}.c2r.es{font-weight:600}.c2t{display:grid;gap:2px}.c2t i{display:block;height:7px}
.cap2 i.a{background:#A9B3BF}.cap2 i.b{background:var(--nv)}.c2r.es i.b{background:var(--cyan)}.c2r b{text-align:right}
.lps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;flex:1;align-content:center}.lp{border-top:4px solid var(--cyan);background:var(--g3);padding:16px 18px}
.lpn{font-size:34px;font-weight:600;color:var(--cyan);line-height:1}.lp h3{font-size:19px;margin:6px 0 8px;color:var(--nv)}.lp p{font-size:15px;line-height:1.45;margin:0 0 10px}.lp .lpx{color:var(--mut);font-size:14px}
.glos{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:30px}.glos dl{margin:0;display:grid;gap:12px}.glos dt{font-weight:600;color:var(--nv);font-size:16px}.glos dd{margin:2px 0 0;font-size:15px}
.esc2 h3{margin:0 0 8px;font-size:16px;color:var(--nv)}.esc2 ul{margin:0 0 12px;padding-left:18px;font-size:15px}.esc2 li{margin-bottom:6px}.esc2 p{font-size:14px;color:var(--mut)}
@media(max-width:900px){.maps2,.maps3,.row3,.lps,.glos{grid-template-columns:minmax(0,1fr)}.c2r{grid-template-columns:8em minmax(0,1fr) 3em}}
.ixs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;flex:1;align-content:center}
.ix{display:grid;grid-template-columns:2.2em minmax(0,1fr);gap:4px 10px;border:1px solid var(--ln);border-top:4px solid var(--cyan);padding:12px 14px;text-decoration:none;color:inherit;position:relative}
.ixn{font-size:30px;font-weight:600;color:var(--cyan);line-height:1}.ix h3{margin:0 0 6px;font-size:16px;color:var(--nv);line-height:1.25}
.ix .big{font-size:28px;font-weight:600;margin:0;line-height:1.1}.ix .bl2{font-size:13px;color:var(--mut);margin:2px 0 6px}.ix .bx{font-size:13.5px;margin:0}
.ixp{position:absolute;right:12px;top:10px;font-size:12px;color:var(--mut)}.ix h3{padding-right:3.6em}.ix:hover{border-color:var(--cyan)}
@media(max-width:900px){.ixs{grid-template-columns:minmax(0,1fr)}}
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
@media print{.solo-web{display:none!important}:root{color-scheme:light}body{background:#fff;font-size:15px;-webkit-print-color-adjust:exact;print-color-adjust:exact}nav.toc{display:none}main{padding:0}
.cover{height:210mm;padding:28mm 18mm 0;break-after:page}.cover h1{font-size:44px}.cover p{font-size:16px}.cover p.lead{font-size:20px}.cover p.anade{font-size:13.5px;line-height:1.45;max-width:120ch}.kpis b{font-size:42px!important}.kpis span{font-size:15px}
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
.cl h3{font-size:13.5px;margin:4px 0 1px}.cl p{font-size:11.5px;line-height:1.35}.cl p:last-child{font-size:11.5px}.cl .bn{font-size:20px}.cl .bnl{font-size:10.5px;margin-bottom:3px}.cls{gap:7px}.cl{padding:6px 10px}.vd{font-size:11px;padding:1px 6px}.refs{font-size:10px;line-height:1.3}.refs li{margin-bottom:1px}.refs.rc{font-size:9.6px!important;line-height:1.22!important}.refs.rc li{margin-bottom:0}.refs h3{margin:4px 0 2px}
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
.pg>.two.w{flex:1;align-items:center}.ixs{grid-template-columns:repeat(3,minmax(0,1fr))!important}
.ix{padding:9px 12px}.ix h3{font-size:14.5px;margin-bottom:4px}.ix .big{font-size:24px}.ix .bl2{font-size:12px;margin:1px 0 4px}.ix .bx{font-size:12.5px;line-height:1.35}.ixs{gap:10px}
.hu b{font-size:40px!important}.hu{padding:12px 16px!important}.hux{font-size:15px;margin-top:12px}
.cls{gap:5px}.cl p{font-size:11px;line-height:1.3}
.maps2{grid-template-columns:1fr 1fr!important}.maps3{grid-template-columns:1fr 1fr 1fr!important}.row3{grid-template-columns:repeat(3,minmax(0,1fr))!important}.lps{grid-template-columns:repeat(3,minmax(0,1fr))!important}.glos{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)!important}.c2r{grid-template-columns:11em minmax(0,1fr) 6.4em!important}.c2r b{white-space:nowrap}.cap2 h4{margin:0 0 4px}.cap2{font-size:11px;gap:1px}.pcm{grid-template-columns:minmax(0,1.15fr) minmax(0,1fr)!important}.pg>.pf{margin-top:auto}.pg>.ex.wide{flex:1 1 auto;display:flex;flex-direction:column;min-height:0}
.ex.wide>.fig{flex:1 1 auto;min-height:220px!important}.ex.wide>.cols{flex:1 1 auto;height:auto!important;min-height:220px}
.ex.wide>.s100{height:auto;flex:1 1 auto;max-height:290px}.ex.wide>.bigb{height:auto;flex:0 0 74px}.ex.wide .bars{flex:1 1 auto;display:flex;flex-direction:column;justify-content:space-around}
.ep td,.ep th{padding-top:14px!important;padding-bottom:14px!important}.ep{font-size:15.5px}.kt{margin-bottom:6px}.mapa svg{max-height:90mm!important}.cols{height:290px!important}table.med{font-size:13.5px}table.med td{padding-top:10px!important;padding-bottom:10px!important}.pg .note{font-size:11px;line-height:1.35}.kfig{grid-template-columns:repeat(4,minmax(0,1fr))!important}.dmr{grid-template-columns:13em minmax(0,1fr) 7em!important}.fu{grid-template-columns:minmax(0,22em) minmax(0,1fr)!important}.rgs{grid-template-columns:repeat(3,minmax(0,1fr))!important}.kt{grid-template-columns:repeat(var(--n),minmax(0,1fr))!important}.neg{grid-template-columns:repeat(3,minmax(0,1fr))!important}.neg div{font-size:10.5px}.kt p{font-size:13.5px}.c2t i{height:5px}.c2l{font-size:11px}.pcm .pcmap svg{max-height:132mm!important}table.inst{font-size:14px}table.inst td{padding-top:8px!important;padding-bottom:8px!important}table.fr td{padding-top:8px!important;padding-bottom:8px!important}table.conf{font-size:13.5px}table.conf td{padding-top:8px!important;padding-bottom:8px!important}}
.bcomp .bars{gap:5px!important;display:grid!important}.bcomp .bt{height:22px!important}.bcomp .bl,.bcomp .bt b{font-size:13px!important}.bcomp .br{grid-template-columns:minmax(0,20em) minmax(0,1fr)!important}.bcomp .mk{left:calc(20em + 12px)!important;width:calc(100% - 20em - 12px)!important}.g2b .br{grid-template-columns:minmax(0,14em) minmax(0,1fr)!important}.g2b .bt{height:36px!important}.g2b .bars{gap:16px!important}table.med.qa,table.med.cor,table.med.ciu,table.med.frn,table.med.bjr{font-size:12.5px}table.med.qa td,table.med.qa th,table.med.cor td,table.med.ciu td,table.med.frn td,table.med.bjr td{padding-top:5px!important;padding-bottom:5px!important}.refs{line-height:1.22!important}.fac .bt{height:38px!important}.fac .bars{gap:18px!important}.fac .bl,.fac .bt b{font-size:15px!important}.fac .br{grid-template-columns:minmax(0,26em) minmax(0,1fr)!important}table.inst{font-size:12.5px!important}table.stack.inst td{padding-top:4px!important;padding-bottom:4px!important}table.fr td{padding-top:5px!important;padding-bottom:5px!important}table.fr .un{display:block;font-size:10px;color:var(--mut);line-height:1.2;margin-top:2px}table.med.frn td{padding-top:3px!important;padding-bottom:3px!important}table.inst.ot{font-size:11.2px!important;line-height:1.25}table.stack.inst.ot td{padding-top:2px!important;padding-bottom:2px!important}table.frn td:nth-child(3){width:27%}
"""

JS = """<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>"""

JS_LINEAS = """<script>{
const G=__DATOS__;
const f=v=>{const a=Math.abs(v).toFixed(0).replace(/\\B(?=(\\d{3})+(?!\\d))/g,'.');return (v<0?'−':'')+a};
for(const [id,D] of Object.entries(G)){const s=document.getElementById(id);if(!s)continue;
const draw=()=>{const W=s.clientWidth,H=s.clientHeight;if(!W)return;const narrow=W<520;
const m={l:narrow?44:54,r:narrow?12:(D.s.length>1?(D.s.every(z=>z.at)?70:150):20),t:14,b:30};   // con nombres dentro del gráfico, al final solo la cifra
const A=D.x,x0=A[0],x1=A[A.length-1];const all=D.s.flatMap(z=>z.v).filter(v=>v!==null);const st=D.y.step;
const lo=D.y.auto?Math.min(0,Math.floor(Math.min(...all)/st)*st):D.y.min,hi=D.y.auto?Math.ceil(Math.max(...all)/st)*st:D.y.max;
const X=a=>m.l+(a-x0)/(x1-x0)*(W-m.l-m.r),Y=v=>m.t+(hi-v)/(hi-lo)*(H-m.t-m.b);const suf=D.y.suf||'';
let g='';for(let v=lo;v<=hi+1e-9;v+=st){const z=(v===0&&D.zero);g+=`<line x1="${m.l}" x2="${W-m.r}" y1="${Y(v)}" y2="${Y(v)}" stroke="${z?'var(--ink)':'var(--g3)'}" stroke-width="${z?1.5:1}"/><text x="${m.l-8}" y="${Y(v)+4}" text-anchor="end" font-size="12" fill="var(--mut)">${f(v)}${suf}</text>`}
const xt=narrow?D.xt.filter((a,i)=>i%2===0||a===D.xt[D.xt.length-1]):D.xt;
for(const a of xt){g+=`<text x="${X(a)}" y="${H-8}" text-anchor="${a===xt[xt.length-1]&&a>=x1-0.5?'end':a<=x0?'start':'middle'}" font-size="12" fill="var(--mut)">${a}</text>`}
(D.marks||[]).forEach((k,i)=>{g+=`<line x1="${X(k.x)}" x2="${X(k.x)}" y1="${m.t}" y2="${H-m.b}" stroke="var(--g1)" stroke-dasharray="3 4"/><text x="${X(k.x)+5}" y="${m.t+12+i*16}" font-size="12" fill="var(--mut)">${k.t}</text>`});
let ys=[];for(const z of D.s){let p='',pen=false;z.v.forEach((v,i)=>{if(v===null){pen=false;return}p+=`${pen?'L':'M'}${X(A[i]).toFixed(1)},${Y(v).toFixed(1)}`;pen=true});
g+=`<path d="${p}" fill="none" stroke="${z.c}" stroke-width="${z.w||3}" ${z.d===1?'stroke-dasharray="7 5"':z.d===2?'stroke-dasharray="2 4"':''} stroke-linejoin="round"/>`;
if(z.at){const ai=A.indexOf(z.at[0]);if(ai>=0&&z.v[ai]!==null){const tx=X(A[ai]),ty=Y(z.v[ai])+z.at[1];g+=`<text x="${tx}" y="${ty}" text-anchor="middle" font-size="14" font-weight="600" fill="${z.c}">${z.k}</text>`}}
let li=z.v.length-1;while(li>0&&z.v[li]===null)li--;ys.push([Y(z.v[li]),z,z.v[li],X(A[li])])}
const lab=D.s.length>1;
if(!narrow&&lab){ys.sort((a,b)=>a[0]-b[0]);const hs=ys.map(r=>r[1].at?18:34),p=ys.map(r=>r[0]);for(let k=0;k<40;k++)for(let i=1;i<p.length;i++){const d=p[i-1]+hs[i-1]-p[i];if(d>0){p[i-1]-=d/2;p[i]+=d/2}}ys.forEach(([y,z,v,ex],i)=>{const yy=p[i],lx=W-m.r+14,col=z.c==='var(--g2)'?'var(--mut)':z.c;g+=`<circle cx="${ex}" cy="${y}" r="4" fill="${z.c}"/>`;if(lx-ex<=40&&(Math.abs(yy-y)>2||lx-ex>18))g+=`<line x1="${ex+6}" y1="${y}" x2="${lx-4}" y2="${yy}" stroke="${col}" stroke-width="1"/>`;g+=`<text x="${lx}" y="${yy+4.5}" font-size="13" font-weight="600" fill="${col}">${f(v)}${suf}${z.at?'':`<tspan x="${lx}" dy="15">${z.k}</tspan>`}</text>`})}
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
         f'<div><b>{RMP41}</b><span>viviendas al año desde 2031 para cerrar la brecha en 2041 ({XRMP41} veces lo actual)</span></div></div>'
         '<p>No hay un culpable único ni una solución única. Construir a precio de mercado solo es rentable donde el precio cubre el coste; donde no, pesan la vivienda pública, la rehabilitación y el parque existente.</p>',
         "INE; MIVAU; Atlas de las Áreas Urbanas"),
        ("Lo que cuesta entrar", "Tener 30 años en 2026",
         f'<div class="mk3"><div><b>{n(c("V10-ATL-A11"), 1)} %</b><span>de 30 a 34 años vive con sus padres ({n(c("V10-ATL-A10"), 1)} % en 2018)</span></div>'
         f'<div><b>{n(c("V10-ATL-A1"), 1)} %</b><span>de los inquilinos a precio de mercado gasta más del 40 % de su renta en vivienda (2025)</span></div>'
         f'<div><b>{n(c("V10-ATL-A1"), 1)} %</b><span>de los inquilinos de mercado dedica más del 40 % de su renta</span></div></div>'
         '<p>Para quien ya es propietario el esfuerzo apenas ha cambiado; el problema está en entrar y en el alquiler.</p>', "INE, ECV; MIVAU; Banco de España"),
        ("Por qué", "Se forman más de dos hogares y medio por cada vivienda que se termina",
         barra("Hogares nuevos al año", HOG_ANUAL, HOG_ANUAL, "c1", mil(HOG_ANUAL)) + barra("Viviendas terminadas al año", TER_2125, HOG_ANUAL, "c3", mil(TER_2125))
         + barra("Terminadas al año en 2005-2007", BOOM, BOOM, "c2", mil(BOOM))
         + '<p>Toda la población nueva viene de la migración, y el envejecimiento añade hogares más pequeños. Es contabilidad: ningún grupo explica por sí solo la subida.</p>',
         "INE, Estadística Continua de Población; MIVAU, fin de obra"),
        ("Dónde", "Las seis mayores áreas urbanas reciben la mitad de la población nueva",
         barra("Población nueva", c("V19-P5-CUOTA-POB-6AREAS"), 100, "c1", f'{n(c("V19-P5-CUOTA-POB-6AREAS"))} %')
         + barra("Viviendas nuevas", c("V19-P5-CUOTA-VIV-6AREAS"), 100, "c3", f'{n(c("V19-P5-CUOTA-VIV-6AREAS"))} %')
         + barra("Solares disponibles", c("V19-P5-CUOTA-SOLARES-6AREAS"), 100, "c3", f'{n(c("V19-P5-CUOTA-SOLARES-6AREAS"))} %')
         + f'<p>{SEIS_TXT}. El suelo no se ha agotado en España, pero escasea en los polos de empleo y tarda de 10 a 15 años en convertirse en viviendas.</p>',
         "MIVAU, Atlas de las Áreas Urbanas y SIU; INE; Catastro"),
        ("Lo que no es", "Los culpables únicos no resisten los datos",
         f'<ul class="mm"><li><b>Burbuja como la de 2007:</b> el crédito está en el {n(c("V17-B5-CREDITO-PIB"))} % del PIB (máximo: {n(c("V19-P7-CREDITO-PIB-PICO"))} % en 2010).</li>'
         f'<li><b>La inmigración:</b> mueve la población y los hogares, pero culpar a un grupo no tiene base.</li>'
         f'<li><b>Los pisos turísticos:</b> su aumento equivale al {n(c("V17-AUD-DP-TUR-NAC-AUMENTO-2020-2024"), 1)} % del alquiler; pesan en barrios, no en el país.</li>'
         f'<li><b>Los fondos:</b> los titulares de más de diez viviendas tienen el {n(c("V17-AUD-OT-CAT-GT-PARQUE-2026"), 1)} % del parque; en Barcelona, mucho más.</li></ul>',
         "Banco de España; INE; Catastro"),
        ("Qué funciona", "El instrumento depende de si el precio cubre el coste",
         f'<div class="mk3"><div><b>{int(N_BANDA["alto"])} de {N_PROV}</b><span>provincias donde el precio supera en más de un 25 % el coste: producir más y antes</span></div>'
         f'<div><b>{int(N_BANDA["bajo"])} de {N_PROV}</b><span>donde no lo cubre: parque existente, vivienda pública y ayudas a la renta</span></div></div>'
         '<p>Topes y ayudas no añaden viviendas; el efecto de los topes sobre la oferta de alquiler está en disputa (evidencia mixta en Cataluña). Ninguna medida tiene un efecto medido en España con un diseño que supere las pruebas.</p>',
         "MIVAU, valor tasado; Glaeser y Gyourko (2018)"),
        ("Hasta cuándo", f"Al ritmo actual la brecha crece; cerrarla en 2041 exige llegar a unas {RMP41} viviendas al año desde 2031",
         f'<div class="mk3"><div><b>{mill(c("V19-P1-BRECHA-2041-RITMO-ACTUAL"), 1)} M</b><span>viviendas sin cubrir en 2041 al ritmo actual</span></div>'
         f'<div><b>{int(c("V19-P1-CIERRE-X3-RAMPA"))}</b><span>brecha cerrada a 1 de enero si la producción se triplica de forma gradual; en el {n(NOC)} % de las combinaciones de supuestos, todavía no en 2041</span></div>'
         f'<div><b>{RMP41}</b><span>viviendas al año desde 2031 para cerrarla en 2041 ({XRMP41} veces lo actual)</span></div></div>'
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



# ---------------- preguntas y respuestas (dimensión pedida por el autor, 2026-12-06): se rellena al final, cuando existen todas las cifras y anclas
QA = [("¿Es una burbuja como la de 2007?", f"No: el crédito para vivienda pesa el {n(c('V17-B5-CREDITO-PIB'))} % del PIB (máximo: {n(c('V19-P7-CREDITO-PIB-PICO'))} %) y al menos el {n(c('V17-B5-SIN-HIPOTECA-MIN'))} % de las compras se paga sin hipoteca. Pero la valoración está tensa: {n(c('V17-B5-PRECIO-RENTA'), 1)} años de renta por vivienda.", "Alta", "ciclos"),
      ("¿Por qué está tan cara la vivienda?", f"Se forman {n(c('V19-P7-HOGARES-POR-VIVIENDA-2021-2025'), 1)} hogares por cada vivienda terminada ({mil(HOG_ANUAL)} frente a {mil(TER_2125)} al año, 2021-2025), y la demanda se concentra donde está el empleo.", "Alta*", "porque"),
      ("¿Por qué el alquiler aprieta más?", f"Para quien entra: los contratos nuevos suben +{n(c('V19-P7-IPVA-NUEVOS-2021-2024'))} % y los vigentes +{n(c('V19-P7-IPVA-EXISTENTES-2021-2024'))} % (2021-2024). Más hogares alquilan y comprar exige ahorro.", "Alta", "alquiler"),
      ("¿Por qué no se construye más?", f"En {N_PROV - int(N_BANDA['alto'])} de {N_PROV} provincias la vivienda nueva no supera su coste de reposición en más de un 25 %; donde sí, las restricciones señaladas son el suelo y los plazos. El saldo nominal del crédito al promotor es un {n(-c('CA-CR-saldo-caida'))} % menor que en 2008.", "Media", "noconstruye"),
      ("¿Qué papel tiene la inmigración?", f"En la contabilidad, es la mayor fuente de hogares nuevos. La literatura le asocia un {n(CU['e3'])} % de la subida real desde 2022; la asociación es mayor donde la oferta no responde.", "Media", "subida"),
      ("¿Y los pisos turísticos y los compradores extranjeros?", f"Pesan en barrios concretos y en la costa; en el conjunto, poco: el aumento de los turísticos en 2020-2024 equivale al {n(c('V17-AUD-DP-TUR-NAC-AUMENTO-2020-2024'), 1)} % del parque de alquiler y los no residentes hacen el {n(c('R1A-H1'), 1)} % de las compras.", "Media", "costa"),
      ("¿Por qué Madrid, Barcelona, Valencia o Málaga?", "La población crece casi el doble o más que las viviendas, el empleo se concentra en ellas y el suelo previsto no cubre los hogares nuevos; en Málaga se suma la demanda exterior.", "Alta*", "ciudades"),
      ("¿Hay suelo?", f"En el conjunto, sí: {mill(c('V19-P5-SIU-PENDIENTES-ESPANA'), 1)} millones de viviendas previstas. Donde hace falta, no: {SUELO_TXT}.", "Media", "largo"),
      ("¿Qué se puede hacer ya?", f"Movilizar vivienda vacía y turística y agilizar licencias sobre suelo urbanizado. Las ayudas a la demanda se asocian, en los escenarios, a más precio. A coste completo, el plan estatal pagaría unas {n(round(c('V19-P10-PEV-VIVIENDAS-ANIO'), -2))} viviendas al año; su alcance depende de la cofinanciación y del suelo público.", "Media", "corto"),
      ("¿Y la vivienda protegida?", f"Se pierde más deprisa de lo que se crea: unas {n(c('CC-C2-ratio'))} pueden salir del régimen por cada una calificada (2026-2035).", "Media", "protegida"),
      ("¿Bajarán los precios?", "Sin un choque como el de 2008-2013, ningún dato apunta a una bajada nominal general. Lo alcanzable es que suban menos que la renta.", "Baja", "bajaran"),
      ("¿Cuándo se resolverá?", f"Al ritmo actual, no: la brecha llega a {mill(c('V19-P1-BRECHA-2041-RITMO-ACTUAL'), 1)} millones en 2041. Con el triple gradual se cierra a 1 de enero de {int(c('V19-P1-CIERRE-X3-RAMPA'))} con los supuestos centrales.", "Baja", "cuando")]
tqa = "".join(f'<tr><td><b>{e(q_)}</b></td><td>{e(r_)}</td><td>{e(cf_)}</td><td class="fe"><a href="#{a_}">pág. §pg:{a_}§</a></td></tr>' for q_, r_, cf_, a_ in QA)
P[QA_IDX] = (P[QA_IDX].replace("§QA_CUERPO§", f'<table class="stack med qa"><thead><tr><th>Pregunta</th><th>Respuesta corta</th><th>Confianza</th><th>Detalle</th></tr></thead><tbody>{tqa}</tbody></table>')
             .replace("§QA_PIE§", F(["bde_si", "ine_ecp", "mivau_fo", "ine_ipva", "mivau_siu"],
                                     "V17-B5-*, V19-P7-*, V19-P8-HOGARES-CAMBIO-2021-2026, V19-P6-PROV-Q-*, R1A-H1, V17-AUD-DP-TUR-NAC-AUMENTO-2020-2024, V19-P5-SIU-*, CC-C2-ratio, V19-P1-*, V18-C5I-2022T3-2026T2-00-E3-P",
                                     "Confianza: alta, hecho medido con dos o más fuentes (*: el hecho; su peso exacto en el precio no está medido); media, asociación o escenario con supuestos explícitos; baja, calendario o respuesta condicional muy sensible a los supuestos. Cada respuesta remite a su página, con todas sus fuentes.")))


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    kp = [(f"{n(c('V19-P7-HOGARES-POR-VIVIENDA-2021-2025'), 1)}", "hogares nuevos por cada vivienda terminada (2021-2025)"),
          (f"{n(c('V19-P5-CUOTA-POB-6AREAS'))} %", "de la población nueva 2015-2025, en las seis mayores áreas urbanas"),
          (f"{n(c('V17-B5-CREDITO-PIB'))} %", f"del PIB en crédito para vivienda (máximo: {n(c('V19-P7-CREDITO-PIB-PICO'))} % en 2010)"),
          (f"{RMP41}", f"viviendas al año desde 2031 para cerrar la brecha en 2041 ({XRMP41} veces lo actual)")]
    kpis = "".join(f"<div><b>{e(v)}</b><span>{e(t)}</span></div>" for v, t in kp)
    anclas = {m.group(1): i + 2 for i, pg in enumerate(P) for m in [re.search(r'<section class="pg" id="([^"]+)"', pg)] if m}
    ndeb, nok = len(DEBATE), sum(1 for d in DEBATE if d[1] == "se sostiene")
    for i, pg in enumerate(P):
        pg = re.sub(r"§pg:([a-z_]+)§", lambda m: str(anclas[m.group(1)]), pg)
        P[i] = pg.replace("§ndeb§", str(ndeb)).replace("§nok§", str(nok))
    doc = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Vivienda en España: informe ejecutivo</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>{JS}</head><body>
<header class="cover"><div class="in"><small>Informe ejecutivo · Vivienda en España · diciembre de 2026</small>
<h1>{e(GOV.split(". ")[0])}</h1>
<p class="lead">{e(GOV.split(". ",1)[1])}.</p>
<p class="anade"><b>Qué añade este informe:</b> (1) cada cifra se reproduce desde la estadística oficial, con su ficha; (2) separa las provincias según el precio cubra o no el coste de reposición ({int(N_BANDA["alto"])} provincias por encima de 1,25 veces, {int(N_BANDA["medio"])} entre 0,75 y 1,25 y {int(N_BANDA["bajo"])} por debajo), lo que cambia el instrumento; (3) da un calendario de cierre con su incertidumbre y el tamaño del sector después ({mil(POST)}-{mil(POST_HI)} al año); (4) cuenta lo que no está identificado ({CUENTA["IDENTIFICADO"]} de {len(DIS)} diseños miden un efecto).</p>
<p>El informe responde, por este orden, a qué falla, por qué, dónde, qué explicaciones no se sostienen, qué funciona y cuánto tardará.</p>
<p>Borja Romero, economista. Versión preliminar. Cada cifra lleva su fuente con enlace; su ficha de reproducción está en el anexo del estudio.<span class="solo-web"> <a href="movil.html" style="color:#7FC6EE">Versión corta para móvil</a>.</span></p>
<div class="kpis">{kpis}</div></div></header>
<nav class="toc" aria-label="Secciones"><div class="scroll">{NAV}</div></nav>
<main>{"".join(P)}</main>
{JS_LINEAS.replace("__DATOS__", json.dumps(GRAF, ensure_ascii=False))}
</body></html>
"""
    (OUT / "index.html").write_text(doc, encoding="utf-8")
    traza = ["pagina,titulo,cifras"]
    for i, pg in enumerate(P):
        t_ = re.search(r"<h2>(.*?)</h2>", pg, re.S)
        for m in re.finditer(r'data-cifras="([^"]*)"', pg):
            traza.append(f'{i + 2},"{html.unescape(re.sub("<[^>]+>", "", t_.group(1))).replace(chr(34), chr(39))}","{html.unescape(m.group(1))}"')
    (OUT / "trazabilidad.csv").write_text("\n".join(traza) + "\n", encoding="utf-8")
    (OUT / "movil.html").write_text(movil(), encoding="utf-8")
    import conciliacion   # K33: tabla de conciliación de magnitudes (la comprueba make check)
    conciliacion.escribir()
    print(f"informe ejecutivo: {len(P)} páginas -> {(OUT / 'index.html').relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
