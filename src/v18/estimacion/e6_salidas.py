"""V18 · fase 4 · E6 · salidas: tabla.csv, mde.csv, resultado.json (formato de CLAUDE.md + clasificacion_v18), hechos.json (cifras V18-E6-*) e informe.md.

Análisis V18; capa C4; pre-registro interno plan-replicacion-v18. Sin lenguaje causal en las cifras (check_v18) ni en el informe.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _e2e8_comun as K  # noqa: E402
import e1_nucleo as N  # noqa: E402
import e6_obra_nueva as O  # noqa: E402

ALCANCE_TERRITORIAL = "sin lectura de datos"     # solo escribe salidas a partir de las tablas que recibe
FUENTES = ["Catastro (DGC), INSPIRE Buildings de la provincia de València (descarga de 2026-08-21, reutilización con reconocimiento)", "SERPAVI (MIVAU), alquiler mediano por sección, 2011-2024",
           "docs/v18/plan_replicacion.md + plan_replicacion_adenda.md (pre-registro interno plan-replicacion-v18)"]
I8 = "Sin estimación del resultado: no hay clasificación que contrastar con I8"
AEMET = ("la API de AEMET OpenData exige una clave personal (alta con correo electrónico del autor); la consulta sin clave, hecha el 2026-10-20 desde esta sesión, devuelve una respuesta vacía. "
         "Sin la lluvia de AEMET, E6-R2 es NO ESTIMABLE (plan 1.6, X1); no se sustituye por otra fuente (ERA5, Open-Meteo) sin orden expresa del autor")


def f(x, n=4):
    return "—" if x is None or (isinstance(x, (float, np.floating)) and not np.isfinite(x)) else f"{x:.{n}f}"


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "|".join("---" for _ in cols) + "|"]
    for r in df.itertuples(index=False):
        out.append("| " + " | ".join("—" if (isinstance(v, (float, np.floating)) and not np.isfinite(v)) or v is None else str(v) for v in r) + " |")
    return "\n".join(out)


def _resumen_cuentas(c: dict) -> tuple[int, int, str]:
    cs = c["conteos"]
    tr = sum(v.get("tratadas", 0) for v in cs.values())
    co = sum(v.get("controles", 0) for v in cs.values())
    return tr, co, "; ".join(f"{E}: {v.get('tratadas', 0)}/{v.get('controles', 0)}" for E, v in cs.items())


I8_EST = "E6-R1 no tiene réplica ciega: su clase es provisional hasta I8"
RES_R1 = "ln SERPAVI (VC) de secciones contiguas a edificios de >= 20 viviendas terminados en 2015-2018"


def filas_estimadas(fila, est: dict, dec: dict, cuentas: dict) -> None:
    """Filas de tabla.csv cuando E6-R1 supera la estimabilidad: principal con su inferencia y clase, y las variantes del anexo A con CR1 y q de Benjamini-Yekutieli."""
    r, cl, mde = est["r"], est["clase"], dec["mde"]
    fila("E6-R1", "principal", "estimada", RES_R1, tratadas=r["n_tratadas"], controles=r["n_controles"], G=r["G"], mde80=mde["mde80"], umbral=dec["umbral"], clase=cl["clase"], n_obs=r["n"],
         coef=r["coef"], se=r["se"], ic95_lo=r["ic95"][0], ic95_hi=r["ic95"][1], p_cr1=r["p_t"], p_webb=r["p_webb"], p_i7=cl["p_i7"], p_holm=cl["p_holm"], q_by=np.nan,
         nota=f"{dec['decision']}: MDE80 {f(mde['mde80'], 4)} <= {f(dec['umbral'], 3)} (R = 10.000: {f(dec['mde_10k']['mde80'], 4)}); CR1 t(G−1) por sección del edificio, Webb 9.999 al lado; "
              f"razón con −0,062 {f(r['razon_ref'], 2)} ({'coherente' if r['coherente_ref'] else 'no coherente'}, etiqueta)")
    var = est["variantes"]
    sufs = [s for s, _, _, _ in O.VARIANTES_R1 if s in var and "coef" in var[s]]
    qs = dict(zip(sufs, N.by([var[s]["p_t"] for s in sufs])))
    for suf, dim, desc, _ in O.VARIANTES_R1:
        tr, co, txt = _resumen_cuentas(cuentas[f"E6-R1-{suf}"])
        v = var.get(suf)
        if v is not None and "no_estimable" in v:      # K37: coeficiente no finito
            fila(f"E6-R1-{suf}", "variante", f"NO ESTIMABLE ({v['no_estimable']} con {tr} tratadas y {co} controles)", f"[{dim}] {desc}", tratadas=tr, controles=co, clase="NO ESTIMABLE",
                 nota=f"recuento de pilas (tratadas/controles): {txt}")
        elif v is None or "coef" not in v:
            fila(f"E6-R1-{suf}", "variante", f"no estimada ({v['error'] if v else 'sin tratadas o sin controles'})", f"[{dim}] {desc}", tratadas=tr, controles=co, clase="", nota=f"recuento de pilas (tratadas/controles): {txt}")
        else:
            fila(f"E6-R1-{suf}", "variante", "estimada", f"[{dim}] {desc}", tratadas=v["n_tratadas"], controles=v["n_controles"], G=v["G"], clase="", n_obs=v["n"], coef=v["coef"], se=v["se"],
                 ic95_lo=v["ic95"][0], ic95_hi=v["ic95"][1], p_cr1=v["p_t"], q_by=qs[suf], nota=f"recuento de pilas (tratadas/controles): {txt}")


ETIQUETA_I = (("Roth", "I3"), ("pretendencias", "I3"), ("placebo", "I4"), ("B4", "I5"), ("variantes", "I5"), ("robustez", "I5"))


def lectura_r1(est: dict) -> str:
    """K37: lectura del hecho de E6-R1 a partir de p, IC95 y las razones de la clase (no un texto fijo)."""
    r, cl = est["r"], est["clase"]
    if cl["p_holm"] >= 0.05 and r["ic95"][0] <= 0 <= r["ic95"][1]:
        rel = f"sin relación detectable (p tras Holm {f(cl['p_holm'], 3)}; el IC95 incluye el cero)"
    else:
        rel = f"relación estimada de {f(r['coef'])} (p tras Holm {f(cl['p_holm'], 3)})"
    if cl["decisivos"]:
        por = "por " + "; ".join(cl["decisivos"])
    else:
        fallos = cl["debiles"] + cl["topes"]
        ies = sorted({i for t in fallos for k, i in ETIQUETA_I if k in t})
        por = (f"porque el diseño no supera {', '.join(ies) or 'I1-I5'} ({'; '.join(fallos)})" + (" (K7)" if cl["clase"] == "ASOCIACIÓN" else "")) if fallos else "con I1-I5 superados"
    return f"Lectura: {rel}; clase {cl['clase']} {por}."


def texto_b4(est: dict, cuentas: dict) -> str:
    """K37: cada prueba B4 de E6-R1 con su coeficiente, o «no realizable» con el motivo (no un sí/no de cambio de signo)."""
    r, partes = est["r"], []
    for b in est["clase"]["info"]["b4"]:
        if np.isfinite(b["coef"]):
            partes.append(f"{b['nombre']} {f(b['coef'])} ({'mismo signo' if b['coef'] * r['coef'] > 0 else 'CAMBIO DE SIGNO'})")
        else:
            suf = {"vivienda unifamiliar": "v1", "sin València ciudad": "v3"}.get(b["nombre"])
            tr, co, _ = _resumen_cuentas(cuentas[f"E6-R1-{suf}"]) if suf else (None, None, None)
            partes.append(f"{b['nombre']}: no realizable" + (f" (coeficiente no finito con {tr} tratadas y {co} controles; prueba débil)" if suf else " (prueba débil)"))
    return "; ".join(partes)


def hecho_estimado(est: dict, dec: dict, cob: str) -> dict:
    r, cl, ev, pf = est["r"], est["clase"], est["ev"], est["placebo_fecha"]
    nota = (f"Diferencias en diferencias apiladas por cohorte (2015-2018), secciones contiguas sin la propia, controles con edificio terminado en T+6 o después; efectos de unidad, año y municipio × año por pila y adelantos k = −4..−1; "
            f"media de k = 0..3 (k = 0 es T+1). CR1 con t({r['G'] - 1}) por sección del edificio: p {f(r['p_t'], 4)} (Webb 9.999: {f(r['p_webb'], 4)}); p corregido por el tamaño del Monte Carlo ({f(cl['tam'], 3)}) y tras Holm "
            f"(familia E6 con un contraste estimado): {f(cl['p_holm'], 4)}. Estimabilidad: {dec['n_tr']} tratadas y {dec['n_co']} de control, MDE80 {f(dec['mde']['mde80'], 4)} frente a 0,062. "
            f"Pretendencias (k = −4..−1): p = {f(ev['pretend']['p'], 3)}; placebo de fecha (T falso 3 años antes): p = {f(pf['p'], 3)}. Referencia de Asquith et al. («cerca frente a cerca», −0,062, año DISCREPANTE): "
            f"razón {f(r['razon_ref'], 2)}, etiqueta {'coherente' if r['coherente_ref'] else 'no coherente'} (no interviene en la clase). {lectura_r1(est)} {I8_EST}.")
    return K.hecho("V18-E6-R1", "Coeficiente medio (k = 0..3) de un edificio de 20 viviendas o más terminado en 2015-2018 sobre el log del alquiler mediano SERPAVI de las secciones contiguas, provincia de València",
                   r["coef"], r["ic95"][0], r["ic95"][1], "log", "2011-2024", cob, FUENTES, cl["clase"], nota)


def actualizar_resultado(res: dict, est: dict, dec: dict) -> None:
    r, cl, ev = est["r"], est["clase"], est["ev"]
    res["estimacion"]["E6-R1"] = float(r["coef"])
    res["ic95"]["E6-R1"] = [float(r["ic95"][0]), float(r["ic95"][1])]
    res["p_ajustado"]["E6-R1"] = float(cl["p_holm"])
    res["clasificaciones"]["E6-R1"] = cl["clase"]
    res["N"]["E6-R1_G"] = int(r["G"])
    res["diagnosticos"]["E6-R1"] = {"coef": r["coef"], "se_cr1": r["se"], "p_cr1": r["p_t"], "p_webb": r["p_webb"], "conley_se": r.get("conley_se"), "conley_p": r.get("conley_p"),
                                    "pretendencias": ev["pretend"], "honest": ev["honest"], "estudio_eventos": {"k": ev["ev"]["anios"], "b": ev["ev"]["b"], "ee": np.sqrt(np.diag(ev["ev"]["V"]))},
                                    "placebo_fecha": est["placebo_fecha"], "sin_atipicos": {k: est["sin_atipicos"][k] for k in ("coef", "se", "ic95", "p_t", "n")}, "tost_delta_0_031": cl["info"]["tost"],
                                    "robustez": cl["info"]["robustez"], "tamano_mc_cr1": cl["tam"], "razon_con_referencia": r["razon_ref"], "clasificacion_razones": cl["razones"]}
    res["diagnosticos"]["nota_clasificacion_global"] = ("clasificacion_v18 es la de la estimación propia designada para B5, E6-R2 (NO ESTIMABLE por falta de la lluvia de AEMET); E6-R1 está en otra unidad y se muestra al lado "
                                                        f"sin combinarse (adenda 1.9): {cl['clase']}")
    res["notas"] = res["notas"].replace(I8, I8_EST)


def textos_estimada(est: dict, dec: dict, cuentas: dict) -> dict:
    r, cl, ev, pf, mde = est["r"], est["clase"], est["ev"], est["placebo_fecha"], dec["mde"]
    pre, rb, tost = ev["pretend"], cl["info"]["robustez"], cl["info"]["tost"]
    evt = pd.DataFrame({"k": ev["ev"]["anios"], "coef": [f(x) for x in ev["ev"]["b"]], "ee": [f(x) for x in np.sqrt(np.diag(ev["ev"]["V"]))]})
    hon = pd.DataFrame([{"M̄": h["Mbar"], "IC95": f"({f(h['ic95'][0])}; {f(h['ic95'][1])})", "excluye 0": h["excluye_cero"], "lectura": h["lectura"]} for h in ev["honest"]])
    sa = est["sin_atipicos"]
    var = est["variantes"]
    vt = pd.DataFrame([{"id": f"E6-R1-{s}", "resultado": f"[{dm}] {ds}", "tratadas": var[s].get("n_tratadas"), "controles": var[s].get("n_controles"), "coef": f(var[s].get("coef", np.nan)),
                        "IC95": f"({f(var[s]['ic95'][0])}; {f(var[s]['ic95'][1])})" if "ic95" in var[s] else "—", "p CR1": f(var[s].get("p_t", np.nan))} for s, dm, ds, _ in O.VARIANTES_R1 if s in var])
    cs = r.get("conley_se") or {}
    return {
        "ninguna": "- **E6-R1 supera la estimabilidad previa (adenda 1.3)** con los bloques de V15 y V16 abiertos para los modelos (V19 K37) y se estima; E6-A1, E6-A2, E6-R2 y E6-A3 siguen NO ESTIMABLES.",
        "r1": (f"- **E6-R1** (cohortes 2015-2018, secciones contiguas sin la propia, edificios de 20 viviendas o más): {dec['n_tr']} secciones tratadas y {dec['n_co']} de control; MDE80 = {f(mde['mde80'], 4)} frente al umbral 0,062 "
               f"(R = 10.000: {f(dec['mde_10k']['mde80'], 4)}). Coeficiente medio de k = 0..3: **{f(r['coef'])}** (IC95 {f(r['ic95'][0])}; {f(r['ic95'][1])}; CR1 p {f(r['p_t'], 4)}, Webb {f(r['p_webb'], 4)}; "
               f"tras Holm {f(cl['p_holm'], 4)}). Clase V18: **{cl['clase']}**. Razón con −0,062 (Asquith et al.): {f(r['razon_ref'], 2)}, etiqueta {'coherente' if r['coherente_ref'] else 'no coherente'}."),
        "sin_est": "- E6-R1 está en otra unidad que la estimación propia designada (E6-R2) y no entra en B5 (adenda 1.9). Ninguna estimación IDENTIFICADO contradice lo publicado (parada G no activada)." if not cl["clase"].startswith("IDENTIFICADO")
                   else "- E6-R1 está en otra unidad que la estimación propia designada (E6-R2) y no entra en B5 (adenda 1.9). La clase IDENTIFICADO no tiene réplica ciega (I8): es provisional.",
        "variantes": "- Las variantes de E6-R1 se estiman con CR1 t(G−1) por sección del edificio (tabla de la sección 4 bis).",
        "resultados": f"""

