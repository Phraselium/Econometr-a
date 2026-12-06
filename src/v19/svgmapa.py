"""V19 K32 · Dibujo de mapas coropléticos en SVG para el informe ejecutivo (sin datos: solo geometría y color).

Cada mapa es un <svg> autocontenido: un <path> por unidad con su <title> (nombre y valor al pasar el ratón), leyenda de clases,
gris rayado para las unidades sin dato o reservadas para la validación del proyecto y, en España, Canarias en un recuadro.
Determinista: las clases las fija quien llama; la simplificación usa una tolerancia fija en metros.
"""
from __future__ import annotations

import html

import geopandas as gpd
import numpy as np
import pandas as pd
from shapely.affinity import translate
from shapely.geometry import MultiPolygon, Polygon

ALCANCE_TERRITORIAL = "sin lectura de datos"   # solo dibuja lo que recibe (guarda de fuga v6 de check_v17)

# Rampa secuencial de un solo tono (claro -> oscuro) en la paleta del informe y par divergente con gris neutro en el centro
SECUENCIAL = ["#E3EEF7", "#B5D3EA", "#6FA9D6", "#2A73B3", "#0A2240"]
DIVERGENTE = ["#B4462E", "#E3A08A", "#E6E8EB", "#8DB8DF", "#1F5C99"]
GRIS = "#C9CED5"
SIN_DATO = "#F6F7F9"
PUNTOS = "#7D8896"                     # punteado para una categoría sin valor propia (p. ej., población decreciente)
_N = [0]   # contador de mapas (ids de patrón únicos y deterministas)


def _anillo(coords, f) -> str:
    pts = [f(x, y) for x, y in coords]
    return "M" + "L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + "Z"


def _path(geom, f) -> str:
    polys = geom.geoms if isinstance(geom, MultiPolygon) else [geom] if isinstance(geom, Polygon) else []
    out = []
    for p in polys:
        if p.is_empty:
            continue
        out.append(_anillo(p.exterior.coords, f))
        out.extend(_anillo(i.coords, f) for i in p.interiors)
    return "".join(out)


def preparar(gdf: gpd.GeoDataFrame, crs: str = "EPSG:3035", tolerancia: float = 800.0, canarias: str | None = None) -> gpd.GeoDataFrame:
    """Proyecta y simplifica. canarias: nombre de la columna con el código de provincia; si se da, mueve 35 y 38 a un recuadro."""
    g = gdf.to_crs(crs).copy()
    if canarias is not None:
        cod = g[canarias].astype(str).str.zfill(2)
        es_can = cod.isin(["35", "38"])
        if es_can.any():
            ali = g[cod == "03"].total_bounds if (cod == "03").any() else g[~es_can].total_bounds   # recuadro en el mar, al sur de Baleares
            alm = g[cod == "04"].total_bounds if (cod == "04").any() else g[~es_can].total_bounds
            can = g[es_can].total_bounds
            dx = (ali[2] + 40_000) - can[0]
            dy = (alm[1] - 30_000) - can[1]
            g.loc[es_can, "geometry"] = g.loc[es_can, "geometry"].apply(lambda x: translate(x, dx, dy))
            g.attrs["recuadro"] = tuple(np.array(g[es_can].total_bounds) + [-15000, -15000, 15000, 15000])
    g["geometry"] = g.geometry.simplify(tolerancia, preserve_topology=True)
    return g


def clases(v: pd.Series, cortes: list[float]) -> pd.Series:
    """Índice de clase (0..len(cortes)) de cada valor; NaN se queda en NaN."""
    return v.apply(lambda x: np.nan if pd.isna(x) else int(np.searchsorted(cortes, x, side="right")))


