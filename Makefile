# Investigación reproducible: determinantes del precio de la vivienda en España
# make all = data -> clean -> models -> report.  Las descargas se cachean en data/raw
# (FORCE=1 make data para volver a descargar).
PY ?= python3
V3_ORDEN := pa_run pb_run pot_run gl_run c1_run c3_run holm_v3 pd_run
V4_ORDEN := m0_run m2_run m1_run m3_run m4_run m7_run m5_run
V5_ORDEN := r1t_run r1c_run r1a_run r1b_run a23_run a4_run a5_run a5_validacion a5_hechos b1_run b2_run b3_potencia b3_run b4_run ca_run cb_run cc_run d1_run d2_run ../v5_1/t1_run ../v5_1/t2_run ../v5_1/t3_run ../v5_1/t4_run e_hechos cifras_clave d3_run cifras_clave render
V6_ORDEN := m0_run m1a_run m1b_run m2_run m3a_run m3a_bayes m3a_dl m3a_informe m3b_run m4_run
# v6.1: reanálisis (lee JSON versionados) y, al final, cifras_clave + render para recoger hechos de v6/v6.1
# v6.2: déficit con correcciones alternativas de la EPA (L3) y su ficha; van antes de V6_1 (que cierra con cifras_clave y render)
V6_2_ORDEN := l3_deficit l3_ficha l1_verifica ../v6_3/ver_hechos
V6_1_ORDEN := k1_run k2_inmigracion k3_run k6_fichas k4b_run ../v5/cifras_clave ../v5/render k4b_comparar k4c_cifras k4d_docs ../v6_2/l5_publicables
FETCH  := $(sort $(wildcard src/fetch_*.py)) $(sort $(wildcard src/extract_*.py))
MODELS := $(sort $(wildcard src/f[2-6]_*.py)) $(foreach r,ba_run bv_main bi_run bo_run bp_main bm_run bd_run bs_run,$(wildcard src/v2/$(r).py))
# v3: puntos de entrada en orden (se añaden al aprobarse cada diseño); el verificador y los informes al final
MODELS_V3 := $(foreach r,$(V3_ORDEN),$(wildcard src/v3/$(r).py))
MODELS_V4 := $(foreach r,$(V4_ORDEN),$(wildcard src/v4/$(r).py))
MODELS_V5 := $(foreach r,$(V5_ORDEN),$(wildcard src/v5/$(r).py))
MODELS_V6 := $(foreach r,$(V6_ORDEN),$(wildcard src/v6/$(r).py))
MODELS_V6_1 := $(foreach r,$(V6_1_ORDEN),$(wildcard src/v6_1/$(r).py))
MODELS_V6_2 := $(foreach r,$(V6_2_ORDEN),$(wildcard src/v6_2/$(r).py))
# v2: solo los puntos de entrada de cada rama, en ORDEN de dependencia (BD lee BA/BV/...; BS lee todo)
# Determinismo numérico: un solo hilo en BLAS/OpenMP (el control sintético dependía del nº de hilos)
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1

.PHONY: check_v15 v15 v15_f0 v15_f1 v15_f2 v15_f3 v15_f4 v15_f5
.PHONY: check_v17 v17 v17_f0 v17_f1 v17_f2 v17_f3 v17_f4 v17_f5
.PHONY: check_v18 v18 v18_f0 v18_f1 v18_f2 v18_f3 v18_f4 v18_f5 v18_f6
.PHONY: documento_final check_final revision_externa_2_0
.PHONY: check_v16 v16 v16_f0 v16_f1 v16_f2 v16_f3 v16_f4 v16_f5 v16_f6 v16_f7
.PHONY: all data clean models report distclean check verificador v7 v7_1 v7_2 evaluate_v7 publicacion v8 evaluate_v8 consulta datos_terceros datos_v9 base figuras web atlas v10 v9 validar_v9 datos_v11 v12 metadatos paquete_zenodo datos arbol_publico muestra_revision

all: data clean models report

data:
	@for s in $(FETCH); do echo ">> $$s"; $(PY) $$s || exit 1; done

clean:
	flock data/processed/.clean.lock $(PY) src/build_dataset.py
	flock data/processed/.clean.lock $(PY) src/build_dataset_v2.py
	$(PY) src/holdout.py build

models:
	@mkdir -p output; for s in $(MODELS) $(MODELS_V3) $(MODELS_V4) $(MODELS_V5) $(MODELS_V6) $(MODELS_V6_2) $(MODELS_V6_1); do echo ">> $$s"; flock output/.models.lock $(PY) $$s || exit 1; done

report:
	@if [ -f src/report.py ]; then $(PY) src/report.py; else echo "report: src/report.py aún no existe"; fi
	@$(MAKE) --no-print-directory verificador