## 4 bis. Resultado de E6-R1 y pruebas B4
Coeficiente medio de k = 0..3: {f(r['coef'])} (EE {f(r['se'])}; IC95 {f(r['ic95'][0])}; {f(r['ic95'][1])}); {r['n']} observaciones, {r['n_unidades_pila']} unidades × pila, {r['G']} clusters de edificio ({r['G_tratados']} con tratadas).
Inferencia: CR1 con t(G−1) por sección del edificio (tamaño nominal del Monte Carlo {f(cl['tam'], 3)}: {K.banda_mc(cl['tam'])}); Webb 9.999 p = {f(r['p_webb'], 4)}; EE de Conley a 1 km {f(cs.get(1.0, np.nan), 5)} y a 2 km {f(cs.get(2.0, np.nan), 5)}. Holm: familia E6 con un contraste estimado (E6-R2, A1 y A3 NO ESTIMABLES), p = {f(cl['p_holm'], 4)}.

Estudio de eventos (referencia k = −5):

{md(evt)}

- Adelantos k = −4..−1 (contraste conjunto): p = {f(pre['p'], 3)}. Pendiente previa detectable al 80 % (Roth): {f(pre['pendiente_detectable'], 4)}; sesgo implicado en k = 0..3: {f(pre['sesgo_post'], 4)} frente a |referencia|/2 = 0,031: {'superado' if cl['info']['roth_superado'] else 'no superado (tope SUGESTIVO, adenda 1.2 I3)'}.
- Placebo de fecha (T falso 3 años antes, solo periodo previo): {f(pf['coef'])}, p = {f(pf['p'], 3)}.
- Honest DiD (re-referenciado a k = −1; informativo, como en E1):

