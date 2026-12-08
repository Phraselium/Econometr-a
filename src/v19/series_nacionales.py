"""V19 · P7. Series nacionales descriptivas para el informe ejecutivo (a posteriori, capa C4, sin estimación).

Qué hace: resume en cifras con identificador (V19-P7-*) lo que el informe ejecutivo dibuja con las series nacionales de la base
pública: el precio tasado nominal y real frente al máximo de 2008, la producción de viviendas frente a la formación de hogares,
el crédito para vivienda sobre el PIB y la comparación del índice de precios de Eurostat con otros países de la zona del euro.

Lee data/base/publica/hechos.parquet (nivel nacional, trimestral, sin desagregación) con los topes de sellado de V18
(src/v18/sellado.py; sin clave propia, el tope más restrictivo del nivel nacional, 2026T2) y data/raw/v8/eurostat_prc_hpi_q_multi.csv
(Eurostat prc_hpi_q, países y zona del euro). Escribe output/v19/p7_series_anuales.csv, p7_series_trimestrales.csv,
p7_hpi_paises.csv, añade V19-P7-* a output/v19/hechos.json y una sección P7 a output/v19/informe.md. Sin red; determinista.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src"))
sys.path.insert(0, str(RAIZ / "src" / "v19"))
from v18 import sellado  # noqa: E402
import umbral_concentracion as U  # noqa: E402

ALCANCE_TERRITORIAL = "nacional"   # solo series nacionales y de países (guarda de fuga v6 de check_v17)
OUT = RAIZ / "output" / "v19"
VARS = ["p_tasado", "deflactor", "terminadas", "credito_stock", "pib_nom", "renta_hog", "hogares_ecp", "pob_total",
        "ipv", "ipc_alquiler", "tipo_hip_nuevas_tae", "euribor_1y", "visados", "compraventas"]
PAISES = {"ES": "España", "EA20": "Zona del euro", "DE": "Alemania", "FR": "Francia", "IT": "Italia", "NL": "Países Bajos", "PT": "Portugal"}
FU_VT = ["MIVAU, valor tasado medio de la vivienda libre (Boletín Online, tabla 35101000)", "INE, Contabilidad Nacional Trimestral (deflactor del PIB)"]


def tope_nacional(v: str) -> str:
    try:
        return sellado.tope(v, "nacional", "T")
    except KeyError:
        return min(sellado.tope(x, "nacional", "T") for x in ("p_tasado", "ipv", "pob_total", "deflactor"))   # regla (c): el más restrictivo


def series() -> pd.DataFrame:
    h = pd.read_parquet(RAIZ / "data" / "base" / "publica" / "hechos.parquet")
    h = h[(h.nivel == "nacional") & (h.frecuencia == "T") & (h.desagregacion == "") & h.variable.isin(VARS)]
    h = h[h.apply(lambda r: r.periodo <= tope_nacional(r.variable), axis=1)]
    w = h.pivot_table(index="periodo", columns="variable", values="valor").sort_index()
    w["vt_real"] = w.p_tasado / w.deflactor * w.deflactor.loc["2025T1":"2025T4"].mean()   # euros de 2025
    w["credito_pib"] = 100 * w.credito_stock / w.pib_nom.rolling(4).sum()
    return w


def hpi() -> pd.DataFrame:
    d = pd.read_csv(RAIZ / "data" / "raw" / "v8" / "eurostat_prc_hpi_q_multi.csv")
    d["periodo"] = d.periodo.str.replace("-Q", "T")
    d = d[d.codigo.isin(PAISES) & (d.periodo <= tope_nacional("p_tasado"))]
    return d.pivot_table(index="periodo", columns="codigo", values="valor").sort_index()


def licencias() -> pd.Series:
    """Viviendas en edificación de nueva planta con licencia municipal de obra, España, por año (MIVAU, tabla 10010600)."""
    x = pd.read_excel(RAIZ / "data" / "raw" / "v5_1" / "t1" / "10010600.XLS", header=None)
    a = x[x[0].apply(lambda v: str(v).strip().isdigit()) & x[1].isna()]
    return pd.Series(a[2].astype(float).values, index=a[0].astype(int).values).sort_index()


def main() -> int:
    U.HECHOS.clear()
    w = series()
    ultimo = w.p_tasado.dropna().index[-1]
    pico = w.loc[:"2010T4", "p_tasado"].idxmax()
    suelo_ = w.loc["2010T1":"2016T4", "p_tasado"].idxmin()
    a = w.assign(anio=w.index.str[:4].astype(int))
    completos = a.groupby("anio").terminadas.count() == 4
    anual = a.groupby("anio").agg(p_tasado=("p_tasado", "mean"), vt_real=("vt_real", "mean"), terminadas=("terminadas", "sum"),
                                  credito_pib=("credito_pib", "last"), tipo_hip=("tipo_hip_nuevas_tae", "mean"), euribor=("euribor_1y", "mean"),
                                  hogares_ecp=("hogares_ecp", "last"), pob=("pob_total", "last"), visados=("visados", "sum"),
                                  compraventas=("compraventas", "sum"))
    anual.loc[~completos.reindex(anual.index, fill_value=False), ["terminadas", "visados", "compraventas"]] = None
    anual["hogares_nuevos_ecp"] = 1000 * anual.hogares_ecp.diff()
    # K34 (orden del autor, 2026-12-06): producción = libres (fin de obra) + protegidas (calificaciones definitivas), la misma
    # definición de oferta que descuenta el déficit (v5.1); las libres solas quedan como sensibilidad
    pr = pd.read_csv(RAIZ / "data" / "raw" / "mivau_v2_protegida.csv")
    pr = pr[pr.serie == "prot_definitiva_anual_nacional"].assign(anio=lambda d: d.periodo.astype(int)).set_index("anio").valor
    anual["protegidas"] = pr.reindex(anual.index)
    anual["terminadas_libres"] = anual.terminadas
    anual["terminadas"] = anual.terminadas_libres + anual.protegidas
    anual.round(4).to_csv(OUT / "p7_series_anuales.csv")
    w[["p_tasado", "vt_real", "credito_pib", "tipo_hip_nuevas_tae", "euribor_1y", "ipv", "ipc_alquiler"]].round(4).to_csv(OUT / "p7_series_trimestrales.csv")
    hp = hpi()
    base = hp.loc["2015T1":"2015T4"].mean()
    (100 * hp / base).round(2).to_csv(OUT / "p7_hpi_paises.csv")

    vt, vt_p, vt_s = w.loc[ultimo, "p_tasado"], w.loc[pico, "p_tasado"], w.loc[suelo_, "p_tasado"]
    r, r_p = w.loc[ultimo, "vt_real"], w.loc[pico, "vt_real"]
    U.hecho("P7-VT-NOMINAL", f"Valor tasado medio de la vivienda libre, {ultimo}", vt, vt_s, vt_p, "€/m²", ultimo, "España", FU_VT[:1], "hecho",
            "referencias", "p7", f"min: mínimo de {suelo_}; max: máximo previo de {pico}")
    U.hecho("P7-VT-NOMINAL-FRENTE-2008", f"Variación del valor tasado nominal de {pico} a {ultimo}", 100 * (vt / vt_p - 1), None, None, "%",
            f"{pico}-{ultimo}", "España", FU_VT[:1], "hecho", "sin rango", "p7")
    U.hecho("P7-VT-NOMINAL-DESDE-MINIMO", f"Variación del valor tasado nominal de {suelo_} a {ultimo}", 100 * (vt / vt_s - 1), None, None, "%",
            f"{suelo_}-{ultimo}", "España", FU_VT[:1], "hecho", "sin rango", "p7")
    U.hecho("P7-VT-REAL-FRENTE-2008", f"Variación del valor tasado real (deflactor del PIB) de {pico} a {ultimo}", 100 * (r / r_p - 1), None, None, "%",
            f"{pico}-{ultimo}", "España", FU_VT, "hecho", "sin rango", "p7", "real con el deflactor del PIB, no con el IPC")
    t = anual.terminadas.dropna()
    FU_T = ["MIVAU, viviendas libres terminadas: certificados de fin de obra (Boletín Online, tabla 32101000)",
            "MIVAU, vivienda protegida: calificaciones definitivas (Boletín Online, tabla 31306000)"]
    U.hecho("P7-TERMINADAS-MIN", f"Viviendas terminadas, libres y protegidas, en el año mínimo de la serie ({int(t.idxmin())})", t.min(), None, None, "viviendas", str(int(t.idxmin())),
            "España", FU_T, "hecho", "sin rango", "p7")
    for a0, a1 in ((2005, 2007), (2024, 2025)):
        U.hecho(f"P7-TERMINADAS-MEDIA-{a0}-{a1}", f"Viviendas terminadas, libres y protegidas, media anual {a0}-{a1}", anual.loc[a0:a1, "terminadas"].mean(),
                anual.loc[a0:a1, "terminadas_libres"].mean(), None, "viviendas/año", f"{a0}-{a1}", "España", FU_T, "hecho", "sin rango", "p7",
                "K34: libres + protegidas; min = solo libres (sensibilidad)")
    U.hecho("P7-TERMINADAS-LIBRES-MEDIA-2021-2025", "Viviendas libres terminadas, media anual 2021-2025 (sensibilidad)", anual.loc[2021:2025, "terminadas_libres"].mean(),
            None, None, "viviendas/año", "2021-2025", "España", FU_T[:1], "hecho", "sin rango", "p7")
    ter = anual.loc[2021:2025, "terminadas"].sum()
    hog = 1000 * (w.loc["2026T1", "hogares_ecp"] - w.loc["2021T1", "hogares_ecp"])
    U.hecho("P7-HOGARES-POR-VIVIENDA-2021-2025", "Hogares nuevos (ECP, 1-1-2021 a 1-1-2026) por vivienda terminada (2021-2025)", hog / ter, None, None,
            "hogares por vivienda", "2021-2025", "España", ["INE, Encuesta Continua de Población (hogares, tabla 60131)", "MIVAU, certificados de fin de obra y calificaciones definitivas de vivienda protegida"],
            "hecho", "sin rango", "p7", f"hogares {hog:,.0f}; terminadas {ter:,.0f}; sin reposición ni vivienda secundaria".replace(",", "."))
    U.hecho("P7-TERMINADAS-MEDIA-2021-2025", "Viviendas terminadas, libres y protegidas, media anual 2021-2025 (misma ventana que los hogares nuevos)", ter / 5, None, None, "viviendas/año", "2021-2025",
            "España", FU_T, "hecho", "sin rango", "p7", "K33: ventana común con V19-P8-HOGARES-CAMBIO-2021-2026; K34: libres + protegidas")
    # K35 (2.ª revisión, I): rango del déficit 2021-2025 sin la variante «MIVAU sin protegida», descartada al contar las protegidas como oferta
    da = pd.read_csv(RAIZ / "output/v6_2/L3/deficit_alternativas.csv")
    da = da[(da.periodo == "2021-2025") & (da.tipo_bajas == "ninguna") & (da.terminadas_fuente != "MIVAU_sin_protegida")].deficit
    U.hecho("P7-DEFICIT-2021-2025", "Déficit acumulado 2021-2025 sin bajas (variantes con la oferta libre + protegida o del Catastro)", (da.min() + da.max()) / 2, da.min(), da.max(),
            "viviendas", "2021-2025", "España", ["INE, EPA y ECP (hogares)", "MIVAU, terminadas libres y protegidas", "Catastro"], "hecho", "rango", "p7",
            f"K35: {len(da)} variantes de L3-DEF-2125 sin «MIVAU sin protegida»; valor = punto medio, como L3-DEF-2125")
    # revisión del v15 (n.º 2): el hueco del gráfico con la ECP hasta el 1-1-2026, para no calcularlo en el informe
    U.hecho("P7-DEFICIT-ECP-2021-2025", "Déficit 2021-2025 sin bajas con los hogares de la ECP revisada (1-1-2021 a 1-1-2026) y las terminadas libres y protegidas", hog - ter, None, None,
            "viviendas", "2021-2025", "España", ["INE, Encuesta Continua de Población (hogares, tabla 60131)", "MIVAU, terminadas libres y protegidas"], "hecho", "sin rango", "p7",
            "Incluye el trimestre 2025T4 (V19-P1-HUECO-HOGARES); T1-H10 y B2-H2 llegan al 1-10-2025")
    cp = w.credito_pib.dropna()
    U.hecho("P7-CREDITO-PIB-PICO", f"Saldo del crédito para vivienda sobre el PIB de cuatro trimestres: máximo ({cp.idxmax()})", cp.max(), None, None,
            "% del PIB", cp.idxmax(), "España", ["BCE, BSI (saldo de crédito a hogares para vivienda)", "INE, CNT (PIB nominal)"], "hecho", "sin rango", "p7",
            f"último dato ({cp.index[-1]}): {cp.iloc[-1]:.1f} %; el Banco de España publica su propia serie (V17-B5-CREDITO-PIB)".replace(".", ","))
    iv = w.ipv.dropna()
    iv = iv.groupby(iv.index.str[:4]).agg(["mean", "count"])
    iv = iv[iv["count"] == 4]["mean"]
    U.hecho("P7-IPV-2015-2025", "Variación nominal del Índice de Precios de Vivienda del INE (general), media anual de 2015 a media anual de 2025", 100 * (iv.loc["2025"] / iv.loc["2015"] - 1),
            None, None, "%", "2015-2025 (media anual)", "España", ["INE, Índice de Precios de Vivienda (IPV)"], "hecho", "sin rango", "p7",
            "K35 (2.ª revisión, K): misma ventana que A23-P2; incluye vivienda nueva y usada")
    # K36 (equipo rojo, L): IPVA nacional por tipo de contrato
    va = pd.read_csv(RAIZ / "data/raw/ine_v2_ipva.csv")
    va = va[va.nivel == "nacional"]
    for serie, clave, txt in (("IPVA9788", "NUEVOS", "contratos nuevos"), ("IPVA9787", "EXISTENTES", "contratos en vigor")):
        x = va[va.serie == serie].set_index("periodo").valor
        x.index = x.index.astype(str)
        U.hecho(f"P7-IPVA-{clave}-2021-2024", f"Variación del Índice de Precios de Vivienda en Alquiler del INE, {txt}, 2021-2024 (España)", 100 * (x.loc["2024"] / x.loc["2021"] - 1),
                None, None, "%", "2021-2024", "España", ["INE, Índice de Precios de Vivienda en Alquiler (tabla 59005)"], "hecho", "sin rango", "p7",
                "K36: misma ventana que A23-A10 (Comunitat Valenciana) y que el IPC de alquiler")
    # K36 (equipo rojo, T): precio real con el IPV del INE frente a su máximo previo
    ivq = (w.ipv / w.deflactor).dropna()
    pico_i = ivq.loc[:"2012T4"].idxmax()
    U.hecho("P7-IPV-REAL-FRENTE-PICO", f"Variación del IPV del INE en términos reales (deflactor del PIB) de su máximo ({pico_i}) a {ivq.index[-1]}",
            100 * (ivq.iloc[-1] / ivq.loc[pico_i] - 1), None, None, "%", f"{pico_i}-{ivq.index[-1]}", "España", ["INE, IPV", "INE, CNT (deflactor del PIB)"], "hecho", "sin rango", "p7",
            "K36: sensibilidad de V19-P7-VT-REAL-FRENTE-2008 con el índice de transacciones")
    # K36 (equipo rojo, N): subida real con el IPV en la ventana de la contabilidad y parte de los tipos con toda la ventana
    if "2022T3" in ivq.index and "2026T2" in ivq.index:
        U.hecho("P7-IPV-REAL-2022T3-2026T2", "Variación real del IPV del INE (deflactor del PIB), 2022T3-2026T2", 100 * (ivq.loc["2026T2"] / ivq.loc["2022T3"] - 1), None, None, "%",
                "2022T3-2026T2", "España", ["INE, IPV", "INE, CNT (deflactor del PIB)"], "hecho", "sin rango", "p7", "K36: misma ventana que la contabilidad de la pág. de causas")
    ci = pd.read_csv(RAIZ / "output/v18/f5/contabilidad_ilustracion.csv")
    ci = ci[(ci.territorio_tipo == "nacional") & (ci.periodo == "2022T3-2026T2") & (ci.alineacion == "plan") & (ci.factor == "E7")].iloc[0]
    tt = w.tipo_hip_nuevas_tae
    dt = float(tt.loc["2026T2"] - tt.loc["2022T3"])
    U.hecho("P7-TIPOS-PARTE-VENTANA-COMPLETA", "Parte de la subida real del precio 2022T3-2026T2 asociada a los tipos si se cuenta toda la variación del tipo hipotecario de la ventana",
            100 * ci.magnitud_centro * dt / ci.obs_pp, None, None, "% de la subida (log)", "2022T3-2026T2", "España", ["BCE, MIR (tipo de las nuevas hipotecas)", "V18 (magnitud E7 de la literatura)"],
            "juicio experto (calibración)", "sin rango", "p7", f"K36: Δ tipo {dt:+.2f} pp (2022T3 a 2026T2), semielasticidad {ci.magnitud_centro:g}; la cifra publicada solo cuenta los ocho últimos trimestres".replace(".", ","))
    ia = a.groupby("anio").ipc_alquiler.mean()
    U.hecho("P7-IPC-ALQ-2021-2024", "Variación del IPC de alquiler de vivienda (todos los contratos), media anual de 2021 a media anual de 2024",
            100 * (ia.loc[2024] / ia.loc[2021] - 1), None, None, "%", "2021-2024", "España", ["INE, IPC, subclase alquiler de vivienda (serie IPC290887)"],
            "hecho", "sin rango", "p7", "mismo periodo que A23-A9 y A23-A10 (contratos nuevos); nominal")
    u = hp.index[-1]
    var = 100 * (hp.loc[u] / base - 1)
    fu_h = ["Eurostat, House Price Index (prc_hpi_q), índice 2015=100"]
    U.hecho("P7-HPI-ES-DESDE-2015", f"Variación nominal del índice de precios de vivienda de Eurostat, media de 2015 a {u}: España", var["ES"], var.drop("ES").min(),
            var.drop("ES").max(), "% de variación", f"2015-{u}", "España y seis referencias (zona del euro, DE, FR, IT, NL, PT)", fu_h, "hecho", "referencias", "p7",
            "min-max: el menor y el mayor de las referencias; " + "; ".join(f"{PAISES[k]} {v:.0f} %" for k, v in var.drop("ES").items()))
    U.hecho("P7-HPI-EA20-DESDE-2015", f"Variación nominal del índice de precios de vivienda de Eurostat, media de 2015 a {u}: zona del euro (20)", var["EA20"],
            None, None, "% de variación", f"2015-{u}", "Zona del euro (20)", fu_h, "hecho", "sin rango", "p7")
    es = hp.ES.dropna()
    U.hecho("P7-HPI-ES-FRENTE-2007", f"Variación nominal del índice de precios de vivienda de Eurostat (España) de su máximo previo ({es.loc[:'2010T4'].idxmax()}) a {u}",
            100 * (es.loc[u] / es.loc[:"2010T4"].max() - 1), None, None, "% de variación", f"{es.loc[:'2010T4'].idxmax()}-{u}", "España", fu_h, "hecho", "sin rango", "p7")

    # K38 (pregunta del autor, «expande la mano de obra y las licencias»): licencias de nueva planta e iniciadas libres, nacionales
    lic = licencias()
    anual["licencias_nueva_planta"] = lic.reindex(anual.index)
    anual.round(4).to_csv(OUT / "p7_series_anuales.csv")
    FU_L = ["MIVAU, licencias municipales de obra: n.º de viviendas según tipo de obra, edificación de nueva planta (Boletín Online, tabla 10010600)"]
    FU_I = ["MIVAU, viviendas libres iniciadas (Boletín Online, tabla 32100500)"]
    u_l = int(lic.index.max())
    U.hecho(f"P7-LICENCIAS-{u_l}", f"Viviendas en edificación de nueva planta con licencia municipal de obra, {u_l}", lic.loc[u_l], lic.loc[2021:2022].mean(), lic.max(),
            "viviendas", str(u_l), "España", FU_L, "hecho", "referencias", "p7", f"min: media 2021-2022; max: máximo de la serie ({int(lic.idxmax())})")
    ini = anual.visados.dropna()
    U.hecho("P7-INICIADAS-LIBRES-MEDIA-2024-2025", "Viviendas libres iniciadas, media anual 2024-2025", ini.loc[2024:2025].mean(), None, ini.max(), "viviendas/año", "2024-2025",
            "España", FU_I, "hecho", "referencias", "p7", f"max: máximo de la serie ({int(ini.idxmax())}); la base llama «visados» a esta serie")
    rt = (lic.loc[2015:u_l] / ini.loc[2015:u_l]).dropna()
    U.hecho("P7-LICENCIAS-POR-INICIADA-2015-2024", f"Viviendas con licencia de nueva planta por vivienda libre iniciada, 2015-{u_l} (mínimo y máximo anual)", rt.median(), rt.min(), rt.max(),
            "cociente", f"2015-{u_l}", "España", FU_L + FU_I, "hecho", "referencias", "p7",
            f"valor: mediana; min {int(rt.idxmin())}, max {int(rt.idxmax())}; las licencias incluyen la vivienda protegida y la cobertura municipal de la estadística varía")

    nuevos = list(U.HECHOS)
    h = [x for x in json.loads((OUT / "hechos.json").read_text(encoding="utf-8")) if not x["id"].startswith("V19-P7-")]
    (OUT / "hechos.json").write_text(json.dumps(h + nuevos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    v = {x["id"]: x["valor"] for x in nuevos}
    L = ["", '<a id="p7"></a>', "## P7. Series nacionales del informe ejecutivo", "",
         "Descriptivo (C4), sin estimación: resume con identificador lo que dibuja el informe ejecutivo (output/v19/informe_ejecutivo). "
         f"Topes de sellado de V18; último periodo {ultimo}.", "",
         f"- Valor tasado: {U.fmt(vt)} €/m² en {ultimo}, {U.fmt(v['V19-P7-VT-NOMINAL-FRENTE-2008'], 1)} % frente a {pico} en nominal y "
         f"{U.fmt(v['V19-P7-VT-REAL-FRENTE-2008'], 1)} % en real (deflactor del PIB).",
         f"- Viviendas terminadas: mínimo de {U.fmt(t.min())} en {int(t.idxmin())}; {U.fmt(v['V19-P7-HOGARES-POR-VIVIENDA-2021-2025'], 2)} hogares nuevos por vivienda terminada en 2021-2025.",
         f"- Crédito para vivienda sobre el PIB: máximo de {U.fmt(cp.max(), 1)} % en {cp.idxmax()}; {U.fmt(cp.iloc[-1], 1)} % en {cp.index[-1]}.",
         f"- Eurostat (2015=100): España {U.fmt(var['ES'])} %, zona del euro {U.fmt(var['EA20'])} % hasta {u}.",
         "", "Detalle: p7_series_anuales.csv, p7_series_trimestrales.csv y p7_hpi_paises.csv."]
    inf = (OUT / "informe.md").read_text(encoding="utf-8")
    cuerpo, lim = (inf.split("\n## Límites", 1) + [""])[:2]
    cuerpo = cuerpo.split('\n<a id="p7"></a>')[0].rstrip("\n")
    (OUT / "informe.md").write_text(cuerpo + "\n".join(L) + "\n\n## Límites" + (lim if lim else "\n"), encoding="utf-8")
    print(f"V19 P7: {len(nuevos)} cifras; último periodo {ultimo}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