def coropletas(g: gpd.GeoDataFrame, id_col: str, valores: pd.Series, cortes: list[float], colores: list[str], etiquetas: list[str],
               nombres: pd.Series | None = None, fmt=lambda v: f"{v:.1f}", ancho: int = 520, alto_max: int = 520, fondo: gpd.GeoDataFrame | None = None,
               reservadas: set | None = None, rotulos: list[tuple] | None = None, titulo_leyenda: str = "", nota_gris: str = "Sin dato o excluida de este análisis",
               marco: tuple | None = None, clase_css: str = "map", nota_nan: str | None = None, aparte: tuple | None = None) -> str:
    """SVG coroplético. valores indexado por id_col. reservadas: ids que se pintan en gris rayado aunque tengan valor.
    rotulos: (x_proj, y_proj, texto). marco: (xmin, ymin, xmax, ymax) en coordenadas proyectadas para recortar la vista.
    aparte: (ids, etiqueta, color) para una categoría propia sin valor (p. ej., población decreciente), distinta de «sin dato» (nota_nan)."""
    assert len(colores) == len(cortes) + 1 == len(etiquetas)
    b = marco or tuple(g.total_bounds)
    w_, h_ = b[2] - b[0], b[3] - b[1]
    esc = ancho / w_
    alto = min(alto_max, int(h_ * esc))
    if h_ * esc > alto_max:
        esc = alto_max / h_
    ancho_r = int(w_ * esc)
    f = lambda x, y: ((x - b[0]) * esc, (b[3] - y) * esc)   # noqa: E731
    _N[0] += 1
    uid = _N[0]
    partes = [f'<svg class="{clase_css}" viewBox="0 0 {ancho_r} {alto}" role="img" xmlns="http://www.w3.org/2000/svg">',
              f'<defs><pattern id="r{uid}" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
              f'<rect width="6" height="6" fill="{GRIS}"/><line x1="0" y1="0" x2="0" y2="6" stroke="#fff" stroke-width="2"/></pattern>'
              f'<pattern id="p{uid}" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="5" height="5" fill="#fff"/>'
              f'<circle cx="2.5" cy="2.5" r="1.1" fill="{PUNTOS}"/></pattern></defs>']
    if fondo is not None:
        for geom in fondo.geometry:
            d = _path(geom, f)
            if d:
                partes.append(f'<path d="{d}" fill="#EEF1F4" stroke="#fff" stroke-width=".6"/>')
    cl = clases(valores.reindex(g[id_col]).reset_index(drop=True), cortes)
    reservadas = reservadas or set()
    usa_gris = False                     # revisión del autor (pág. 13): la leyenda «excluida» solo si alguna unidad lo está
    for i, (idx, fila) in enumerate(g.iterrows()):
        k = fila[id_col]
        d = _path(fila.geometry, f)
        if not d:
            continue
        v = valores.get(k, np.nan)
        nom = nombres.get(k, k) if nombres is not None else k
        if aparte is not None and k not in reservadas and k in aparte[0]:
            fill, tip = (f"url(#p{uid})" if aparte[2] == "puntos" else aparte[2]), f"{nom}: {aparte[1].lower()}"
        elif nota_nan is not None and k not in reservadas and pd.isna(cl.iloc[i]):
            fill, tip = SIN_DATO, f"{nom}: {nota_nan.lower()}"
        elif k in reservadas or pd.isna(cl.iloc[i]):
            fill, tip = f"url(#r{uid})", f"{nom}: {nota_gris.lower()}"
            usa_gris = True
        else:
            fill, tip = colores[int(cl.iloc[i])], f"{nom}: {fmt(v)}"
        trazo = "#B8C0CA" if fill.startswith("url(#p") else "#D5DAE0" if fill == SIN_DATO else "#fff"
        partes.append(f'<path d="{d}" fill="{fill}" stroke="{trazo}" stroke-width=".5"><title>{html.escape(str(tip))}</title></path>')
    if "recuadro" in g.attrs:
        r = g.attrs["recuadro"]
        (x0, y1), (x1, y0) = f(r[0], r[1]), f(r[2], r[3])
        partes.append(f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{x1 - x0:.1f}" height="{y1 - y0:.1f}" fill="none" stroke="#9AA6B4" stroke-width=".8"/>')
    fs = max(11.0, ancho_r / 36)          # tamaño en unidades del viewBox: legible aunque el mapa se imprima reducido
    for x, y, t in rotulos or []:
        px, py = f(x, y)
        # etiqueta sobre un fondo blanco opaco (se lee sobre cualquier color y en cualquier visor de PDF; sin paint-order)
        wr = 0.62 * fs * len(t) + fs * 0.9
        partes.append(f'<rect x="{px - wr / 2:.1f}" y="{py - fs * 0.95:.1f}" width="{wr:.1f}" height="{fs * 1.35:.1f}" rx="{fs * 0.3:.1f}" '
                      f'fill="#fff" fill-opacity=".92" stroke="#0A2240" stroke-width=".6"/>'
                      f'<text x="{px:.1f}" y="{py:.1f}" class="mrot" style="font-size:{fs:.1f}px">{html.escape(t)}</text>')
    partes.append("</svg>")
    ley = "".join(f'<span><i style="background:{c}"></i>{html.escape(e)}</span>' for c, e in zip(colores, etiquetas))
    if aparte is not None:
        mp = (f'<svg class="rs" width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><rect width="14" height="14" fill="#fff" stroke="#D5DAE0"/>'
              + "".join(f'<circle cx="{x + 2.5}" cy="{y + 2.5}" r="1.1" fill="{PUNTOS}"/>' for x in (0, 4.5, 9) for y in (0, 4.5, 9)) + "</svg>"
              if aparte[2] == "puntos" else f'<i style="background:{aparte[2]};outline:1px solid #D5DAE0"></i>')
        ley += f'<span>{mp}{html.escape(aparte[1])}</span>'
    if nota_nan is not None and (aparte is None or any(pd.isna(v) and k not in reservadas and k not in aparte[0]
                                                       for k, v in zip(g[id_col], cl))):
        ley += f'<span><i style="background:{SIN_DATO};outline:1px solid #D5DAE0"></i>{html.escape(nota_nan)}</span>'
    # muestra rayada como SVG (los degradados CSS se ven mal en algunos visores de PDF)
    rs = (f'<svg class="rs" width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><rect width="14" height="14" fill="{GRIS}"/>'
          + "".join(f'<line x1="{k}" y1="14" x2="{k + 14}" y2="0" stroke="#fff" stroke-width="1.6"/>' for k in range(-14, 14, 4)) + "</svg>")
    if usa_gris:
        ley += f'<span>{rs}{html.escape(nota_gris)}</span>'
    tl = f"<b>{html.escape(titulo_leyenda)}</b>" if titulo_leyenda else ""
    return f'<figure class="mapa">{"".join(partes)}<figcaption class="mley">{tl}{ley}</figcaption></figure>'