{md(hon)}

- Placebo de resultado (población de 65 años o más por sección): sin dato en el repositorio (desviación C5); cuenta como prueba débil.
- Sin atípicos (1 % extremo de la variación del resultado por unidad × pila): {f(sa['coef'])} (IC95 {f(sa['ic95'][0])}; {f(sa['ic95'][1])}).
- Equivalencia (TOST, δ = 0,031): IC90 ({f(tost['ic90'][0])}; {f(tost['ic90'][1])}), {'dentro' if tost['equivalente'] else 'no dentro'} de ±0,031.
- Robustez (I5): variantes con el mismo signo {f(rb['frac_mismo_signo'], 2)} de {rb['n_variantes']}; IC95 de variantes y B4 hechas solapados con el principal: {rb['solape_ic']}. Pruebas B4: {texto_b4(est, cuentas)}.

Variantes enumeradas (anexo A):

{md(vt)}

**Clasificación E6-R1: {cl['clase']}.** Fallos decisivos: {'; '.join(cl['decisivos']) if cl['decisivos'] else '—'}. Pruebas débiles: {'; '.join(cl['debiles']) if cl['debiles'] else '—'}. Topes: {'; '.join(cl['topes']) if cl['topes'] else '—'}. {I8_EST}.""",
        "i8": I8_EST,
    }


def escribir(OUT: Path, B: dict, secs: pd.DataFrame, c1: dict, d1: pd.DataFrame, cuentas: dict, dec: dict, est: dict | None, segundos: float) -> None:
    mde, mde10 = dec["mde"], dec["mde_10k"]
    umbral = dec["umbral"]
    n_sec, n_tot = secs.attrs["n_tras_sellado"], secs.attrs["n_total"]
    ex = secs.attrs["exclusiones"]      # K37: exclusiones calculadas
    txt_excl = (f"quedan {n_sec} tras excluir los bloques sellados de V15 y V16 ({ex['vlc_fuera']} de las {ex['vlc_total']} secciones de València ciudad y los {ex['municipios_fuera']} municipios sellados de la provincia)"
                if ex["vlc_fuera"] or ex["municipios_fuera"] else f"quedan {n_sec}: los bloques de V15 y V16 están abiertos para los modelos (V19 K37)")
    q = B["edif"]
    # ---------------------------------------------------------------- tabla.csv y mde.csv
    filas = []

    def fila(id_, rol, estado, resultado, **kw):
        base = {"id": id_, "rol": rol, "estado": estado, "resultado": resultado, "tratadas": np.nan, "controles": np.nan, "G": np.nan, "mde80": np.nan, "umbral": np.nan, "clase": "NO ESTIMABLE", "nota": ""}
        base.update(kw)
        filas.append(base)

    if est is None:
        fila("E6-R1", "principal", dec["decision"], "ln SERPAVI (VC) de secciones contiguas a edificios de >= 20 viviendas terminados en 2015-2018", tratadas=dec["n_tr"], controles=dec["n_co"], G=mde["G"], mde80=mde["mde80"], umbral=umbral,
             nota=f"MDE80 con R = 10.000: {f(mde10['mde80'], 4)} (sensibilidad; la decisión previa es la de R = 2.000)")
        for suf, dim, desc, _ in O.VARIANTES_R1:
            tr, co, txt = _resumen_cuentas(cuentas[f"E6-R1-{suf}"])
            fila(f"E6-R1-{suf}", "variante", "no estimada (principal NO ESTIMABLE)", f"[{dim}] {desc}", tratadas=tr, controles=co, nota=f"recuento de pilas (tratadas/controles): {txt}")
    else:
        filas_estimadas(fila, est, dec, cuentas)
    tr, co, txt = _resumen_cuentas(cuentas["E6-A1"])
    fila("E6-A1", "principal", f"NO ESTIMABLE por datos: {tr} secciones tratadas con edificios de >= 50 viviendas y anillo de 250 m (mínimo 30)", "E6-R1 con umbral de 50 viviendas y anillo de 250 m", tratadas=tr, controles=co,
         nota=f"recuento de pilas (tratadas/controles): {txt}")
    fila("E6-A2", "NO ESTIMABLE", "NO ESTIMABLE (datos): E6-R1 en el resto de España requiere la descarga masiva del Catastro (tareas_autor, punto 1)", "E6-R1 en el resto de España")
    fila("E6-R2", "principal", f"NO ESTIMABLE (X1): {AEMET}", "ln alquiler provincial (IPVA) por unidad terminada en el 4T, instrumentada con la lluvia de julio a septiembre", nota="datos disponibles: terminadas trimestrales provinciales 2008T1-2026T2, IPVA provincial 2011-2024")
    for suf, dim, desc in O.VARIANTES_R2:
        fila(f"E6-R2-{suf}", "variante", "no estimada (E6-R2 NO ESTIMABLE)", f"[{dim}] {desc}")
    fila("E6-A3", "principal", "NO ESTIMABLE (X1): sin la lluvia de AEMET", "E6-R2 con el IPC de alquiler 2002-2025")
    tab = pd.DataFrame(filas)
    tab.to_csv(OUT / "tabla.csv", index=False)
    pd.DataFrame([{"id": "E6-R1", "tratadas": dec["n_tr"], "controles": dec["n_co"], "minimo_datos": "≥ 30 tratadas y ≥ 30 de control", "cumple_minimo": dec["minimo"], "G": mde["G"], "mde80": mde["mde80"],
                   "mde80_nominal": mde["mde80_nominal"], "mde80_corregido_tamano": mde["mde80_corregido_tamano"], "mde80_R10000": mde10["mde80"], "umbral": umbral, "tamano_nominal_cr1": mde["tamano_nominal"],
                   "sigma_residual_previo": mde["sigma_residual_previo"], "R": mde["R"], "estimable": dec["ok"]}]).to_csv(OUT / "mde.csv", index=False)

    # ---------------------------------------------------------------- hechos
    H = []
    cob = f"{dec['n_tr']} secciones tratadas y {dec['n_co']} de control de la provincia de València no selladas (de {n_sec} de {n_tot} tras el sellado), {mde['G']} clusters (secciones de edificio), 2011-2024"
    if est is not None:
        H.append(hecho_estimado(est, dec, cob))
    else:
        H.append(K.hecho("V18-E6-R1", "MDE al 80 % de potencia de E6-R1: efecto medio (k = 0..3) de un edificio de 20 viviendas o más terminado en 2015-2018 sobre el log del alquiler SERPAVI de las secciones contiguas",
                         mde["mde80"], None, None, "log", "2011-2024", cob, FUENTES, "NO ESTIMABLE",
                         f"NO ESTIMABLE por variación: MDE80 {f(mde['mde80'], 4)} frente al umbral {f(umbral, 3)} (Asquith et al., «cerca frente a cerca», −0,062; ficha con año DISCREPANTE). La diferencia es de {f(mde['mde80'] - umbral, 4)} "
                         f"y se mantiene con R = 10.000 (MDE80 {f(mde10['mde80'], 4)}); se aplica la regla previa. No se estima el resultado ni entra en Holm. Lo haría estimable: más cohortes posteriores a 2018 "
                         "con SERPAVI de 2025-2027, la descarga masiva del Catastro (otras provincias) o el alquiler por anuncio georreferenciado."))
    tr1, co1, _ = _resumen_cuentas(cuentas["E6-A1"])
    H.append(K.hecho("V18-E6-A1", "Secciones tratadas de E6-A1 (edificios de 50 viviendas o más terminados en 2015-2018; anillo de 250 m), provincia de València", float(tr1), None, None, "secciones (mínimo 30)", "2015-2018", f"{tr1} secciones tratadas y {co1} de control en las pilas de E6-A1 (50 viviendas, anillo de 250 m), provincia de València no sellada", FUENTES,
                     "NO ESTIMABLE", f"NO ESTIMABLE por datos: {tr1} secciones tratadas (mínimo 30). Lo haría estimable: la descarga masiva del Catastro (tareas_autor, punto 1)."))
    H.append(K.hecho("V18-E6-A2", "E6-R1 en el resto de España", None, None, None, "sin cifra", "—", "sin datos", ["docs/v18/tareas_autor.md"], "NO ESTIMABLE",
                     "NO ESTIMABLE: requiere la descarga masiva del Catastro (tareas_autor, punto 1)."))
    H.append(K.hecho("V18-E6-R2", "Instrumento de Mense (2025): lluvia de julio a septiembre y alquiler provincial por unidad terminada en el cuarto trimestre", None, None, None, "sin cifra", "2011-2024", "sin lluvia de AEMET",
                     ["Mense (2025), JPE Macroeconomics 3(1): ficha de docs/v18/bib/obra_nueva", "MIVAU, terminadas trimestrales por provincia; IPVA provincial"], "NO ESTIMABLE",
                     f"NO ESTIMABLE (X1): {AEMET}. Lo haría estimable: la clave gratuita de AEMET OpenData o la autorización expresa del autor para sustituir la lluvia por una fuente alternativa (tarea del autor)."))
    H.append(K.hecho("V18-E6-A3", "E6-R2 con el IPC de alquiler 2002-2025", None, None, None, "sin cifra", "2002-2025", "sin lluvia de AEMET", ["INE, IPC de alquiler por provincia"], "NO ESTIMABLE",
                     "NO ESTIMABLE (X1): sin la lluvia de AEMET."))
    K.volcar_json(OUT / "hechos.json", H)

    # ---------------------------------------------------------------- resultado.json
    res = {
        "rama": "v18/estimacion/e6", "pregunta": "¿Se asocian los edificios nuevos de 20 viviendas o más terminados en 2015-2018 con el alquiler mediano de las secciones contiguas (piloto de la provincia de València), y las unidades terminadas con el alquiler provincial (instrumento de lluvia)?",
        "capa": "C4", "datos": "Catastro INSPIRE (edificios con año de construcción) de 92 municipios de la provincia de València; SERPAVI por sección 2011-2024; terminadas trimestrales y IPVA provinciales; sin unidades selladas (v6, V15, V16)",
        "N": {"E6-R1_tratadas": dec["n_tr"], "E6-R1_controles": dec["n_co"], "E6-R1_obs": int(len(d1)), "secciones_no_selladas": int(n_sec)},
        "metodo": "Diferencias en diferencias apiladas por cohorte (controles aún no expuestos), efectos fijos de unidad, año y municipio × año por pila, CR1 con t(G−1) por sección del edificio, MDE por Monte Carlo; IV con lluvia (AEMET) no disponible",
        "estimacion": {}, "ic95": {}, "p_ajustado": {}, "nivel_evidencia": "EXPLORATORIO", "clasificacion_v18": "NO ESTIMABLE",
        "clasificaciones": {"E6-R1": "NO ESTIMABLE", "E6-A1": "NO ESTIMABLE", "E6-A2": "NO ESTIMABLE", "E6-R2": "NO ESTIMABLE", "E6-A3": "NO ESTIMABLE"},
        "diagnosticos": {"estimabilidad": [{"id": "E6-R1", "tratadas": dec["n_tr"], "controles": dec["n_co"], "cumple_minimo": dec["minimo"], "G": mde["G"], "mde80": mde["mde80"], "mde80_R10000": mde10["mde80"], "umbral": umbral,
                                            "decision": dec["decision"], "sigma_residual_previo": mde["sigma_residual_previo"], "tamano_nominal_cr1": mde["tamano_nominal"]}],
                         "recuentos_pilas": {k: {"conteos": v["conteos"], "unidades_contaminadas_por_secciones_selladas": v["contaminadas"]} for k, v in cuentas.items()},
                         "nota_clasificacion_global": "clasificacion_v18 es la de la estimación propia designada para B5, E6-R2 (NO ESTIMABLE por falta de la lluvia de AEMET); E6-R1 está en otra unidad y también es NO ESTIMABLE"},
        "fuera_muestra": {"modelo": None, "rmse": None, "dm_vs_ar4": None, "nota": "no aplica: diseño de evaluación, no predictivo; E6-R2 es hipótesis de la evaluación sellada diferida (adenda 1.11) solo si llegara a IDENTIFICADO"},
        "notas": "Análisis V18; capa C4; pre-registro interno plan-replicacion-v18. " + I8 + ". Sin parada G.",
    }
    if est is not None:
        actualizar_resultado(res, est, dec)
    K.volcar_json(OUT / "resultado.json", res)

    # ---------------------------------------------------------------- informe.md
    pilas = pd.DataFrame([{"cohorte": E, "tratadas": v.get("tratadas"), "controles": v.get("controles"), "municipios tratadas": v.get("municipios_tratadas"), "municipios controles": v.get("municipios_controles"),
                           "València ciudad (tratadas)": v.get("valencia_ciudad_tratadas")} for E, v in c1["conteos"].items()])
    var = pd.DataFrame([{"id": k, "tratadas": _resumen_cuentas(v)[0], "controles": _resumen_cuentas(v)[1], "por pila (tratadas/controles)": _resumen_cuentas(v)[2]} for k, v in cuentas.items()])
    mde_t = pd.DataFrame([{"id": "E6-R1", "tratadas": dec["n_tr"], "controles": dec["n_co"], "clusters": mde["G"], "MDE80 (R = 2.000)": f(mde["mde80"], 4), "nominal": f(mde["mde80_nominal"], 4),
                           "corregido por tamaño": f(mde["mde80_corregido_tamano"], 4), "R = 10.000": f(mde10["mde80"], 4), "umbral": f(umbral, 3), "decisión": "estimable" if dec["ok"] else "NO ESTIMABLE"}])
    t6 = textos_estimada(est, dec, cuentas) if est is not None else {
        "ninguna": f"""- **Ninguna especificación de E6 supera la estimabilidad previa (adenda 1.3)**; no se estima ningún coeficiente y no hay cifra de efecto que difundir. Se publican los recuentos, el MDE y lo que falta.""",
        "r1": f"""- **E6-R1** (cohortes 2015-2018, secciones contiguas sin la propia, edificios de 20 viviendas o más): {dec['n_tr']} secciones tratadas y {dec['n_co']} de control (mínimo 30 y 30: se cumple), pero **MDE80 = {f(mde['mde80'], 4)}** frente al umbral 0,062 (|−0,062| de Asquith, Mast y Reed, «cerca frente a cerca», año de la ficha DISCREPANTE). Supera el umbral por {f(mde['mde80'] - umbral, 4)} (una diferencia de unas dos milésimas del umbral) y se mantiene con R = 10.000 (MDE80 {f(mde10['mde80'], 4)}); con el valor crítico nominal en lugar del corregido por tamaño sería {f(mde['mde80_nominal'], 4)}. La regla de la adenda es «MDE ≤ referencia» con R = 2.000 y el valor crítico corregido por tamaño cuando el tamaño se aparta del 5 %: aquí el tamaño nominal del CR1 es {f(mde['tamano_nominal'], 3)}. Se aplica la regla, no el matiz: NO ESTIMABLE por variación.""",
        "sin_est": f"""- Sin estimación del resultado no hay clase que pueda ser IDENTIFICADO ni contradicción con lo publicado (parada G no activada).""",
        "variantes": f"""- Las variantes de E6-R1 no se estiman (principal NO ESTIMABLE). Los recuentos muestran además que la regla de «un solo evento en la ventana» deja pocas tratadas al bajar el umbral a 10 viviendas (más edificios por sección contigua) y que sin València ciudad no quedan controles suficientes.""",
        "resultados": "", "i8": I8}
    txt = f"""# V18 · E6 · Obra nueva y alquileres cercanos (piloto de la provincia de València)

