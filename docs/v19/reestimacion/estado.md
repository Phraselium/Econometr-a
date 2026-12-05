# V19 K31 · Reestimación de V18 con el corte nuevo: estado

Orden del autor del 2026-12-05 (docs/v19/decisiones.md, K31). Topes nuevos en docs/v19/apertura_corte.json.

## Hecho
- La base completa (data/base/hechos.parquet) se reconstruye en la nube con `python src/v10/base.py`; solo falta Incasòl (no
  redistribuible, fuera del repositorio). V18 se reproduce byte a byte con `V19_SIN_CORTE=1` en E5, E7 (LP y BVAR), E8, E9, E12 y F.
- Ventanas atadas al corte (sellado.tope y sellado.desplazamiento): E5 (fin de las ventanas que terminaban en 2023), E7 (fin de la
  muestra trimestral), E8 (valor tasado trimestral, compraventas, población y transacciones municipales), E12 (fin del panel anual) y F
  (fin trimestral). Con el corte de V18 dan exactamente lo mismo que V18.
- src/v19/actualizacion.py, paso A: 2025 en 8 series anuales provinciales (media o suma exacta de sus trimestres): valor tasado,
  iniciadas, terminadas, ocupados y parados de la EPA, IPC de alquiler, compraventas e hipotecas (389 filas).
- Primeras reestimaciones (src/v19/reestimacion.py, output/v19/reestimacion/comparacion.csv): E12 con 2025 (N 874 → 912;
  E12-A1 6,51 → 6,45; E12-A2 22,1 → 22,8; clasificaciones sin cambios). E5 sin cambio: el empleo provincial de Eurostat termina en 2023.

## Siguiente
- Descargas del PC del autor (scripts fetch_* del repositorio, FORCE=1) a data/raw/v19/actualizacion_20261205/ y paso B de
  src/v19/actualizacion.py (2026T3 en las series trimestrales nacionales y provinciales).
- Empleo provincial de Eurostat 2024 (src/v18/estimacion/e359_adquisicion.py) para E5.
- E8: con el corte nuevo exige el valor tasado provincial de 2026T3 (hoy termina en 2026T2: E8-R1 no estimable hasta la descarga).
- E2: Incasòl solo en el PC del autor; reestimar allí o dejarlo fuera con el motivo.
- Después: comparación completa, ERRATA, cifras_clave (ids nuevos V19-K31-* o sustitución, decisión en K31) e informe.
