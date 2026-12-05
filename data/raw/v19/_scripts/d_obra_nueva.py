"""V19.2 · d. obra_nueva: MIVAU, Boletín Estadístico, valor tasado de la vivienda (tablas 35xxxxxx).

El Boletín Online antiguo (apps.fomento.gob.es/BoletinOnline2/sedal) devuelve 503; los mismos XLS se sirven
hoy desde https://cdn.transportes.gob.es/estadistica/BoletinOnline2/<tabla>.xls (enlazados desde
https://boletinestadistico.transportes.gob.es/2?nivel=2&orden=35000000 y desde la página de valor tasado del MIVAU).

AVISO: la serie por antigüedad publicada distingue «hasta CINCO años» y «más de CINCO años» (desde 2010);
no existe en la fuente vigente el corte de dos años. Se guarda tal cual y se dice.

Salida: XLS originales + CSV largo valor_tasado_largo.csv
  (periodo, territorio, nivel, codigo_ine, serie, valor) en euros/m2.
"""
import re
import sys
import unicodedata
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _comun import LIC_ESP, RAIZ, descargar, registrar  # noqa: E402

FAM = "obra_nueva"
CDN = "https://cdn.transportes.gob.es/estadistica/BoletinOnline2/{}.xls"
ED = "MIVAU, Boletín Estadístico en línea, valor tasado de la vivienda (fichero guardado por el MIVAU el 15-09-2026, hasta 2026T2)"
TABLAS = {
    "35101000": ("vt_libre_total", "Tabla 1. Valor tasado medio de vivienda libre (total), por CCAA y provincia"),
    "35101500": ("vt_libre_hasta_5_anios", "Tabla 1.1. Vivienda libre hasta cinco años de antigüedad"),
    "35102000": ("vt_libre_mas_5_anios", "Tabla 1.2. Vivienda libre con más de cinco años de antigüedad"),
    "35102500": ("vt_protegida", "Tabla 2. Vivienda protegida"),
    "35103000": ("tasaciones", "Tabla 3. Número de tasaciones"),
    "35103500": ("vt_libre_municipios_25000", "Tabla 4. Vivienda libre, municipios de más de 25.000 habitantes"),
}

PROV = {  # nombre normalizado -> código INE de provincia
    "almeria": "04", "cadiz": "11", "cordoba": "14", "granada": "18", "huelva": "21", "jaen": "23", "malaga": "29",
    "sevilla": "41", "huesca": "22", "teruel": "44", "zaragoza": "50", "asturias": "33", "balears": "07",
    "baleares": "07", "palmas": "35", "santacruzdetenerife": "38", "cantabria": "39", "avila": "05", "burgos": "09",
    "leon": "24", "palencia": "34", "salamanca": "37", "segovia": "40", "soria": "42", "valladolid": "47",
    "zamora": "49", "albacete": "02", "ciudadreal": "13", "cuenca": "16", "guadalajara": "19", "toledo": "45",
    "barcelona": "08", "girona": "17", "lleida": "25", "tarragona": "43", "alicante": "03", "castellon": "12",
    "valencia": "46", "badajoz": "06", "caceres": "10", "coruna": "15", "lugo": "27", "ourense": "32",
    "pontevedra": "36", "madrid": "28", "murcia": "30", "navarra": "31", "araba": "01", "alava": "01",
    "gipuzkoa": "20", "bizkaia": "48", "rioja": "26", "ceuta": "51", "melilla": "52",
}
UNIPROV = {"asturias", "cantabria", "madrid", "murcia", "navarra", "rioja"}
CCAA = ("andalucia", "aragon", "asturias", "balears", "illesbalears", "baleares", "canarias", "cantabria",
        "castillayleon", "castillalamancha", "castillalamancha", "cataluna", "comunitatvalenciana",
        "comunidadvalenciana", "extremadura", "galicia", "madrid", "murcia", "navarra", "paisvasco", "rioja",
        "ceutaymelilla")