check:
	@echo $$PPID > /tmp/econometra_make_check.lock   # V15-B1: bloqueo (la guarda (c) rechaza un segundo make check)
	@$(PY) src/v12/git_limpio.py guardar $${TMPDIR:-/tmp}/econometra_check_git.txt
	ruff check src tests --quiet
	$(PY) -m pytest -q tests
	$(PY) src/v3/check_texto.py
	$(PY) src/v5/check_v5.py
	$(PY) src/v6/check_v6.py
	$(PY) src/v8/check_v8.py
	$(PY) src/v9/check_v9.py
	$(PY) src/v13/check_v13.py
	$(PY) src/v14/check_v14.py
	$(PY) src/v15/check_v15.py
	$(PY) src/v16/check_v16.py
	$(PY) src/v17/check_v17.py
	$(PY) src/v18/check_v18.py
	$(PY) src/documento_final/check_final.py
	$(PY) src/v19/conciliacion.py
	@$(PY) src/v12/git_limpio.py comparar $${TMPDIR:-/tmp}/econometra_check_git.txt
	@rm -f /tmp/econometra_make_check.lock

verificador:
	@if [ -f src/v3/verificador.py ]; then $(PY) src/v3/verificador.py; fi
	@if [ -f src/v4/verificador.py ]; then $(PY) src/v4/verificador.py; fi
	@if [ -f src/v5/verificador.py ]; then $(PY) src/v5/verificador.py; fi

