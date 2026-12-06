"""V19 K32 · Mapas del informe ejecutivo: Europa, España por provincias, áreas metropolitanas y barrios (C4, descriptivo).

A posteriori y sin estimación. Cada mapa sale de datos ya en el repositorio, con la guarda de fuga v6 (provincias selladas en gris,
salvo Madrid, abierta por el autor) y los topes de sellado de V18 abiertos en K31 (sellado.filtrar donde la clave está en el
manifiesto; si no, holdout.excluir_sellados_v6_salvo_abiertas y un año máximo explícito). Escribe:
  output/v19/mapas/*.csv      una tabla por mapa (unidad, nombre, valor y lo que hace falta para rehacer la clase)
  output/v19/mapas/*.svg.html un fragmento SVG por mapa (lo inserta src/v19/informe_ejecutivo.py)
  output/v19/hechos.json      cifras V19-P9-* (las que cita el texto)
Sin red; determinista.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import duckdb
import geopandas as gpd
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src"))
sys.path.insert(0, str(RAIZ / "src" / "v18"))
sys.path.insert(0, str(RAIZ / "src" / "v19"))
import holdout  # noqa: E402
import sellado  # noqa: E402
import svgmapa as S  # noqa: E402
import umbral_concentracion as U  # noqa: E402

ALCANCE_TERRITORIAL = "provincias, municipios y secciones con holdout.excluir_sellados_v6_salvo_abiertas o sellado.filtrar"
OUT = RAIZ / "output" / "v19" / "mapas"
GEO = RAIZ / "data" / "base" / "geo"
HECHOS_BASE = RAIZ / "data" / "base" / "hechos.parquet"
GEO_EU = RAIZ / "data" / "raw" / "v19" / "geo_europa_20261206"
RAW = RAIZ / "data" / "raw"
UE27 = "AT BE BG HR CY CZ DK EE FI FR DE EL HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE".split()
AN_MAX = int(sellado.tope("pob_total", "provincia", "A"))   # 2025 con el corte de K31
FU_POB = "INE, Estadística Continua de Población (población por provincia, 1 de enero)"
FU_EPA = "INE, Encuesta de Población Activa (ocupados por provincia, media anual)"
FU_FO = "MIVAU, viviendas terminadas (certificados de fin de obra)"


def base(variable: str, nivel: str, frecuencia: str, desag: str | None = None) -> pd.DataFrame:
    con = duckdb.connect()
    q = (f"SELECT territorio_codigo, periodo, valor, desagregacion FROM read_parquet('{HECHOS_BASE.as_posix()}') "
         "WHERE variable = ? AND nivel = ? AND frecuencia = ?")
    d = con.execute(q, [variable, nivel, frecuencia]).df()
    con.close()
    if desag is not None:
        d = d[d.desagregacion.fillna("") == desag]
    d = holdout.excluir_sellados_v6_salvo_abiertas(d, "territorio_codigo", nivel)   # Madrid (28) abierta por el autor
    if nivel in sellado.ANCHO:
        d = d[~sellado.mascara_v15_v16_descriptiva(d.territorio_codigo, nivel)]
    try:
        t = sellado.tope(variable, nivel, frecuencia)
        return d[d.periodo.astype(str) <= t]
    except KeyError:
        return d[d.periodo.astype(str).str[:4].astype(int) <= AN_MAX]


def ancho(d: pd.DataFrame) -> pd.DataFrame:
    return d.pivot_table(index="territorio_codigo", columns="periodo", values="valor", aggfunc="first")


def guardar(nombre: str, tabla: pd.DataFrame, svg: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    tabla.to_csv(OUT / f"{nombre}.csv", index=False, float_format="%.4f", lineterminator="\n")
    (OUT / f"{nombre}.svg.html").write_text(svg + "\n", encoding="utf-8")


def pct(v: float) -> str:
    return (f"{v:+.0f} %").replace(".", ",")


# ------------------------------------------------------------------------------------------------ Europa por países
def europa() -> dict:
    def wide(f, filtro):
        d = pd.read_csv(RAW / f)
        d = d[d.serie.str.startswith(filtro) & d.periodo.astype(str).str.fullmatch(r"\d{4}")]
        return d.assign(y=d.periodo.astype(int)).pivot_table(index="y", columns="geo", values="valor")
    hpi = wide("eu_hpi.csv", "prc_hpi_a|A|TOTAL|I15_A_AVG")
    hicp = wide("eu_hicp.csv", "prc_hicp_aind|A|INX_A_AVG|CP00")
    real = (hpi / hpi.loc[2015]) / (hicp / hicp.loc[2015]) * 100 - 100
    ult = int(real["ES"].dropna().index.max())
    g = pd.read_csv(RAW / "v5" / "ca_eurostat_demo_gind.csv")
    g = g[(g.indic_de == "CNMIGRATRT") & g.time.astype(str).str.fullmatch(r"\d{4}")]
    mig = g.assign(y=g.time.astype(int)).pivot_table(index="y", columns="geo", values="valor")
    um = int(mig["ES"].dropna().index.max())
    paises = sorted(set(real.columns) | set(mig.columns))
    t = pd.DataFrame({"pais": paises, "precio_real_desde_2015_pct": [real.loc[ult].get(p, np.nan) for p in paises],
                      "migracion_neta_por_mil": [mig.loc[um].get(p, np.nan) for p in paises]})
    t = t[~t.pais.str.startswith("EU") & ~t.pais.str.startswith("EA")]
    paises_geo = gpd.read_file(GEO_EU / "nutsrg_0.json").set_crs(3035, allow_override=True)
    fondo = gpd.read_file(GEO_EU / "cntrg.json").set_crs(3035, allow_override=True)
    nombres = dict(zip(paises_geo.id, paises_geo.na))
    marco = (2_550_000, 1_380_000, 6_500_000, 5_450_000)
    pg = S.preparar(paises_geo, "EPSG:3035", 3000)
    fg = S.preparar(fondo, "EPSG:3035", 3000)
    sp = t.set_index("pais")
    rot = []  # sin nombres de países (criterio del autor, 2026-12-06)
    m1 = S.coropletas(pg, "id", sp.precio_real_desde_2015_pct, [0, 15, 30, 45], S.SECUENCIAL[:1] + S.SECUENCIAL[1:],
                      ["Baja o igual", "+0 a +15 %", "+15 a +30 %", "+30 a +45 %", "Más de +45 %"], pd.Series(nombres), fmt=pct, ancho=470, alto_max=470,
                      fondo=fg, marco=marco, rotulos=rot, titulo_leyenda=f"Precio real de la vivienda (deflactado por el IPCA), 2015-{ult}", nota_gris="Sin dato")
    m2 = S.coropletas(pg, "id", sp.migracion_neta_por_mil, [0, 3, 6, 9], S.SECUENCIAL,
                      ["Saldo negativo", "0 a 3 por 1.000", "3 a 6", "6 a 9", "Más de 9 por 1.000 habitantes"], pd.Series(nombres),
                      fmt=lambda v: f"{v:.1f} por 1.000".replace(".", ","), ancho=470, alto_max=470, fondo=fg, marco=marco, rotulos=rot,
                      titulo_leyenda=f"Saldo migratorio exterior por 1.000 habitantes, {um}", nota_gris="Sin dato")
    guardar("europa_paises", t, f'<div class="maps2">{m1}{m2}</div>')
    ue = t[t.pais.isin(UE27)]
    rk_p = int((ue.precio_real_desde_2015_pct > ue.set_index("pais").loc["ES", "precio_real_desde_2015_pct"]).sum()) + 1
    rk_m = int((ue.migracion_neta_por_mil > ue.set_index("pais").loc["ES", "migracion_neta_por_mil"]).sum()) + 1
    fu = ["Eurostat, prc_hpi_a e IPCA (prc_hicp_aind)", "Eurostat, demo_gind (CNMIGRATRT)"]
    U.hecho("P9-EU-RANGO-PRECIO", f"Puesto de España entre los 27 de la UE por subida del precio real de la vivienda, 2015-{ult}", rk_p, None, None, "puesto (1 = mayor subida)",
            f"2015-{ult}", "UE-27", fu[:1], "hecho", "sin rango", "p9", "IPV de Eurostat deflactado por el IPCA de cada país")
    U.hecho("P9-EU-RANGO-MIGRACION", f"Puesto de España entre los 27 de la UE por migración neta por 1.000 habitantes, {um}", rk_m, None, None, "puesto (1 = mayor)",
            str(um), "UE-27", fu[1:], "hecho", "sin rango", "p9")
    # K36 (equipo rojo, M): la misma ventana para precio y migración (2022 hasta el último año común)
    a0e = 2022
    fin = min(ult, um)
    rp = ((hpi.loc[fin] / hpi.loc[a0e]) / (hicp.loc[fin] / hicp.loc[a0e]) * 100 - 100).reindex(UE27).dropna()
    rm = mig.loc[a0e:fin].mean().reindex(UE27).dropna()
    U.hecho(f"P9-EU-RANGO-PRECIO-{a0e}", f"Puesto de España en la UE por subida del precio real de la vivienda, {a0e}-{fin}", int((rp > rp["ES"]).sum()) + 1, None, None,
            "puesto (1 = mayor subida)", f"{a0e}-{fin}", f"UE-27 ({len(rp)} países con dato)", fu[:1], "hecho", "sin rango", "p9", f"K36; España {rp['ES']:+.1f} %; países con dato: {len(rp)}".replace(".", ","))
    U.hecho(f"P9-EU-RANGO-MIGRACION-{a0e}", f"Puesto de España en la UE por saldo migratorio medio por 1.000 habitantes, {a0e}-{fin}", int((rm > rm["ES"]).sum()) + 1, None, None,
            "puesto (1 = mayor)", f"{a0e}-{fin}", f"UE-27 ({len(rm)} países con dato)", fu[1:], "hecho", "sin rango", "p9", f"K36; España {rm['ES']:.1f} por 1.000; países con dato: {len(rm)}".replace(".", ","))
    U.hecho(f"P9-EU-N-PRECIO-{a0e}", f"Países de la UE con dato de precio real, {a0e}-{fin}", len(rp), None, None, "países", f"{a0e}-{fin}", "UE-27", fu[:1], "hecho", "sin rango", "p9", "K36")
    U.hecho(f"P9-EU-N-MIGRACION-{a0e}", f"Países de la UE con dato de saldo migratorio, {a0e}-{fin}", len(rm), None, None, "países", f"{a0e}-{fin}", "UE-27", fu[1:], "hecho", "sin rango", "p9", "K36")
    return {"t": t, "ult": ult, "um": um}


# ------------------------------------------------------------------------------------------------ España por provincias
UNIPROV = {"07": "Balears (Illes)", "26": "Rioja (La)", "28": "Madrid (Comunidad de)", "30": "Murcia (Región de)",
           "31": "Navarra (Comunidad Foral de)", "33": "Asturias (Principado de )", "39": "Cantabria", "51": "Ceuta", "52": "Melilla"}


def completar_uniprovinciales(ter: pd.DataFrame) -> pd.DataFrame:
    """K35: el MIVAU publica el fin de obra de las comunidades uniprovinciales en el nivel CCAA, que es la serie provincial.
    Solo rellena años completos (12 meses) que faltan; no toca los que ya tiene la base."""
    d = pd.read_csv(RAIZ / "data/raw/mivau_fin_obra.csv", dtype={"valor": float})
    d = d[d.nivel.isin(["ccaa", "ciudad_autonoma"]) & d.territorio.isin(UNIPROV.values())].copy()
    d["anio"] = d.periodo.str[:4]
    g = d.groupby(["territorio", "anio"]).valor.agg(["sum", "count"])
    g = g[g["count"] == 12]["sum"].unstack()
    ter = ter.copy()
    for cod, nom in UNIPROV.items():
        if nom not in g.index:
            continue
        for a in g.columns:
            if a not in ter.columns:
                continue
            if cod not in ter.index or pd.isna(ter.loc[cod, a]):
                ter.loc[cod, a] = g.loc[nom, a]
    return ter


def provincias() -> pd.DataFrame:
    pob = ancho(base("pob_total", "provincia", "A"))
    # K35: ocupados desde el bruto de la EPA (las 52 provincias; la capa de la base no tiene 2025 en las diez provincias abiertas el 6-12-2026)
    epa, _ = U.epa_anual()
    epa.columns = epa.columns.astype(str)
    ter = ancho(base("terminadas", "provincia", "A"))
    ter = completar_uniprovinciales(ter)
    pib = ancho(base("pib_miles_eur", "provincia", "A"))
    sal = ancho(base("v12_pob_saldo_interior", "provincia", "A"))
    a0, a1 = "2015", str(min(AN_MAX, int(pob.columns.max())))
    e1 = str(min(AN_MAX, int(epa.columns.max())))
    t = pd.DataFrame(index=sorted(set(pob.index) | set(epa.index)))
    t["pob_crec_pct"] = 100 * (pob[a1] / pob[a0] - 1)
    t["d_pob"] = pob[a1] - pob[a0]
    t["empleo_crec_pct"] = 100 * (epa[e1] / epa[a0] - 1)
    t["d_empleo_miles"] = epa[e1] - epa[a0]
    anios_t = [str(y) for y in range(2015, int(a1))]
    t["terminadas"] = ter.reindex(columns=anios_t).sum(axis=1, min_count=len(anios_t))
    t["viv_por_100_hab_nuevos"] = np.where(t.d_pob > 0, 100 * t.terminadas / t.d_pob, np.nan)
    # revisión del autor (pág. 13, opción B): crecimiento del parque a la misma escala que la población; parque de 2015 = Censo 2011 + libres terminadas 2011-2014 (sin bajas)
    c11 = ancho(base("censo2011_viviendas", "provincia", "A", "tipo=Total viviendas"))
    p15 = c11[c11.columns[0]] + ter.reindex(columns=["2011", "2012", "2013", "2014"]).sum(axis=1, min_count=4)
    t["parque_2015_est"] = p15
    t["parque_crec_pct"] = 100 * t.terminadas / t.parque_2015_est
    ap = str(min(int(pib.columns.max()), int(e1)))
    t["pib_por_ocupado_miles"] = pib[ap] / epa[ap]                          # miles de euros por ocupado (PIB en miles, ocupados en miles)
    s_cols = [c for c in sal.columns if a0 <= str(c) < a1]
    t["saldo_interior_por_mil"] = 1000 * sal[s_cols].sum(axis=1) / pob[a0]
    p1 = pd.read_csv(RAIZ / "output" / "v19" / "p1_umbral_provincial.csv", dtype={"cod_prov": str})
    p1["cod_prov"] = p1.cod_prov.str.zfill(2)
    t["precio_sobre_coste"] = p1.set_index("cod_prov").q_central_obra_nueva   # K33: medida principal, vivienda de hasta 5 años
    t.index.name = "cod_prov"
    t = t.reset_index()
    t.attrs.update(a0=a0, a1=a1, e1=e1, ap=ap)
    return t


def mapa_provincias(t: pd.DataFrame) -> None:
    gp = gpd.read_parquet(GEO / "provincias.parquet")
    gp["cod_prov"] = gp.cod_provincia.astype(str).str.zfill(2)
    g = S.preparar(gp, "EPSG:3035", 1500, canarias="cod_prov")
    nom = pd.read_csv(RAIZ / "output" / "v19" / "p2_empleo_provincial.csv", dtype={"codigo": str})
    nombres = pd.Series(nom.provincia.values, index=nom.codigo.str.zfill(2))
    reserv = set(holdout.provincias_selladas_v6()) - set(holdout.provincias_abiertas_v6())
    s = t.set_index("cod_prov")
    a0, a1, e1 = t.attrs["a0"], t.attrs["a1"], t.attrs["e1"]
    DECRECE = (set(s.index[s.d_pob <= 0]), "Población decreciente", S.PUNTOS)   # relleno liso: el punteado se confundía con «excluida» (pág. 13)   # revisión del autor (pág. 10): la misma categoría en los dos mapas
    m_pob = S.coropletas(g, "cod_prov", s.pob_crec_pct, [4, 8, 12], S.SECUENCIAL[1:], ["0 a +4 %", "+4 a +8 %", "+8 a +12 %", "Más de +12 %"],
                         nombres, fmt=pct, ancho=470, alto_max=420, reservadas=reserv, titulo_leyenda=f"Crecimiento de la población, {a0}-{a1}",
                         nota_gris="Excluida de este análisis", aparte=DECRECE)
    # revisión del autor (pág. 13, opción B): el parque con la misma escala y los mismos colores que la población
    m_viv = S.coropletas(g, "cod_prov", s.parque_crec_pct, [4, 8, 12], S.SECUENCIAL[1:], ["0 a +4 %", "+4 a +8 %", "+8 a +12 %", "Más de +12 %"],
                         nombres, fmt=pct, ancho=470, alto_max=420, reservadas=reserv,
                         titulo_leyenda=f"Crecimiento del parque por viviendas libres terminadas, {a0}-{int(a1) - 1} (misma escala)",
                         nota_gris="Excluida de este análisis", nota_nan="Sin dato")
    guardar("espana_poblacion_viviendas", t, f'<div class="maps2">{m_pob}{m_viv}</div>')
    m_emp = S.coropletas(g, "cod_prov", s.empleo_crec_pct, [10, 20, 30, 40], S.SECUENCIAL, ["Menos de +10 %", "+10 a +20 %", "+20 a +30 %", "+30 a +40 %", "Más de +40 %"],
                         nombres, fmt=pct, ancho=470, alto_max=420, reservadas=reserv, titulo_leyenda=f"Crecimiento de la ocupación (EPA), {a0}-{e1}",
                         nota_gris="Excluida de este análisis")
    m_sal = S.coropletas(g, "cod_prov", s.saldo_interior_por_mil, [-20, -5, 5, 20], S.DIVERGENTE,
                         ["Pierde más de 20 por 1.000", "Pierde 5 a 20", "Equilibrio (±5)", "Gana 5 a 20", "Gana más de 20 por 1.000"], nombres,
                         fmt=lambda v: f"{v:+.0f} por 1.000".replace(".", ","), ancho=470, alto_max=420, reservadas=reserv,
                         titulo_leyenda=f"Saldo migratorio interior por 1.000 habitantes, {a0}-{int(a1) - 1}",
                         nota_gris="Excluida de este análisis")
    guardar("espana_empleo_migracion_interior", t, f'<div class="maps2">{m_emp}{m_sal}</div>')
    m_q = S.coropletas(g, "cod_prov", s.precio_sobre_coste, [0.75, 1.0, 1.25], ["#B4462E", "#E3A08A", "#8DB8DF", "#1F5C99"],
                       ["Claramente por debajo del coste (menos de 0,75)", "0,75 a 1", "1 a 1,25", "Claramente por encima (más de 1,25)"],
                       nombres, fmt=lambda v: f"precio = {v:.2f} veces el coste".replace(".", ","), ancho=560, alto_max=470, reservadas=reserv,
                       titulo_leyenda="Precio de la vivienda de hasta 5 años sobre su coste de reposición (construcción, suelo y margen), 2024",
                       nota_gris="Sin precio publicado de la vivienda de hasta 5 años")
    guardar("espana_precio_coste", t, m_q)


def hechos_provincias(t: pd.DataFrame) -> None:
    a0, a1, e1, ap = t.attrs["a0"], t.attrs["a1"], t.attrs["e1"], t.attrs["ap"]
    for cod, nombre in (("28", "MADRID"), ("19", "GUADALAJARA"), ("45", "TOLEDO")):
        fila = t.set_index("cod_prov").loc[cod]
        U.hecho(f"P9-PROV-{nombre}-POB", f"Crecimiento de la población, provincia de {nombre.capitalize()}, {a0}-{a1}", fila.pob_crec_pct, None, None, "%",
                f"{a0}-{a1}", nombre.capitalize(), [FU_POB], "hecho", "sin rango", "p9")
        U.hecho(f"P9-PROV-{nombre}-SALDO-INTERIOR", f"Saldo de la migración entre provincias por 1.000 habitantes, {nombre.capitalize()}, {a0}-{int(a1) - 1}",
                fila.saldo_interior_por_mil, None, None, "por 1.000 habitantes de " + a0, f"{a0}-{int(a1) - 1}", nombre.capitalize(),
                ["INE, Estadística de Variaciones Residenciales y de Migraciones (contabilidad V12-B1)"], "hecho", "sin rango", "p9")
    pc = t.parque_crec_pct.dropna()
    U.hecho("P9-PROV-PARQUE-CREC-MEDIANA", f"Crecimiento del parque por viviendas libres terminadas {a0}-{int(a1) - 1}, mediana provincial (parque de {a0} estimado)", pc.median(), pc.min(), pc.max(),
            "% del parque de " + a0, f"{a0}-{int(a1) - 1}", f"{len(pc)} provincias", ["INE, Censo de Población y Viviendas 2011 (viviendas)", "MIVAU, viviendas libres terminadas por provincia"],
            "hecho", "referencias", "p9", f"parque de {a0} = Censo 2011 + libres terminadas 2011-2014, sin bajas ni protegidas; min-max: provincias extremas")
    U.hecho("P9-PROV-PARQUE-CREC-MENOS-4", f"Provincias en las que el parque crece menos de un 4 % por viviendas libres terminadas, {a0}-{int(a1) - 1}", float((pc < 4).sum()), None, None,
            "provincias", f"{a0}-{int(a1) - 1}", f"{len(pc)} provincias", ["INE, Censo 2011", "MIVAU, viviendas libres terminadas por provincia"], "hecho", "sin rango", "p9")
    nac = t.dropna(subset=["d_empleo_miles"])
    top5 = nac.nlargest(5, "d_empleo_miles")
    U.hecho("P9-PROV-EMPLEO-FUERA-TOP5", f"Parte del empleo creado {a0}-{e1} fuera de las cinco provincias que más crean", 100 * (1 - top5.d_empleo_miles.sum() / nac.d_empleo_miles.sum()),
            None, None, "% del empleo creado", f"{a0}-{e1}", f"{len(nac)} provincias no selladas", [FU_EPA], "hecho", "sin rango", "p9",
            "cinco provincias: " + ", ".join(top5.cod_prov))
    epa0 = nac.assign(e0=nac.d_empleo_miles / (nac.empleo_crec_pct / 100))   # ocupados de 2015 = aumento / tasa
    U.hecho("P9-PROV-TOP5-PESO-EMPLEO-2015", f"Peso en el empleo de {a0} de las cinco provincias que más empleo crean {a0}-{e1}",
            100 * epa0.loc[top5.index, "e0"].sum() / epa0.e0.sum(), None, None, "% del empleo", a0, f"{len(nac)} provincias no selladas", [FU_EPA], "hecho", "sin rango", "p9",
            "mismas cinco provincias que P9-PROV-EMPLEO-FUERA-TOP5")
    # K36 (equipo rojo, U): conjunto fijo, las cinco provincias con más empleo en 2015 (sin elegir por el resultado)
    fijo = epa0.nlargest(5, "e0")
    U.hecho("P9-PROV-TOP5FIJO-PESO-EMPLEO-2015", f"Peso en el empleo de {a0} de las cinco provincias con más empleo en {a0}", 100 * fijo.e0.sum() / epa0.e0.sum(), None, None,
            "% del empleo", a0, f"{len(nac)} provincias", [FU_EPA], "hecho", "sin rango", "p9", "K36: " + ", ".join(fijo.cod_prov))
    U.hecho("P9-PROV-TOP5FIJO-CUOTA-EMPLEO-NUEVO", f"Parte del empleo creado {a0}-{e1} en las cinco provincias con más empleo en {a0}", 100 * fijo.d_empleo_miles.sum() / nac.d_empleo_miles.sum(),
            None, None, "% del empleo creado", f"{a0}-{e1}", f"{len(nac)} provincias", [FU_EPA], "hecho", "sin rango", "p9", "K36: " + ", ".join(fijo.cod_prov))
    U.hecho("P9-PROV-TOP5FIJO-PESO-EMPLEO-FINAL", f"Peso en el empleo de {e1} de las cinco provincias con más empleo en {a0}", 100 * (fijo.e0 + fijo.d_empleo_miles).sum() / (epa0.e0 + epa0.d_empleo_miles).sum(),
            None, None, "% del empleo", e1, f"{len(nac)} provincias", [FU_EPA], "hecho", "sin rango", "p9", "K36: " + ", ".join(fijo.cod_prov))
    t.attrs["top5"] = list(top5.cod_prov)


# ------------------------------------------------------------------------------------------------ Área de Madrid por municipios
def madrid() -> None:
    m = pd.read_csv(RAIZ / "output" / "v19" / "p5_municipios_area.csv", dtype={"cod_mun": str, "cod_prov": str})
    m["cod_mun"] = m.cod_mun.str.zfill(5)
    m["cod_prov"] = m.cod_prov.str.zfill(2)
    zona = m[m.cod_prov.isin(["28", "19", "45"])].copy()
    zona["pob_crec_pct"] = 100 * (zona.pob_1 / zona.pob_0 - 1)
    zona.loc[zona.pob_0 < 1000, "pob_crec_pct"] = np.nan                 # municipios diminutos: el porcentaje es ruido
    zona["pendientes_por_hogar_nuevo"] = np.where(zona.hog_nuevos_2026_2040 > 50, zona.viviendas_pendientes / zona.hog_nuevos_2026_2040, np.nan)
    reserv = set(zona.loc[zona.excluido, "cod_mun"])
    gm = gpd.read_parquet(GEO / "municipios.parquet")
    gm["cod_mun"] = gm.cod_municipio.astype(str).str.zfill(5)
    gm = gm[gm.cod_mun.isin(zona.cod_mun)]
    g = S.preparar(gm, "EPSG:3035", 250)
    marco = None
    nombres = zona.set_index("cod_mun").nombre
    s = zona.set_index("cod_mun")
    gp = gpd.read_parquet(GEO / "provincias.parquet")
    lim = S.preparar(gp[gp.cod_provincia.astype(str).str.zfill(2).isin(["28", "19", "45"])], "EPSG:3035", 250)
    c = {k: lim[lim.cod_provincia.astype(str).str.zfill(2) == k].geometry.iloc[0].representative_point() for k in ("28", "19", "45")}
    rot = [(c["28"].x - 30_000, c["28"].y + 20_000, "MADRID"), (c["19"].x, c["19"].y, "GUADALAJARA"), (c["45"].x, c["45"].y, "TOLEDO")]
    m1 = S.coropletas(g, "cod_mun", s.pob_crec_pct, [0, 10, 20, 30], S.SECUENCIAL, ["Decrece", "0 a +10 %", "+10 a +20 %", "+20 a +30 %", "Más de +30 %"],
                      nombres, fmt=pct, ancho=470, alto_max=470, reservadas=reserv, marco=marco, rotulos=rot,
                      titulo_leyenda="Crecimiento de la población por municipio, 2015-2025", nota_gris="Excluido de este análisis",
                      nota_nan="Menos de 1.000 habitantes")
    m2 = S.coropletas(g, "cod_mun", s.pendientes_por_hogar_nuevo, [0.5, 1, 2, 4], S.SECUENCIAL,
                      ["Menos de 0,5", "0,5 a 1", "1 a 2", "2 a 4", "Más de 4"], nombres,
                      fmt=lambda v: f"{v:.1f} viviendas previstas por hogar nuevo".replace(".", ","), ancho=470, alto_max=470, reservadas=reserv, marco=marco, rotulos=rot,
                      titulo_leyenda="Viviendas pendientes en el planeamiento (SIU) por hogar nuevo proyectado, 2026-2040",
                      nota_gris="Excluido de este análisis", nota_nan="Menos de 50 hogares nuevos proyectados")
    cols = ["cod_mun", "nombre", "cod_prov", "area", "excluido", "pob_0", "pob_1", "pob_crec_pct", "viviendas_pendientes", "hog_nuevos_2026_2040", "pendientes_por_hogar_nuevo"]
    guardar("madrid_municipios", zona[cols], f'<div class="maps2">{m1}{m2}</div>')
    ok = zona[~zona.excluido]
    mad = ok[ok.cod_mun == "28079"]
    cap_c = float(100 * (mad.pob_1.sum() / mad.pob_0.sum() - 1))
    cor = ok[(ok.cod_prov == "28") & (ok.cod_mun != "28079")]
    cor_c = float(100 * (cor.pob_1.sum() / cor.pob_0.sum() - 1))
    ext = ok[ok.cod_prov.isin(["19", "45"])]
    ext_c = float(100 * (ext.pob_1.sum() / ext.pob_0.sum() - 1))
    fu = ["INE, Padrón continuo (población por municipio)", "MIVAU, Sistema de Información Urbana (viviendas pendientes)", "INE, Proyección de Hogares 2026-2041"]
    for k, v, t_ in (("CAPITAL", cap_c, "Madrid (municipio)"), ("RESTO-PROVINCIA", cor_c, "resto de la provincia de Madrid"), ("GUADALAJARA-TOLEDO", ext_c, "provincias de Guadalajara y Toledo")):
        U.hecho(f"P9-MAD-POB-{k}", f"Crecimiento de la población 2015-2025: {t_}", v, None, None, "%", "2015-2025", t_ + " (municipios no reservados)", fu[:1], "hecho", "sin rango", "p9")
    cap_p = float(mad.viviendas_pendientes.sum() / mad.hog_nuevos_2026_2040.sum())
    U.hecho("P9-MAD-PENDIENTES-CAPITAL", "Viviendas pendientes en el planeamiento por hogar nuevo previsto 2026-2040, Madrid (municipio)", cap_p, None, None,
            "viviendas por hogar nuevo", "2026-2040", "Madrid (municipio)", fu[1:], "calibración", "sin rango", "p9")


# ------------------------------------------------------------------------------------------------ Barrios: alquiler por sección censal
CIUDADES = [("28079", "Madrid"), ("08019", "Barcelona"), ("46250", "València")]


def barrios() -> None:
    d = base("serpavi_alquiler_m2_mediana", "seccion", "A")
    ult = str(d.periodo.max())
    sec = gpd.read_parquet(GEO / "secciones.parquet")
    sec["cod_mun"] = sec.cod_municipio.astype(str).str.zfill(5)
    filas, svgs = [], []
    for cod, nombre in CIUDADES:
        gs = sec[sec.cod_mun == cod]
        v = d[d.territorio_codigo.astype(str).str[:5] == cod]
        w = v.pivot_table(index="territorio_codigo", columns="periodo", values="valor")
        s1 = w.get(ult)
        s0 = w.get("2019")
        t = pd.DataFrame({"cod_seccion": gs.cod_seccion.values})
        t["ciudad"] = nombre
        t["alquiler_m2_" + ult] = t.cod_seccion.map(s1) if s1 is not None else np.nan
        t["alquiler_m2_2019"] = t.cod_seccion.map(s0) if s0 is not None else np.nan
        t["sube_2019_" + ult + "_pct"] = 100 * (t["alquiler_m2_" + ult] / t.alquiler_m2_2019 - 1)
        filas.append(t)
        g = S.preparar(gs, "EPSG:3035", 15)
        cen = g[g.cod_seccion.isin(v.territorio_codigo)].geometry.centroid
        marco = (cen.x.quantile(.01) - 800, cen.y.quantile(.01) - 800, cen.x.quantile(.99) + 800, cen.y.quantile(.99) + 800)
        g = g.clip(marco)
        svgs.append(S.coropletas(g, "cod_seccion", t.set_index("cod_seccion")["alquiler_m2_" + ult], [10, 13, 16, 19], S.SECUENCIAL,
                                 ["Menos de 10 €/m²", "10 a 13", "13 a 16", "16 a 19", "Más de 19 €/m²"], None,
                                 fmt=lambda x: f"{x:.1f} €/m² al mes".replace(".", ","), ancho=300, alto_max=330, marco=marco,
                                 titulo_leyenda=nombre, nota_gris="Pocos contratos o excluida de este análisis", clase_css="map sm"))
        q = t["alquiler_m2_" + ult].dropna()
        if len(q) > 20:
            cid = nombre.upper().replace("È", "E")
            fu_s = ["MIVAU, Sistema Estatal de Referencia del Precio del Alquiler (SERPAVI)"]
            cob = f"{nombre}, {len(q)} secciones con dato"
            U.hecho(f"P9-BARRIOS-{cid}-P90-P10", f"Alquiler mediano por m²: secciones caras (percentil 90) frente a baratas (percentil 10), {nombre}, {ult}",
                    float(q.quantile(.9) / q.quantile(.1)), None, None, "veces", ult, cob, fu_s, "hecho", "sin rango", "p9")
            for k_, qq in (("P10", .1), ("P90", .9)):
                U.hecho(f"P9-BARRIOS-{cid}-{k_}", f"Alquiler mediano por m², percentil {k_[1:]} de las secciones, {nombre}, {ult}", float(q.quantile(qq)), None, None,
                        "€/m² al mes", ult, cob, fu_s, "hecho", "sin rango", "p9")
    t = pd.concat(filas, ignore_index=True)
    leyenda = svgs[0][svgs[0].index('</b>') + 4:]
    svgs = [x[:x.index('<figcaption')] + f'<figcaption class="mley"><b>{n}</b></figcaption></figure>' for x, (_, n) in zip(svgs, CIUDADES)]
    guardar("barrios_alquiler", t, f'<div class="maps3">{"".join(svgs)}</div><div class="mley lg1"><b>Alquiler mediano de los contratos, euros por m² al mes, {ult}</b>{leyenda[:leyenda.rindex("</figcaption>")]}</div>')


# ------------------------------------------------------------------------------------------------ Europa por regiones (NUTS 2)
K32 = RAW / "v19" / "mapas_20261206"
# NUTS 2 de España -> código INE de comunidad (para la guarda v6: Madrid abierta; las demás CCAA selladas, en gris)
NUTS_CCAA = {"ES11": "12", "ES12": "03", "ES13": "06", "ES21": "16", "ES22": "15", "ES23": "17", "ES24": "02", "ES30": "13", "ES41": "07",
             "ES42": "08", "ES43": "11", "ES51": "09", "ES52": "10", "ES53": "04", "ES61": "01", "ES62": "14", "ES63": "18", "ES64": "19", "ES70": "05"}
CAPITALES = {"ES": "ES30", "FR": "FR10", "IT": "ITI4", "PT": "PT17", "AT": "AT13", "BE": "BE10", "CZ": "CZ01", "DK": "DK01", "FI": "FI1B", "HU": "HU11",
             "PL": "PL91", "RO": "RO32", "SK": "SK01", "SE": "SE11", "EL": "EL30", "BG": "BG41", "IE": "IE06", "NL": "NL32", "DE": "DE30"}
FU_LFS = "Eurostat, lfst_r_lfe2emp (empleo por región NUTS 2, EPA europea)"
FU_KIS = "Eurostat, htec_emp_reg2 (empleo en servicios intensivos en conocimiento)"


def _sdmx(f: str, **filtro) -> pd.DataFrame:
    d = pd.read_csv(K32 / f, dtype={"TIME_PERIOD": str})
    for k, v in filtro.items():
        d = d[d[k] == v]
    return d.pivot_table(index="geo", columns="TIME_PERIOD", values="OBS_VALUE", aggfunc="first")


def _sin_sellados_nuts(geo: pd.Index) -> pd.Index:
    """Regiones españolas: solo las CCAA no selladas en v6 (y Madrid, abierta)."""
    es = pd.DataFrame({"geo": [g for g in geo if g in NUTS_CCAA]})
    es["ccaa"] = es.geo.map(NUTS_CCAA)
    ok = set(holdout.excluir_sellados_v6_salvo_abiertas(es, "ccaa", "ccaa").geo)
    return pd.Index([g for g in geo if not (g.startswith("ES") and len(g) == 4) or g in ok])


def europa_regiones() -> dict:
    emp = _sdmx("eurostat_lfst_r_lfe2emp.csv", age="Y15-64")
    kis = _sdmx("eurostat_htec_emp_reg2.csv", nace_r2="KIS", unit="PC_EMP")
    a0, a1 = "2015", str(min(AN_MAX, int(max(c for c in emp.columns if emp[c].notna().sum() > 200))))
    k1 = str(min(AN_MAX, int(max(c for c in kis.columns if kis[c].notna().sum() > 200))))
    pib = _sdmx("eurostat_nama_10r_2gdp.csv", unit="PPS_EU27_2020_HAB")
    p1 = str(min(AN_MAX, int(max(c for c in pib.columns if pib[c].notna().sum() > 200))))
    ue_efta = set(UE27) | {"NO", "CH", "IS", "LI"}
    nuts2 = [g for g in emp.index if len(g) == 4 and not g.endswith("ZZ") and g[:2] in ue_efta]
    validas = _sin_sellados_nuts(pd.Index(nuts2))
    t = pd.DataFrame(index=validas)
    t["empleo_crec_pct"] = 100 * (emp.reindex(validas)[a1] / emp.reindex(validas)[a0] - 1)
    t["kis_pct_empleo"] = kis.reindex(validas)[k1]
    t["pib_hab_ue100"] = 100 * pib.reindex(validas)[p1] / pib.loc["EU27_2020", p1]
    t.index.name = "nuts2"
    t = t.reset_index()
    geo = gpd.read_file(GEO_EU / "nutsrg_2.json").set_crs(3035, allow_override=True)
    geo = geo[geo.id.str[:2].isin(ue_efta)]
    fondo = gpd.read_file(GEO_EU / "cntrg.json").set_crs(3035, allow_override=True)
    nombres = pd.Series(dict(zip(geo.id, geo.na)))
    reserv = {g for g in NUTS_CCAA if g not in set(validas)}
    marco = (2_550_000, 1_380_000, 6_500_000, 5_450_000)
    g = S.preparar(geo, "EPSG:3035", 2500)
    fg = S.preparar(fondo, "EPSG:3035", 3000)
    sp = t.set_index("nuts2")
    rot = [(3_480_000, 2_020_000, "Madrid"), (3_770_000, 2_890_000, "París"), (4_480_000, 2_660_000, "Múnich"), (5_000_000, 3_280_000, "Varsovia")]
    m1 = S.coropletas(g, "id", sp.pib_hab_ue100, [75, 90, 110, 130], S.SECUENCIAL, ["Menos de 75", "75 a 90", "90 a 110 (media)", "110 a 130", "Más de 130"],
                      nombres, fmt=lambda v: f"{v:.0f} (UE = 100)", ancho=470, alto_max=470, fondo=fg, marco=marco, reservadas=reserv, rotulos=rot,
                      titulo_leyenda=f"PIB por habitante en PPA, {p1} (UE-27 = 100)", nota_gris="Sin dato o excluida de este análisis")
    m2 = S.coropletas(g, "id", sp.kis_pct_empleo, [35, 40, 45, 50], S.SECUENCIAL, ["Menos del 35 %", "35 a 40 %", "40 a 45 %", "45 a 50 %", "Más del 50 %"],
                      nombres, fmt=lambda v: f"{v:.0f} % del empleo".replace(".", ","), ancho=470, alto_max=470, fondo=fg, marco=marco, reservadas=reserv, rotulos=rot,
                      titulo_leyenda=f"Empleo en servicios intensivos en conocimiento, {k1}", nota_gris="Sin dato o excluida de este análisis")
    guardar("europa_regiones", t, f'<div class="maps2">{m1}{m2}</div>')
    # Capitales: peso en el empleo de su país en 2015 frente a su parte del empleo creado 2015-a1 (totales nacionales, no sellados)
    filas = []
    for pais, cap in CAPITALES.items():
        if cap not in emp.index or pais not in emp.index:
            continue
        e0, e1_ = emp.loc[pais, a0], emp.loc[pais, a1]
        c0, c1 = emp.loc[cap, a0], emp.loc[cap, a1]
        if any(pd.isna(x) for x in (e0, e1_, c0, c1)) or e1_ - e0 <= 0:
            continue
        filas.append({"pais": pais, "capital": cap, "nombre": nombres.get(cap, cap), "peso_empleo_2015_pct": 100 * c0 / e0,
                      "parte_empleo_creado_pct": 100 * (c1 - c0) / (e1_ - e0), "kis_capital_pct": kis.loc[cap, k1] if cap in kis.index else np.nan,
                      "kis_pais_pct": kis.loc[pais, k1] if pais in kis.index else np.nan})
    cap_t = pd.DataFrame(filas).sort_values("parte_empleo_creado_pct", ascending=False)
    cap_t.to_csv(OUT / "europa_capitales.csv", index=False, float_format="%.4f", lineterminator="\n")
    mas = int((cap_t.parte_empleo_creado_pct > cap_t.peso_empleo_2015_pct).sum())
    es = cap_t.set_index("pais").loc["ES"]
    fu = [FU_LFS]
    U.hecho("P9-EU-CAPITALES-MAS-QUE-SU-PESO", f"Países de la UE (de {len(cap_t)} con dato) en los que la región de la capital se queda más empleo nuevo que su peso, {a0}-{a1}",
            mas, None, None, "países", f"{a0}-{a1}", f"{len(cap_t)} países de la UE con empleo creciente", fu, "hecho", "sin rango", "p9",
            "capital = región NUTS 2 que contiene la capital; empleo 15-64 años")
    U.hecho("P9-EU-MADRID-PESO-EMPLEO", f"Peso de la Comunidad de Madrid en el empleo de España, {a0}", es.peso_empleo_2015_pct, None, None, "%", a0, "Comunidad de Madrid", fu,
            "hecho", "sin rango", "p9")
    U.hecho("P9-EU-MADRID-PARTE-EMPLEO-CREADO", f"Parte del empleo creado en España {a0}-{a1} que está en la Comunidad de Madrid", es.parte_empleo_creado_pct, None, None, "%",
            f"{a0}-{a1}", "Comunidad de Madrid", fu, "hecho", "sin rango", "p9", "Eurostat LFS 15-64 años (la EPA del INE da cifras muy parecidas)")
    U.hecho("P9-EU-MADRID-KIS", f"Empleo en servicios intensivos en conocimiento, Comunidad de Madrid, {k1}", es.kis_capital_pct, None, None, "% del empleo", k1,
            "Comunidad de Madrid", [FU_KIS], "hecho", "sin rango", "p9")
    U.hecho("P9-EU-ESPANA-KIS", f"Empleo en servicios intensivos en conocimiento, España, {k1}", es.kis_pais_pct, None, None, "% del empleo", k1, "España", [FU_KIS],
            "hecho", "sin rango", "p9")
    U.hecho("P9-EU-MADRID-PIB-HAB", f"PIB por habitante en paridad de poder de compra, Comunidad de Madrid, {p1} (UE = 100)", float(sp.loc["ES30", "pib_hab_ue100"]), None, None,
            "índice UE-27 = 100", p1, "Comunidad de Madrid", ["Eurostat, nama_10r_2gdp"], "hecho", "sin rango", "p9")
    return {"a0": a0, "a1": a1, "k1": k1}


# ------------------------------------------------------------------------------------------------ Llegadas netas desde el extranjero: historia y proyección del INE
def flujos() -> None:
    def serie(f, nom):
        d = pd.read_csv(K32 / f)
        return d[d.nombre == nom].set_index("periodo").valor.sort_index()
    em = serie("ine_24309_em_saldo_exterior_nacionalidad_nacimiento.csv", "Total. Saldo de migración con el extranjero. Total Nacional. Total.")
    emcr = serie("ine_69758_emcr_saldos_nacionalidad.csv", "Total. Ambos sexos. Saldo exterior. Dato base.")
    im = serie("ine_36776_prop_flujos_inmigracion_lugar_nacimiento.csv",
               "Total. Total. Total Nacional. Hipótesis nacional de evolución demográfica. Todas las edades. Flujo de inmigraciones procedentes del extranjero.")
    eg = serie("ine_36777_prop_flujos_emigracion_lugar_nacimiento.csv",
               "Total. Total. Total Nacional. Hipótesis nacional de evolución demográfica. Flujo de emigraciones con destino el extranjero.")
    obs = pd.concat([em[em.index <= 2020], emcr[emcr.index <= AN_MAX]])           # EM hasta 2020; EMCR desde 2021 (2021 está en las dos: se usa EMCR)
    proy = (im - eg).dropna()
    t = pd.DataFrame({"anio": list(obs.index) + list(proy.index), "saldo_exterior": list(obs.values) + list(proy.values),
                      "tipo": ["observado (EM)" if a <= 2020 else "observado (EMCR)" for a in obs.index] + ["proyección INE 2026-2075"] * len(proy)})
    t.to_csv(OUT / "flujos_exterior.csv", index=False, float_format="%.1f", lineterminator="\n")
    fu_o = ["INE, Estadística de Migraciones (2008-2020) y Estadística de Migraciones y Cambios de Residencia (2021-)"]
    fu_p = ["INE, Proyecciones de Población 2026-2075 (tablas 36776 y 36777)"]
    ult = int(obs.index.max())
    media = float(obs.loc[ult - 3:ult].mean())
    U.hecho("P9-FLUJO-MEDIA-RECIENTE", f"Llegadas netas desde el extranjero, media anual {ult - 3}-{ult}", media, None, None, "personas al año", f"{ult - 3}-{ult}", "España", fu_o,
            "hecho", "sin rango", "p9")
    for a0, a1 in ((2008, 2013), (2014, 2019)):   # K34: la misma serie para los ciclos de la pág. de ciclos (revisión independiente)
        U.hecho(f"P9-FLUJO-MEDIA-{a0}-{a1}", f"Llegadas netas desde el extranjero, media anual {a0}-{a1}", float(obs.loc[a0:a1].mean()), None, None, "personas al año",
                f"{a0}-{a1}", "España", fu_o, "hecho", "sin rango", "p9")
    U.hecho("P9-FLUJO-MINIMO-CRISIS", "Llegadas netas desde el extranjero en el peor año de la crisis de 2008-2014", float(obs.loc[2008:2015].min()), None, None, "personas",
            str(int(obs.loc[2008:2015].idxmin())), "España", fu_o, "hecho", "sin rango", "p9", "negativo: se fueron más de las que llegaron")
    for a in (2026, 2030, 2035, 2040):
        U.hecho(f"P9-FLUJO-PROY-{a}", f"Llegadas netas desde el extranjero en la proyección del INE, {a}", float(proy.loc[a]), None, None, "personas", str(a), "España", fu_p,
                "calibración", "sin rango", "p9", "supuesto del INE, no previsión")
    mitad = int(proy[proy <= proy.iloc[0] / 2].index.min()) if (proy <= proy.iloc[0] / 2).any() else None
    if mitad:
        U.hecho("P9-FLUJO-PROY-ANIO-MITAD", "Primer año en que la proyección del INE deja las llegadas netas en la mitad de las de 2026", mitad, None, None, "año", str(mitad), "España",
                fu_p, "calibración", "sin rango", "p9", "supuesto del INE, no previsión")


def seccion_informe(nuevos: list[dict]) -> None:
    """Sección P9 de output/v19/informe.md (después de P8; sustituye la anterior)."""
    L = ["", '<a id="p9"></a>', "## P9. Mapas y cifras del informe ejecutivo para lectores no economistas (K32, 2026-12-06)", "",
         "Descriptivo (C4), sin estimación. Mapas de Europa (países y regiones NUTS 2), de España por provincias, del área de Madrid por municipios y de los "
         "barrios de Madrid, Barcelona y València (secciones censales), y la serie de llegadas netas desde el extranjero con la proyección del INE. "
         "Provincias y comunidades selladas en v6 en gris rayado (Madrid abierta, K31); municipios y distritos sellados en V15 y V16 también. "
         "Topes de V18 abiertos en K31 (año máximo " + str(AN_MAX) + "). La proyección del INE es un supuesto, no una previsión. Tablas en output/v19/mapas/.", ""]
    for x in nuevos:
        v = x["valor"]
        rango = f" (de {x['min']} a {x['max']})" if x.get("min") is not None and x.get("max") is not None else ""
        L.append(f"- {x['id']}: {x['indicador']}: {v} {x['unidad']}{rango}.")
    inf = (RAIZ / "output" / "v19" / "informe.md").read_text(encoding="utf-8")
    cuerpo, lim = (inf.split("\n## Límites", 1) + [""])[:2]
    cuerpo = cuerpo.split('\n<a id="p9"></a>')[0].rstrip("\n")
    (RAIZ / "output" / "v19" / "informe.md").write_text(cuerpo + "\n".join(L) + "\n\n## Límites" + (lim if lim else "\n"), encoding="utf-8")


def main() -> int:
    U.HECHOS.clear()
    europa()
    europa_regiones()
    flujos()
    t = provincias()
    mapa_provincias(t)
    hechos_provincias(t)
    madrid()
    barrios()
    nuevos = list(U.HECHOS)
    ruta = RAIZ / "output" / "v19" / "hechos.json"
    h = [x for x in json.loads(ruta.read_text(encoding="utf-8")) if not x["id"].startswith("V19-P9-")]
    ruta.write_text(json.dumps(h + nuevos, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    seccion_informe(nuevos)
    print(f"mapas: {len(list(OUT.glob('*.svg.html')))} mapas, {len(nuevos)} cifras V19-P9-*")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