**Análisis V18; capa C4; pre-registro interno plan-replicacion-v18.** Nivel de evidencia EXPLORATORIO. La clasificación V18 va en el campo `clasificacion_v18` y no cambia la capa. {t6['i8']}.
Código: `src/v18/estimacion/e6_obra_nueva.py` (+ `e6_datos.py`, `e6_diseno.py`, `e6_estim.py`, `e6_salidas.py`, `e1_nucleo.py`, `e1_datos.py`, `_e2e8_comun.py`); SEED 20261010; sin red; {segundos:.0f} s.

## 1. Resumen
{t6['ninguna']}
{t6['r1']}
- **E6-A1** (50 viviendas, anillo de 250 m): {tr1} secciones tratadas (mínimo 30): NO ESTIMABLE por datos.
- **E6-R2 y E6-A3** (instrumento de lluvia de Mense): NO ESTIMABLES (X1) sin la lluvia de AEMET; E6-A2 sin la descarga masiva del Catastro.
- Consecuencia para B5: la estimación propia de E6 es E6-R2 (sin respaldo: E6-R1 está en otra unidad y no se combina). **E6 no tiene estimación propia**: la magnitud de E6 sale solo de la literatura en B5.
{t6['sin_est']}

## 2. Datos y sellado
- **Secciones.** {n_tot} secciones INE de la provincia de València; {txt_excl}. La provincia 46 no está sellada en v6.
- **Edificios.** Microdatos del Catastro (INSPIRE, 92 municipios de la provincia, descarga de 2026-08-21; microdatos no versionados, agregados en data/raw/v11/catastro_inspire): {len(q)} edificios residenciales con año de construcción en 2011-2024 y en secciones no selladas. Cada edificio se asigna a la sección INE 2025 que contiene su centro; el año es el fin de obra del Catastro y mide solo edificios que siguen en pie.
- **Sellado y exposición.** La exposición a edificios de secciones selladas no es observable: se excluyen las unidades con alguna sección contigua sellada ({c1['contaminadas']} de {n_sec}). Las pilas usan solo edificios de secciones no selladas.
- **SERPAVI** (VC, €/m²): {int(B['sp']['VC'].notna().any(axis=1).sum())} secciones de la provincia no selladas con algún año; todas las lecturas con `sellado.filtrar` (tope 2024).

