"""V18 · Sellado para la fase 4: topes de entrenamiento y filtro territorial (adenda 1.4 y 1.5; docs/v18/sellado_v18.json).

- `tope(variable, nivel, frecuencia)`: último periodo de entrenamiento de V18 según docs/v18/sellado_v18.json (src/v18/f3_sellado.py).
- `filtrar(df, columna_codigo, nivel, columna_periodo, variable, frecuencia)`: devuelve df sin
  1. las unidades selladas en v6 (holdout.excluir_sellados_v6: 8 CCAA, 11 provincias y sus municipios, distritos y secciones);
  2. las unidades de los bloques espaciales de V15 y V16 (municipios, distritos y, por su distrito, secciones; listas del manifiesto);
  3. los periodos posteriores al tope de la variable en ese nivel y frecuencia, y las ediciones posteriores a su edición máxima
     (regla g), si df tiene la columna «edicion»; y las filas marcadas `muestra_sellada_v6`, si existe la columna.
  Error si la variable|nivel|frecuencia no está en sellado_v18.json (una variable nueva se añade a la tabla de f3_sellado.py y se
  regenera el manifiesto, cuyo valor fija la regla), si la combinación está sellada entera (regla d), si su tope está pendiente
  (datos posteriores a la etiqueta) o si los periodos de df no tienen el formato de la frecuencia.

Nunca abre data/sealed ni ejecuta sellar_* o evaluate_*. Los totales municipales de las ciudades con distritos sellados quedan en
entrenamiento (fuga declarada, adenda 1.5): `municipios_con_distritos_sellados()` da la lista para la variante sin ellos.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "src"))
import holdout  # noqa: E402

MANIFIESTO = RAIZ / "docs" / "v18" / "sellado_v18.json"
PATRON = {"A": r"^\d{4}$", "T": r"^\d{4}T[1-4]$", "M": r"^\d{4}-\d{2}$", "D": r"^\d{4}-\d{2}-\d{2}$"}
SIN_TERRITORIO = {"nacional", "pais", "zona_euro", "agregado_ue"}
ANCHO = {"municipio": 5, "distrito": 7, "seccion": 10}
_CACHE: dict[str, dict] = {}


def cargar(manifiesto: dict | str | Path | None = None) -> dict:
    """El manifiesto de V18 (por defecto docs/v18/sellado_v18.json); acepta un dict ya cargado (tests)."""
    if isinstance(manifiesto, dict):
        return manifiesto
    ruta = Path(manifiesto) if manifiesto else MANIFIESTO
    clave = str(ruta.resolve())
    if clave not in _CACHE:
        if not ruta.exists():
            raise FileNotFoundError(f"Falta {ruta}: genérelo con python3 src/v18/f3_sellado.py (después de la etiqueta, antes de estimar)")
        _CACHE[clave] = json.loads(ruta.read_text(encoding="utf-8"))
    return _CACHE[clave]


def entrada(variable: str, nivel: str, frecuencia: str, manifiesto: dict | str | Path | None = None) -> dict:
    man = cargar(manifiesto)
    k = f"{variable}|{nivel}|{frecuencia}"
    if k not in man["topes"]:
        raise KeyError(f"{k} no está en sellado_v18.json: añádala a la tabla de src/v18/f3_sellado.py y regenere el manifiesto antes de usarla")
    return man["topes"][k]


def _corte(manifiesto) -> dict:
    """La apertura del corte (V19 K31) solo se aplica con el manifiesto por defecto, nunca a manifiestos de prueba."""
    if manifiesto is None:
        return holdout.apertura_corte()
    if isinstance(manifiesto, dict) and manifiesto.get("etiqueta", {}).get("nombre") == "plan-replicacion-v18":   # el real o una copia ampliada
        return holdout.apertura_corte()
    return {}


def tope_abierto(t: str, frecuencia: str, corte: dict) -> str:
    """V19 K31: tope tras la apertura del corte (docs/v19/apertura_corte.json): el corte nuevo de la frecuencia, nunca por debajo del
    tope de V18. Fechas únicas (D) de un corte declarado no cambian salvo que el corte nuevo de D sea posterior."""
    nuevo = corte.get("tope_nuevo", {}).get(frecuencia)
    return max(str(t), str(nuevo)) if nuevo else str(t)


def tope(variable: str, nivel: str, frecuencia: str, manifiesto: dict | str | Path | None = None) -> str:
    """Último periodo de entrenamiento (incluido) de variable|nivel|frecuencia. Con el corte abierto por el autor (V19 K31) y el
    manifiesto por defecto, el tope sube al corte nuevo de la frecuencia (docs/v19/apertura_corte.json)."""
    e = entrada(variable, nivel, frecuencia, manifiesto)
    if e.get("sellada_entera"):
        raise PermissionError(f"{variable}|{nivel}|{frecuencia} está sellada entera (regla {e.get('regla')}): no se usa en V18")
    if not e.get("tope"):
        raise PermissionError(f"{variable}|{nivel}|{frecuencia}: tope pendiente ({e.get('fuente_clave', '')})")
    corte = _corte(manifiesto if manifiesto is not None else None)
    if corte and frecuencia != "D":
        return tope_abierto(str(e["tope"]), frecuencia, corte)
    return str(e["tope"])


def _lista(man: dict, nivel: str, bloque: str) -> set[str]:
    return set(man["unidades_excluidas"].get(nivel, {}).get(bloque, {}).get("unidades", []))


def municipios_con_distritos_sellados(manifiesto: dict | str | Path | None = None) -> set[str]:
    return set(cargar(manifiesto)["unidades_excluidas"]["fuga_declarada"]["municipios_con_distritos_sellados"])


APERTURA_MODELOS_V15_V16 = RAIZ / "docs" / "v19" / "apertura_modelos_v15_v16.json"   # V19 K37: orden del autor del 2026-12-06


def v15_v16_abiertos_modelos() -> bool:
    """V19 K37: el autor abrió los bloques sellados de V15 y V16 también para los modelos (las preguntas de V16 pendientes de
    evaluación sellada pasan a C4 definitiva). Con V19_SIN_CORTE=1 se reproduce V18 con los bloques excluidos."""
    return APERTURA_MODELOS_V15_V16.exists() and os.environ.get("V19_SIN_CORTE") != "1"


def mascara_v15_v16(codigo: pd.Series, nivel: str, manifiesto: dict | str | Path | None = None) -> pd.Series:
    """True si la unidad está en un bloque espacial sellado de V15 o V16 (municipios; distritos; secciones por su distrito).
    Vacía (ninguna unidad fuera) si el autor abrió los bloques para los modelos (K37) y no se pide reproducir V18; un manifiesto
    pasado explícitamente (pruebas) mantiene la regla original."""
    if manifiesto is None and v15_v16_abiertos_modelos():
        return pd.Series(False, index=codigo.index)
    man = cargar(manifiesto)
    c = codigo.astype(str).str.strip()
    if nivel == "municipio":
        return c.str.zfill(5).isin(_lista(man, "municipio", "v15") | _lista(man, "municipio", "v16"))
    if nivel in ("distrito", "seccion"):
        dist = _lista(man, "distrito", "v15") | _lista(man, "distrito", "v16")
        return c.str.zfill(ANCHO[nivel]).str[:7].isin(dist)
    return pd.Series(False, index=codigo.index)


APERTURA_V15_V16 = RAIZ / "docs" / "v19" / "apertura_municipios_v15_v16.json"   # V19 K34: orden del autor del 2026-12-06


def v15_v16_abiertos_descriptivo() -> bool:
    """V19 K34: el autor abrió los municipios y distritos de los bloques sellados de V15 y V16 para las cifras descriptivas (C4) del
    informe ejecutivo. Las estimaciones y evaluaciones de V15, V16 y V18 siguen usando mascara_v15_v16 y filtrar sin cambios."""
    return APERTURA_V15_V16.exists()


def mascara_v15_v16_descriptiva(codigo: pd.Series, nivel: str) -> pd.Series:
    """Como mascara_v15_v16, pero vacía (ninguna unidad fuera) si el autor abrió los bloques para lo descriptivo (K34)."""
    if v15_v16_abiertos_descriptivo():
        return pd.Series(False, index=codigo.index)
    return mascara_v15_v16(codigo, nivel)


def _territorio(df: pd.DataFrame, col: str, nivel: str, man: dict, abiertos: bool = False) -> pd.DataFrame:
    if nivel in SIN_TERRITORIO:
        return df
    if nivel in ("ccaa", "provincia", "municipio", "distrito", "seccion"):
        out = holdout.excluir_sellados_v6(df, col, nivel)
        return out[~mascara_v15_v16(out[col], nivel, man)] if nivel in ANCHO and not abiertos else out
    if nivel == "partido_judicial":   # PJ-pp-n hereda su provincia (holdout.unidad_sellada_v16)
        v6 = set(man["unidades_excluidas"]["provincia"]["v6"]["unidades"])
        return df[~df[col].astype(str).str[3:5].isin(v6)]
    raise ValueError(f"nivel {nivel!r} sin regla territorial de V18: pase los códigos INE de sección, distrito, municipio o provincia")


def filtrar(df: pd.DataFrame, columna_codigo: str, nivel: str, columna_periodo: str, variable: str, frecuencia: str,
            manifiesto: dict | str | Path | None = None) -> pd.DataFrame:
    """Entrenamiento de V18 para variable|nivel|frecuencia: sin unidades selladas (v6, V15, V16), sin periodos posteriores al tope
    y sin ediciones posteriores a la edición máxima. Devuelve una copia."""
    man = cargar(manifiesto)
    e = entrada(variable, nivel, frecuencia, man)
    t = tope(variable, nivel, frecuencia, man)
    per = df[columna_periodo].astype(str).str.strip()
    malos = per[~per.str.match(PATRON[frecuencia])]
    if len(malos):
        raise ValueError(f"{columna_periodo}: periodos sin formato de frecuencia {frecuencia}: {sorted(malos.unique())[:5]}")
    out = df[per <= t]
    if "muestra_sellada_v6" in out:
        out = out[~out["muestra_sellada_v6"].fillna(False).astype(bool)]
    ed_max = _corte(manifiesto if manifiesto is not None else None).get("edicion_maxima") or e.get("edicion_maxima")
    if "edicion" in out and ed_max:
        out = out[~(pd.to_datetime(out["edicion"], errors="coerce") > pd.Timestamp(ed_max))]
    return _territorio(out, columna_codigo, nivel, man, abiertos=manifiesto is None and v15_v16_abiertos_modelos()).copy()


def desplazamiento(frecuencia: str) -> int:
    """V19 K31: periodos que sube el corte (0 sin apertura). Las ventanas de V18 que terminaban en el último dato disponible se
    amplían exactamente en esto; las ventanas de episodio (auges, leyes, cohortes) no se tocan. Anual: años; trimestral: trimestres."""
    corte = holdout.apertura_corte()
    if not corte:
        return 0
    if frecuencia == "A":
        return int(corte["tope_nuevo"]["A"]) - 2025 + 1   # el tope anual de las series de V18 era 2024
    if frecuencia == "T":
        a, q = corte["tope_nuevo"]["T"].split("T")
        return (int(a) * 4 + int(q)) - (2026 * 4 + 2)      # el tope trimestral nacional de V18 era 2026T2
    raise ValueError(frecuencia)