MUN_ALIAS = {  # nombre en el boletín -> código INE (casos que el casado automático no resuelve)
    "Alcoy/Alcoi": "03009", "Alicante/Alacant": "03014", "Almazora/Almassora": "12009", "Benicarló": "12027",
    "Calpe/Calp": "03047", "Elche/Elx": "03065", "Jávea/Xábia": "03082", "Villajoyosa/Vila Joiosa (La)": "03139",
    "Vitoria": "01059", "Santa Coloma Gramanet": "08245", "Villarreal/Vila-real": "12135",
    "Azuqueca de Henares": "19046", "Ames": "15002", "Puerto de Santa María": "11027", "Córdoba": "14021",
    "Lucena": "14038", "Puente Génil": "14056", "Almuñecar": "18017", "San Sebastián/Donostia": "20069",
    "Illescas": "45081", "Mahón": "07032", "Palma de Mallorca": "07040", "Santa Eulalia del Río": "07054",
    "Cangas": "36008", "Arona": "38006", "Candelaria": "38011", "Granadilla de Abona": "38017",
    "Orotava (La)": "38026", "Puerto de la Cruz": "38028", "Realejos (Los)": "38031",
    "San Cristóbal Laguna": "38023", "Santa Cruz deTenerife": "38038", "Sagunto/Sagunt": "46220",
    "Valladolid": "47186",
}


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", lambda m: m.group(0).strip("()"), s)
    return re.sub(r"[^a-z]", "", s)


def cod_prov(nombre: str) -> str | None:
    n = norm(nombre)
    for k in ("illesbalears", "balears", "baleares"):
        if k in n:
            return "07"
    if n.startswith("palmas") or n.startswith("laspalmas"):
        return "35"
    if "santacruz" in n:
        return "38"
    for k, v in PROV.items():
        if n == k or n.startswith(k) or n.endswith(k):
            return v
    return None


def a_num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def provinciales(path: Path, serie: str) -> list[dict]:
    filas = []
    for _, h in pd.read_excel(path, sheet_name=None, header=None).items():
        hdr = next(i for i in range(30) if h.iloc[i].astype(str).str.contains(r"A.o [12]\d{3}", regex=True).any())
        anios, act = {}, None
        for j, v in h.iloc[hdr].items():
            m = re.search(r"([12]\d{3})", str(v))
            if m:
                act = int(m.group(1))
            elif isinstance(v, str) and v.strip():
                act = None  # columnas de variación
            anios[j] = act
        qrow = h.iloc[hdr + 2]
        cols = [(j, anios[j], int(re.match(r"\s*(\d)", str(qrow[j])).group(1)))
                for j in h.columns if anios.get(j) and re.match(r"\s*[1-4]", str(qrow[j]))]
        for i in range(hdr + 3, len(h)):
            nombre = h.iat[i, 1]
            if not isinstance(nombre, str) or not nombre.strip() or nombre.strip().startswith(("(", "Fuente", "Nota")):
                continue
            t = nombre.strip()
            n = norm(t)
            if n.startswith("totalnacional"):
                nivel, cod = "nacional", "00"
            elif any(n.startswith(c) for c in CCAA) and not (n.startswith("ceuta") and n != "ceutaymelilla"):
                nivel, cod = "ccaa", ""
                if any(n.startswith(u) for u in UNIPROV) or n.startswith(("balears", "illesbalears", "baleares")):
                    nivel, cod = "ccaa_uniprovincial", cod_prov(t)
            else:
                nivel, cod = "provincia", cod_prov(t)
            for j, a, q in cols:
                filas.append({"periodo": f"{a}T{q}", "territorio": t, "nivel": nivel, "codigo_ine": cod or "",
                              "serie": serie, "valor": a_num(h.iat[i, j])})
    return filas