## 3. Diseño (sin resultados)
Definiciones operativas fijadas antes de estimar (docs/v18/desviaciones_e1_e6.md, D-E6-1 a D-E6-4 y D-E6-8): edificio cualificado, unidad, «contigua», pila por cohorte, tratadas y controles, k = año − (T + 1), ventana T−4..T+4 (k = −5..3) y referencia k = −5. Controles: unidades cuyo primer edificio expuesto es de T+6 a 2024; ni unas ni otras tienen edificio propio cualificado en la ventana, y las tratadas no tienen otro edificio expuesto en la ventana.

{md(pilas)}

## 4. Estimabilidad (adenda 1.3), calculada antes de mirar ningún coeficiente
MDE80 de la media de k = 0..3, con CR1 t(G−1) por sección del edificio. El ruido se remuestrea por cluster de los residuos de 2011-2014 (ln SERPAVI tras efectos de sección y de municipio × año; «σ ya vista»: V15 y V16 no publican la σ residual de este resultado) con la variación real de las pilas; la ventana temporal se recicla de forma circular (4 años previos para 9 de ventana). Valor crítico: el mayor entre el nominal t(G−1) y el empírico del propio Monte Carlo (tamaño nominal del CR1: {f(mde['tamano_nominal'], 3)}).

{md(mde_t)}