distclean:
	rm -rf data/processed/* output/*

# V7: atlas econométrico regional (sin red; determinista). Orden en V7_ORDEN (src/v7/<modulo>.py).
V7_ORDEN := r1_panel r2_montecarlo r2_mc3 r4a_run r4b_run r5_prediccion r6_propuestas r7_fichas r7_atlas
v7:
	@for r in $(V7_ORDEN); do echo ">> src/v7/$$r.py"; $(PY) src/v7/$$r.py || exit 1; done
	@$(MAKE) --no-print-directory v7_1

# V7.1: consolidación (sin análisis nuevo): dosis y coste sobre R6 y entregables; después cifras_clave y render
V7_1_ORDEN := ../v7_2/ficha_burbuja s1_dosis_coste s1_atlas s3_hechos s4_ensayo
v7_1:
	@for r in $(V7_1_ORDEN); do echo ">> src/v7_1/$$r.py"; $(PY) src/v7_1/$$r.py || exit 1; done
	$(PY) src/v5/cifras_clave.py
	$(PY) src/v5/render.py
	$(PY) src/v6_2/l5_publicables.py
	$(PY) src/v7_1/s6_paquete.py

# V7.2: reverificación del GSADF nacional (mismo método y semilla que v5 R1B). Necesita el panel completo de `make clean`
# (src/holdout.py load_full); su salida (output/v7_2/gsadf/reverificacion.csv) está versionada y la lee `make v7_1`.
v7_2:
	$(PY) src/v7_2/gsadf_reverifica.py

# Consolidación final (sin análisis nuevo): documento final desde docs/documento_final/plantilla y cifras_clave; `make publicacion`
# lo copia a publicacion/documento_final/. revision_externa_2_0: muestra de 40 cifras por capa y clase, PDF del resumen y guía.
documento_final:
	$(PY) src/documento_final/documento_final.py
	$(PY) src/v19/informe_ejecutivo.py

# V19 (ampliación a posteriori, orden del autor del 2026-12-05): cuándo deja de ser construir la solución y concentración
# territorial; después cifras_clave, documento final y publicación (docs/v19/decisiones.md)
v19:
	$(PY) src/v19/umbral_concentracion.py
	$(PY) src/v19/areas_suelo.py
	$(PY) src/v19/series_nacionales.py
	$(PY) src/v19/revisiones_ine.py
	$(PY) src/v19/reestimacion_hechos.py
	$(PY) src/v19/mapas.py
	$(PY) src/v19/k39_oferta.py
	V19_SIN_CORTE=1 $(PY) src/v19/k40_sensibilidades.py
	$(PY) src/v5/cifras_clave.py
	$(PY) src/documento_final/documento_final.py
	$(PY) src/v19/informe_ejecutivo.py

# V19 K31 (orden del autor del 2026-12-05): base actualizada hasta el corte nuevo (docs/v19/apertura_corte.json) para reestimar V18;
# la reestimación escribe en output/v19/reestimacion/ (src/v19/reestimacion.py) y no toca output/v18
actualizacion_v19:
	$(PY) src/v10/base.py
	$(PY) src/v19/actualizacion.py

check_final:
	$(PY) src/documento_final/check_final.py

revision_externa_2_0:
	$(PY) src/documento_final/revision_externa.py

# V7.1: publicacion/, metodologia/ y reproducir/ se generan desde output/ y docs/ (nunca a mano; tests/v7_1/test_publicacion.py)
publicacion: metadatos
	$(PY) src/v7_1/publicacion.py

# V13: CITATION.cff y .zenodo.json desde proyecto.json (versión pública, fecha y URL del repositorio en un único sitio)
metadatos:
	$(PY) src/v13/metadatos.py

# V13: paquete del depósito en _deposito/ (ignorado): código, salidas, publicacion/, capa pública y data/raw redistribuible
paquete_zenodo:
	$(PY) src/v13/inventario_datos.py
	$(PY) src/v13/paquete_zenodo.py

# V14: datos desde el depósito de Zenodo (URL y DOI de proyecto.json; o el paquete copiado en _descarga/), con verificación sha256
datos:
	$(PY) src/v14/datos.py

# V14: árbol limpio de la versión pública en un repositorio git nuevo (un único commit «Versión 1.0»)
DEST ?= ../vivienda-espana-evidencia
arbol_publico:
	$(PY) src/v14/arbol_publico.py --destino $(DEST)

# V14: paquete para la revisión externa (40 cifras de cifras_clave estratificadas por capa, SEED=20261010)
muestra_revision:
	$(PY) src/v14/muestra_revision.py

# Validación limpia diferida de V7: CON red, UNA sola vez, tras la release del pre-registro (docs/v7/notas_release.md)
evaluate_v7:
	$(PY) src/v7/evaluate_v7.py

# V8: datos (F1) y, al añadirse, herramientas y modelos. Orden en V8_ORDEN (src/v8/<modulo>.py); añadir módulos al final de la lista.
V8_ORDEN := f1_paneles m0_periodos m1_factor_comun m2_svar m3_periodos_var m4_largo_plazo m5_lpiv m6_colinealidad m7_multiverso m8_regional m9_ml f5_atribucion f6_congelar f6_tablas f6_hechos f6_verificador
# V8.1: datos de terceros retirados del repositorio (docs/v8_1/datos_retirados.md): descarga y verifica sha256.
# Necesario antes de `make all` en un clon limpio. Sin red, solo verifica.
datos_terceros:
	$(PY) src/v8_1/datos_terceros.py

# V9-DATOS: descarga (con red) o verifica (sin red) todas las fuentes de data/raw/v9 y consolida data/raw/v9/_manifest.csv
datos_v9:
	$(PY) src/v9/datos_v9.py

# V11-DATOS: descarga o verificación de data/raw/v11 (sin red solo verifica)
datos_v11:
	$(PY) src/v11/datos_v11.py

# V8.1: capa de consulta (consulta/ y llms.txt; nunca a mano; tests en tests/consulta)
consulta:
	$(PY) src/consulta/generar.py

# Validación limpia diferida de V8: CON red, UNA sola vez, tras la release del pre-registro (docs/v8/notas_release.md)
evaluate_v8:
	$(PY) src/v8/evaluate_v8.py

v8:
	@for r in $(V8_ORDEN); do echo ">> src/v8/$$r.py"; $(PY) src/v8/$$r.py || exit 1; done
	$(PY) src/v5/cifras_clave.py
	$(PY) src/v8/render_v8.py

# V10: base única (sin red; las geometrías de entrada se descargan una vez con src/v10/fetch_geo.py)
base:
	$(PY) src/v10/geo.py
	$(PY) src/v10/base.py

# V10: atlas descriptivo (los microdatos solo se recalculan si están en disco; sus agregados están versionados)
atlas:
	@if [ -d data/raw/v9/ine_microdatos/ecv ]; then $(PY) src/v10/atlas_microdatos.py; else echo "[atlas] sin microdatos en disco: se conservan output/v10/atlas/a_*"; fi
	$(PY) src/v10/atlas.py
	$(PY) src/v10/atlas_texto.py
	$(PY) src/v10/tablas_excel.py

figuras:
	$(PY) src/v10/figuras.py

# V10: web estática (GitHub Pages); se construye en web/_site (no versionado)
web:
	$(PY) src/v10/monitor.py --sin-red
	$(PY) src/v10/web.py

# V10 completo en el orden correcto (D9/D10): la base lee publicacion/cifras_clave.csv, que incluye las cifras del atlas,
# y el atlas lee la base; por eso la base se construye antes y después de regenerar cifras_clave y publicacion/.
v10:
	$(MAKE) base atlas
	$(PY) src/v5/cifras_clave.py
	$(MAKE) publicacion
	$(MAKE) base consulta figuras web

# V9 COMPLETO: diseños de identificación (pre-registro docs/v9/hipotesis.md + addendum A1), cotas, hechos, verificador,
# textos, historial y Excel. Sin red; SEED = 20261010. Luego `make publicacion base consulta figuras web` (o `make v10`).
V9_ORDEN = f2_potencia f2b_potencia_addendum d1_zonas d2_turisticos d3_valencia d4_inmigracion d5_tipos d7_hogares f3_capas f4_cotas f5_hechos
v9:
	@for r in $(V9_ORDEN); do echo ">> src/v9/$$r.py"; $(PY) -W ignore src/v9/$$r.py > /dev/null || exit 1; done
	$(PY) src/v5/cifras_clave.py
	$(PY) src/v9/f5_verificador.py
	$(PY) src/v9/render_v9.py
	$(PY) src/v9/f5_historial.py
	$(PY) src/v9/f5_excel.py

# V9: validación Monte Carlo del IC de Rambachan y Roth (lenta; no entra en make v9)
validar_v9:
	$(PY) src/v9/validar_honest_rr.py


# V12: análisis descriptivo (población, propiedad y oferta). Orden en V12_ORDEN (src/v12/<modulo>.py)
V12_ORDEN := f0_correcciones b1_contabilidad b2_flujos b3_hogares b4_oferta b5_propiedad b6_condiciones b7_turismo hechos_v12 ../v5/cifras_clave atlas_v12
v12:
	@for r in $(V12_ORDEN); do echo ">> src/v12/$$r.py"; $(PY) src/v12/$$r.py || exit 1; done

# ------------------------------------------------------------------ V15 (docs/v15/plan.md)
# Cada fase solo ejecuta lo suyo; v15_f4 y v15_f5 exigen la etiqueta prereg-v15 en el remoto en 542b4fd (src/v15/puerta.py y la guarda (d)).
check_v15:
	$(PY) src/v15/check_v15.py

v15_f0:
	$(PY) src/v15/fase.py f0

v15_f1:
	$(PY) src/v15/fase.py f1

v15_f2:
	$(PY) src/v15/fase.py f2

v15_f3:
	$(PY) src/v15/fase.py f3

v15_f4:
	$(PY) src/v15/puerta.py
	$(PY) src/v15/fase.py f4

v15_f5:
	$(PY) src/v15/puerta.py
	$(PY) src/v15/fase.py f5

v15: v15_f0 v15_f1 v15_f2 v15_f3 v15_f4 v15_f5

# ------------------------------------------------------------------ V16 (docs/v16/plan.md)
# Pre-registros internos sin sello externo: v16_f5, v16_f6, v16_f7 y v16 exigen la etiqueta prereg-v16 en el remoto
# (src/v16/etiquetas.py y la guarda (f) del hook).
check_v16:
	$(PY) src/v16/check_v16.py

v16_f0:
	$(PY) src/v16/fase.py f0

v16_f1:
	$(PY) src/v16/fase.py f1

v16_f2:
	$(PY) src/v16/fase.py f2

v16_f3:
	$(PY) src/v16/fase.py f3

v16_f4:
	$(PY) src/v16/fase.py f4

v16_f5:
	$(PY) src/v16/fase.py f5

v16_f6:
	$(PY) src/v16/fase.py f6

v16_f7:
	$(PY) src/v16/fase.py f7

v16: v16_f0 v16_f1 v16_f2 v16_f3 v16_f4 v16_f5 v16_f6 v16_f7

# ------------------------------------------------------------------ V17 (docs/v17/plan.md; se ejecuta dentro de V18, K0)
# Todo a posteriori; la fase 4 no se ejecuta (su contenido va al Documento de Trabajo de V18).
check_v17:
	$(PY) src/v17/check_v17.py

v17_f0:
	$(PY) src/v17/fase.py f0

v17_f1:
	$(PY) src/v17/fase.py f1

v17_f2:
	$(PY) src/v17/fase.py f2

v17_f3:
	$(PY) src/v17/fase.py f3

v17_f4:
	$(PY) src/v17/fase.py f4

v17_f5:
	$(PY) src/v17/fase.py f5

v17: v17_f0 v17_f1 v17_f2 v17_f3 v17_f5

# ------------------------------------------------------------------ V18 (docs/v18/plan.md)
# Pre-registro interno: v18_f3 a v18_f6 y v18 exigen la etiqueta local plan-replicacion-v18 con su commit en la rama remota
# (src/v18/etiqueta.py y la guarda (g) del hook).
check_v18:
	$(PY) src/v18/check_v18.py

v18_f0:
	$(PY) src/v18/fase.py f0

v18_f1:
	$(PY) src/v18/fase.py f1

v18_f2:
	$(PY) src/v18/fase.py f2

v18_f3:
	$(PY) src/v18/fase.py f3

v18_f4:
	$(PY) src/v18/fase.py f4

v18_f5:
	$(PY) src/v18/fase.py f5

v18_f6:
	$(PY) src/v18/fase.py f6

v18: v18_f0 v18_f1 v18_f2 v18_f3 v18_f4 v18_f5 v18_f6
