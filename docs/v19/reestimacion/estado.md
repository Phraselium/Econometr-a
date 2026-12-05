# V19 K31 · Reestimación de V18 con el corte nuevo: estado

Orden del autor del 2026-12-05 (docs/v19/decisiones.md, K31). Topes nuevos en docs/v19/apertura_corte.json.

## Hecho
- La base completa (data/base/hechos.parquet) se reconstruye en la nube con `python src/v10/base.py`; solo falta Incasòl (no
  redistribuible, fuera del repositorio). V18 se reproduce byte a byte con `V19_SIN_CORTE=1` en E5, E7 (LP y BVAR), E8, E9, E12 y F.
- Ventanas atadas al corte (sellado.tope y sellado.desplazamiento): E5 (fin de las ventanas que terminaban en 2023), E7 (fin de la
  muestra trimestral), E8 (valor tasado trimestral, compraventas, población y transacciones municipales), E12 (fin del panel anual) y F
  (fin trimestral). Con el corte de V18 dan exactamente lo mismo que V18.
- src/v19/actualizacion.py, paso A: 2025 en 8 series anuales provinciales (media o suma exacta de sus trimestres): valor tasado,
  iniciadas, terminadas, ocupados y parados de la EPA, IPC de alquiler, compraventas e hipotecas (324 filas sin unidades selladas).
- Primeras reestimaciones (src/v19/reestimacion.py, output/v19/reestimacion/comparacion.csv): E12 con 2025 (N 874 → 912;
  E12-A1 6,51 → 6,45; E12-A2 22,1 → 22,8; clasificaciones sin cambios). E5 sin cambio: el empleo provincial de Eurostat termina en 2023.

- Paso B (src/v19/paso_b_overlay.py) y reestimación completa: 9 de 108 cifras cambian, ninguna de clase (docs/v19/decisiones.md, K31 ·
  Resultado). V19-K31-* en cifras_clave; nota en el anexo de econometría del informe ejecutivo.

## Siguiente
- E2 con Incasòl 2026T2 solo si el autor lo pide (revisión de 2026T1 en el origen; dato no redistribuible, en su PC).
- Cuando el MIVAU publique el valor tasado de 2026T3 (y el BCE nuevos choques), repetir: `python src/v19/paso_b_overlay.py`,
  `python src/v19/reestimacion.py`, `make v19`.