Recuentos de las variantes y de E6-A1 (diseño, sin resultado):

{md(var)}

{t6['variantes']}{t6['resultados']}

## 5. E6-R2 (Mense, 2025): NO ESTIMABLE
- {AEMET}.
- Disponible: terminadas trimestrales por provincia (MIVAU, 2008T1-2026T2), IPVA provincial (2011-2024) e IPC de alquiler provincial. Con 39 provincias no selladas (las 11 de v6 fuera) el diseño tendría cluster por provincia con Webb (G < 40), según el plan.
- Los placebos de la adenda (lluvia de enero a marzo sobre T^Q4; lluvia sobre la renta ADRH y el empleo; lluvia de julio a septiembre de t−1 sobre las pernoctaciones de t) y la primera etapa no se pueden calcular sin la lluvia.

## 6. Desviaciones (detalle y fechas en docs/v18/desviaciones_e1_e6.md)
D-E6-1 definición operativa de edificio, unidad y exposición; D-E6-2 unidades con vecina sellada excluidas; D-E6-3 pilas con controles aún no expuestos y referencia k = −5 en lugar de Sun-Abraham con nunca tratadas; D-E6-4 regla de evento único en la ventana; D-E6-5 caché de edificios fuera del repositorio; D-E6-6 E6-R2 NO ESTIMABLE sin AEMET (tarea del autor); D-E6-7 E6-R1 NO ESTIMABLE por 0,0003 sobre el umbral; D-E6-8 ventana temporal circular del ruido.

## 7. Limitaciones y datos que lo resolverían
- Con {dec['n_tr']} tratadas en {int(d1[d1.tr == 1].cl.nunique())} clusters de edificio, casi todas en València ciudad y municipios metropolitanos, el diseño tiene poca variación: el MDE80 queda en el límite de la referencia.
- SERPAVI mide contratos vigentes declarados (stock): diluye el efecto de una obra nueva sobre los alquileres de las secciones contiguas.
- El Catastro solo recoge edificios que siguen en pie: la obra nueva de 2015-2018 está subestimada si hubo demoliciones, y la fecha de inicio de obra no existe (v2 aproxima la terminación − 2).
- Datos: SERPAVI de 2025-2027 (más cohortes y periodo posterior), descarga masiva del Catastro (otras provincias; tareas_autor, punto 1), alquiler por anuncio georreferenciado (puntos 2 y 4) y la clave de AEMET OpenData o la autorización de una fuente alternativa de lluvia (tarea del autor).
"""
    (OUT / "informe.md").write_text(txt, encoding="utf-8")