def municipales(path: Path) -> list[dict]:
    dic = pd.read_excel(RAIZ.parents[1] / "raw" / "ine_diccionario_municipios_2026.xlsx", header=1, dtype=str)
    dic["cod"] = dic.CPRO.str.zfill(2) + dic.CMUN.str.zfill(3)

    def variantes(nombre: str) -> set[str]:
        out = {norm(nombre)}
        for parte in re.split(r"[/]", nombre):
            p = parte.strip()
            m = re.match(r"^(.*),\s*(\w+)$", p)  # «Coruña, A» -> «A Coruña»
            if m:
                out.add(norm(m.group(2) + m.group(1)))
            out.add(norm(p))
        return out

    idx = {}
    for _, r in dic.iterrows():
        for v in variantes(r.NOMBRE):
            idx.setdefault((r.CPRO.zfill(2), v), r.cod)
    filas, sin = [], set()
    for hoja, h in pd.read_excel(path, sheet_name=None, header=None).items():
        m = re.match(r"\s*T(\d)A(\d{4})", hoja)
        if not m:
            continue
        periodo = f"{m.group(2)}T{m.group(1)}"
        ini = next(i for i in range(40) if "Provincia" in h.iloc[i].astype(str).tolist())
        con_antig = "cinco" in " ".join(map(str, h.iloc[ini:ini + 3].values.ravel())).lower()
        prov = None
        for i in range(ini + 1, len(h)):
            p, mu = h.iat[i, 1], h.iat[i, 2]
            if isinstance(p, str) and p.strip():
                prov = p.strip()
            if not isinstance(mu, str) or not mu.strip():
                continue
            t = mu.strip()
            cp = cod_prov(prov) if prov else None
            n = norm(t)
            n2 = norm(re.sub(r"^(.*)\s*\((\w+)\)$", r"\2 \1", t))
            cod = MUN_ALIAS.get(t) or idx.get((cp, n)) or idx.get((cp, n2)) or ""
            if not cod:
                sin.add((prov, t))
            if con_antig:
                pares = [("vt_libre_hasta_5_anios", 3), ("vt_libre_mas_5_anios", 4), ("vt_libre_total", 5)]
            else:  # 2005-2009: valor medio total y número de tasaciones
                pares = [("vt_libre_total", 3), ("tasaciones", 5)]
            for s_, j in pares:
                filas.append({"periodo": periodo, "territorio": t, "nivel": "municipio", "codigo_ine": cod,
                              "serie": s_, "valor": a_num(h.iat[i, j])})
    print("municipios sin código INE (nombre no casado):", len(sin), sorted(sin)[:40])
    return filas


def main() -> None:
    filas = []
    for tabla, (serie, desc) in TABLAS.items():
        p = descargar(FAM, f"{tabla}.xls", CDN.format(tabla), ED, LIC_ESP, desc)
        if tabla == "35103500":
            filas += municipales(p)
        else:
            filas += provinciales(p, serie)
    descargar(FAM, "VDP006_01.csv", "https://cdn.mivau.gob.es/portal-web-mivau/Datos_MIVAU/CSV/VDP006_01.csv",
              "MIVAU, datos abiertos (datos.gob.es e05233601-valor-tasado-de-la-vivienda, modificado 17-09-2026)",
              LIC_ESP, "Valor tasado por provincia y régimen (libre/protegida), 1995-; sin corte por antigüedad")
    d = pd.DataFrame(filas).dropna(subset=["valor"])
    d = d.drop_duplicates(["periodo", "territorio", "nivel", "codigo_ine", "serie"])
    d = d.sort_values(["serie", "nivel", "codigo_ine", "territorio", "periodo"])
    dest = RAIZ / FAM / "valor_tasado_largo.csv"
    d.to_csv(dest, index=False, lineterminator="\n")
    registrar(FAM, dest, CDN.format("<tabla>"), ED, LIC_ESP,
              "Derivado de los XLS 351xxxxx: periodo, territorio, nivel, codigo_ine, serie, valor (euros/m2; "
              "tasaciones en número). Antigüedad: corte de CINCO años, no de dos (la fuente no publica el de dos)")
    print(d.groupby(["serie", "nivel"]).agg(n=("valor", "size"), desde=("periodo", "min"), hasta=("periodo", "max")))
    print("sin código:", (d.codigo_ine == "").sum(), "de", len(d))


if __name__ == "__main__":
    main()
