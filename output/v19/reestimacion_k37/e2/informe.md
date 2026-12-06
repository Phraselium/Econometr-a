# V18 · E2 · Topes al alquiler (Ley 11/2020 de Cataluña, Incasòl)

**Análisis V18; capa C4; pre-registro interno plan-replicacion-v18.** Nivel de evidencia EXPLORATORIO. La clasificación V18 va en el campo `clasificacion_v18` y no cambia la capa.
I8: la réplica ciega de E2-R1 coincide (output/v18/replica/e2_r1); E2-R1c no tiene réplica ciega y su clase es provisional hasta I8. Código: `src/v18/estimacion/e2_topes.py` (+ `e2_datos.py`, `e2_diseno.py`, `e2_estim.py`, `e2_salidas.py`, `_e2e8_comun.py`); SEED 20261010; sin red; 65 s.

## 1. Resumen
- **E2-R1 (principal)**: coeficiente de Reg × Post sobre el log de la renta media de contratos nuevos = **-0.0412** (IC95 de Webb -0.0526; -0.0298; p tras Holm 0.00057). Clase V18: **SUGESTIVO**. Razón con la referencia (−0,045 de Jofre-Monseny et al., 2023): 0.92, etiqueta «coherente» (razón en [1/3; 3]; no interviene en la clase).
- **E2-R1c (contratos por 1.000 habitantes)**: 0.0173 (IC95 -0.0217; 0.0545), sin significación (p Holm 1.000). Clase V18: **ASOCIACIÓN**; el TOST con δ = 0,05 no se cumple (IC90 -0.0161; 0.0507).
- **Reversión** tras la STC 37/2022 (2022T2-2023T4): coeficiente -0.0063 (p 0.361): el nivel vuelve al previo; no se aplica el tope de la adenda.
- **No estimables por variación o por datos**: E2-A1 (MDE — > 0,0298), E2-A2 (11 municipios tratados con EMAL, sin 3 trimestres posteriores en todas las cohortes), E2-A3 (2 controles), E2-A4 (MDE 0.0325 > 0,027), E2-R2, E2-R2s, E2-R2-X1 y E2-A5 (datos). La ampliación A1 («provisional, sin difundir») no se estima: no hay cifra que difundir.
- Ninguna estimación IDENTIFICADO: no hay contradicción con una conclusión publicada (parada G no activada).

## 2. Qué se ha leído y qué queda fuera (sellado)
- Toda serie pasa por `sellado.filtrar` (tope temporal de docs/v18/sellado_v18.json y exclusión de unidades de v6, V15 y V16) y por `holdout.excluir_sellados_v6`. No se lee `data/sealed` ni se ejecuta ningún `evaluate_*`.
- Cataluña no tiene provincia sellada en v6. Los bloques de V15 y V16 están abiertos para los modelos (V19 K37): no queda fuera ningún municipio catalán: de los 61 de la Ley 11/2020 quedan 61 con Incasòl trimestral.
- Barcelona ciudad (08019), que tiene distritos sellados, queda fuera de la principal (criterio de JMS) y entra en la variante v2: el total municipal de esa ciudad es una fuga declarada (adenda 1.5).
- Incasòl público: trimestral solo desde 2019T1 (anual desde 2007); la ventana de JMS (2016T1-2022T1) no existe en nuestros datos y la principal es 2019T1-2022T1 (adenda R-1).

## 3. Estimabilidad (adenda 1.3), calculada antes de mirar los coeficientes
MDE80: R = 2.000 reasignaciones placebo del tratamiento con el número y el calendario reales (σ y dependencia «ya vistas», tomadas del propio panel de entrenamiento; V15 y V16 publican la sd placebo del ATT y no la σ residual de este resultado). El MDE es optimista: no incluye los choques de comarca.

| id | n_tratados | n_controles | minimo_datos | mde80 | umbral | estimable |
|---|---|---|---|---|---|---|
| E2-R1 | 59 | 112 | 59 tratados y 112 controles (mínimo 30 y 30) | 0.0188 | 0.0450 | True |
| E2-R1c | 59 | 182 | 59 tratados y 182 controles (mínimo 30 y 30) | 0.0735 | 0.1000 | True |
| E2-A1 | 26 | 2 | 26 tratados y 2 nunca tratados (CS exige controles propios) | — | 0.0298 | False |
| E2-A2 | 11 | 9 | 11 municipios tratados con EMAL no sellados (mínimo 10) y trimestres posteriores por cohorte … (mínimo 3) | — | 0.0298 | False |
| E2-A3 | 49 | 2 | 49 tratados y 2 controles en la serie municipal de MIVAU | — | 0.1000 | False |
| E2-A4 | 102 | 21 | 102 cerca (< 10 km) y 21 lejos (> 25 km) | 0.0325 | 0.0270 | False |

## 4. Resultados de las especificaciones estimadas
| id | n_tratados | n_controles | coef | ic95_lo | ic95_hi | p_webb | p_i7 | p_holm | clase |
|---|---|---|---|---|---|---|---|---|---|
| E2-R1 | 59 | 112 | -0.0412 | -0.0526 | -0.0298 | 0.0001 | 0.0001 | 0.0006 | SUGESTIVO |
| E2-R1c | 59 | 182 | 0.0173 | -0.0217 | 0.0545 | 0.3660 | 0.5197 | 1.0000 | ASOCIACIÓN |
| E2-P-D1b | 60 | 181 | -0.0585 | -0.0742 | -0.0428 | 0.0001 | 0.0001 | 0.0006 | no se clasifica |
| E2-P-D1b-c | 60 | 356 | -0.0132 | -0.0701 | 0.0430 | 0.6556 | 0.9310 | 1.0000 | no se clasifica |

p_i7 = p de Webb con el valor crítico corregido por el tamaño de Monte Carlo (cs_webb, cat_trim_M: 0,071, banda «con valor crítico corregido»). Holm sobre la familia E2 (m = 4 tras las comprobaciones previas: E2-R1, E2-R1c, E2-P-D1b, E2-P-D1b-c). Las coprincipales P no se clasifican; la cifra publicada de V9-D1b (−0,0585 en renta y −0,0132 en contratos, con 60 y 181 unidades) va al lado y se reproduce en la muestra V18 con CS.

Inferencias alternativas de E2-R1: Webb por conglomerado espacial de 42 grupos (sustituto de las comarcas, que no están en el repositorio) p = 0.0005; aleatorización entre municipios p = 0.0001 y dentro del conglomerado p = 0.0001; EE de Conley a 10 km = 0.00602 (CR1 0.00597); Driscoll-Kraay p = 0.00002 (rótulo «no fiable»: NO APTO en su Monte Carlo).

## 5. Pruebas B4 de E2-R1
**Estudio de eventos** (coeficientes Reg × 1[t = k], base 2019T4; k = 0..12 es 2019T1..2022T1; k = 6 es 2020T3, la anticipación):

| periodo | coef | se |
|---|---|---|
| 2019T1 | 0.0114 | 0.0124 |
| 2019T2 | 0.0141 | 0.0121 |
| 2019T3 | 0.0103 | 0.0114 |
| 2020T1 | 0.0281 | 0.0116 |
| 2020T2 | 0.0015 | 0.0142 |
| 2020T3 | 0.0240 | 0.0123 |
| 2020T4 | -0.0103 | 0.0125 |
| 2021T1 | -0.0551 | 0.0119 |
| 2021T2 | -0.0421 | 0.0142 |
| 2021T3 | -0.0344 | 0.0135 |
| 2021T4 | -0.0217 | 0.0143 |
| 2022T1 | -0.0175 | 0.0126 |

- Pretendencias (cinco adelantos, contraste conjunto con covarianza agrupada): p = 0.237.
- Potencia de Roth: pendiente lineal previa detectable al 80 % = 0.0087 por trimestre; el sesgo que implicaría en la ventana posterior (0.0568) supera la mitad de |referencia| (0,0225): prueba débil (tope SUGESTIVO).
- Placebo de fecha (anual 2014-2019, adopción falsa en 2017): coeficiente 0.0121, p = 0.073, de signo contrario al principal.
- Placebo de resultado (población de 65 años o más por municipio y año; contratos de locales): sin dato en el repositorio. El sustituto de la renta IRPF solo cubre la C. Valenciana: no realizable. Prueba débil.
- Honest DiD (muestra comprimida sin 2020T1-2020T3; previos 2019T1-T3; referencia 2019T4). Según el Monte Carlo de V18 solo M̄ = 0 es apto; con M̄ = 0,5 y 1 es válido pero conservador (tamaño ≈ 0): se publica y no decide (adenda 1.12; desviación D2):

| M̄ | IC95 | excluye 0 | lectura |
|---|---|---|---|
| 0.0 | (-0.0492; -0.0111) | True | apto (Monte Carlo) |
| 0.5 | (-0.0743; 0.0317) | False | válido pero conservador: informativo, no criterio |
| 1.0 | (-0.1225; 0.0811) | False | válido pero conservador: informativo, no criterio |

- I de Moran de los residuos medios por municipio (5 vecinos más próximos): I = 0.024 (E[I] = -0.006), p unilateral = 0.234: no hay autocorrelación espacial positiva significativa de los residuos medios. Se publican igualmente Webb por conglomerado espacial, aleatorización dentro del conglomerado y Conley, porque el Monte Carlo de V18 mide un sobrerrechazo de la agrupación por municipio con choques de comarca (tamaño 0,071).
- Honest DiD en la variante anual (E2-R1-v8; previos 2014-2018, referencia 2019, posterior 2021): M̄ = 0: (-0.0483; -0.0172); M̄ = 0.5: (-0.0596; -0.0057); M̄ = 1: (-0.0754; 0.0102).
- Reversión tras la STC 37/2022: coeficiente en 2022T2-2023T4 = -0.0063 (p 0.361); coeficiente de la vigencia en ese panel -0.0406.
- Robustez: el signo coincide con el de la principal en 11 de 11 variantes estimadas; el IC95 (CR1) no solapa con el de la principal en: E2-R1-v9.

## 6. Variantes enumeradas (anexo A) y holgura
Ajuste de Benjamini-Yekutieli al 10 % dentro de cada identificador (q_by). Webb con 1.999 réplicas.

| id | nota | estado | n_tratados | n_controles | coef | ic95_lo | ic95_hi | p_webb | q_by |
|---|---|---|---|---|---|---|---|---|---|
| E2-R1-v1 | [V] sin 2020T1-2020T3 | estimada | 59 | 112 | -0.0393 | -0.0522 | -0.0264 | 0.0005 | 0.0018 |
| E2-R1-v2 | [U] con Barcelona ciudad | estimada | 60 | 112 | -0.0418 | -0.0536 | -0.0300 | 0.0005 | 0.0018 |
| E2-R1-v3 | [C] controles por covariables (vecino más cercano) | estimada | 59 | 11 | -0.0241 | -0.0351 | -0.0131 | 0.0010 | 0.0033 |
| E2-R1-v4 | [C] controles a más de 10 km | estimada | 59 | 79 | -0.0624 | -0.0758 | -0.0491 | 0.0005 | 0.0018 |
| E2-R1-v5 | [C] sin paro registrado (sin covariables) | estimada | 59 | 112 | -0.0411 | -0.0530 | -0.0292 | 0.0005 | 0.0018 |
| E2-R1-v6 | [C] densidad HUT 2019 × posterior | estimada | 59 | 112 | -0.0407 | -0.0523 | -0.0290 | 0.0005 | 0.0018 |
| E2-R1-v7 | [E] anticipación desde 2019T2 | estimada | 59 | 112 | -0.0416 | -0.0620 | -0.0211 | 0.0005 | 0.0018 |
| E2-R1-v8 | [V] anual 2014-2021 con Honest DiD | estimada | 60 | 194 | -0.0330 | -0.0486 | -0.0175 | 0.0005 | 0.0018 |
| E2-R1-v9 | [M] SERPAVI municipal anual 2016-2021 | estimada | 60 | 178 | -0.0045 | -0.0154 | 0.0064 | 0.3550 | 1.0000 |
| E2-R1-v10 | [P] ponderada por contratos de 2019 | estimada | 59 | 112 | -0.0359 | -0.0468 | -0.0251 | 0.0005 | 0.0018 |
| E2-R1-v11 | [U] sin el 1 % de municipios con más contratos | estimada | 57 | 112 | -0.0409 | -0.0528 | -0.0290 | 0.0005 | 0.0018 |
| E2-R1c-v1 | [M] contratos por hogar inquilino: la variable (hogares en alquiler del Censo 2021 por mun | estimada a posteriori (B6) | — | — | — | — | — | — | — |
| E2-R1c-v2 | [E] PPML | estimada | 59 | 182 | 0.0138 | -0.0292 | 0.0567 | — | — |
| E2-R1c-v3 | [V] sin 2020T1-2020T3 | estimada | 59 | 182 | -0.0051 | -0.0510 | 0.0409 | 0.8130 | 1.0000 |
| E2-R1c-v4 | [U] con Barcelona | estimada | 60 | 182 | 0.0196 | -0.0203 | 0.0595 | 0.3195 | 0.9585 |

## 7. Clasificación (I1-I8 revisados)
- **E2-R1: SUGESTIVO.** Razones: potencia de Roth: el sesgo implicado por la pendiente detectable supera la mitad de |referencia|; placebo de fecha p = 0.073; placebo de resultado sin dato en el repositorio; IC95 de alguna robustez no solapa con el principal; tope SUGESTIVO por corrección de un fallo conocido de V9-D1b: grupo de control y ventana (adenda 1.6; Honest M̄ de ruptura 0,5).
- **E2-R1c: ASOCIACIÓN.** Razones: potencia de Roth: el sesgo implicado por la pendiente detectable supera la mitad de |referencia|; placebo de fecha p = 0.001; placebo de resultado sin dato en el repositorio; mismo signo en 67% de las variantes enumeradas (< 80 %); la diferencia persiste tras la STC 37/2022 (coeficiente +0.0661, p = 0.003): tope de la adenda, AD-E2-R1 (línea 581); el placebo de fecha (adopción falsa en 2017) es significativo (coeficiente -0.0691, p = 0.0008): el diseño no es creíble para este resultado (K7). Lectura: coeficiente no significativo; no hay clase SUGESTIVO sin significación (K7): al no superar I1-I5 (placebo de fecha, persistencia tras la STC) la clase es ASOCIACIÓN, no NO CONCLUYENTE.
- I6 se publica como etiqueta (razón con la referencia); no interviene en la clase ni en B5.
- I8: la réplica ciega de E2-R1 coincide (output/v18/replica/e2_r1); E2-R1c no tiene réplica ciega y su clase es provisional hasta I8. El lenguaje de ambas cifras es el de una asociación estimada.

## 8. Desviaciones y lecturas de las reglas (se recogen en docs/v18/desviaciones.md)
- **D1 (corregida en K9). Paro registrado.** La versión anterior de esta desviación («el paro de 2020 no está en la base») era falsa: el fichero mensual del SEPE por municipio (fichero paro_registrado_municipio_mensual.csv.gz de sepe_municipios, v9) cubre 2006-2026. La principal lleva ln(1 + paro) como media trimestral de los meses del fichero (adenda R-1); falta diciembre de 2020 en el fichero, así que 2020T4 es la media de octubre y noviembre. E2-R1-v5 («sin paro») es ahora una variante estimada y desaparece la holgura E2-R1-h1. Los ERTE por municipio no están en el repositorio.
- **D2. Honest DiD.** Se aplica la lectura de la adenda 1.12 y del Monte Carlo de V18: solo M̄ = 0 es apto; el criterio de I3 «IC con M̄ = 1 excluye el cero» no es evaluable (tamaño 0 con M̄ ≥ 0,5). I3 se juzga con las pretendencias y la potencia de Roth.
- **D3. Comarcas.** No están en el repositorio: 42 conglomerados de k-medias sobre los centroides de los 947 municipios (SEED 20261010) sustituyen a las comarcas en la inferencia alternativa.
- **D4. Entradas y salidas del régimen.** La lista de la Ley 11/2020 del repositorio no identifica municipios que entraron o salieron; no se pudo reconstruir con el DOGC (sin red). Se dice.
- **D5. Hogares en alquiler del Censo 2021** (E2-R1c-v1): la variable no tenía entrada en docs/v18/sellado_v18.json cuando se estimó la principal; se añadió DESPUÉS de la etiqueta (desviación B6-1) y la variante se estima a posteriori en `e2_robustez.py` (sección «Robustez B6» de este informe).
- **D6. Población** para contratos por 1.000 habitantes: padrón municipal (tope 2022 de la regla de sellado); en la reversión de 2023 se mantiene la de 2022.
- **D7. Códigos INE de MIVAU.** Los ficheros municipales de MIVAU solo traen nombres; el código se asigna por nombre dentro de su comunidad con el diccionario oficial del INE (3 de 205 sin resolver). Solo afecta a E2-A3 (no estimable).
- **D8. Lectura de la regla de clasificación (revisada en B6, K7).** Antes se aplicaba SUGESTIVO a un coeficiente sin significación con alguna prueba débil; tras la ronda 1 el autor decidió (K7) que no existe «SUGESTIVO sin significación»: un no significativo es NO CONCLUYENTE si supera I1-I5 y ASOCIACIÓN si no (opción `nulo_sin_sugestivo` de `clasificar`). Cambia E2-R1c: SUGESTIVO → ASOCIACIÓN.
- **D9. Coprincipales sin estimar.** E2-P-H1, E2-P-H2, E2-P-D1c y E2-P-Q1c heredan la no estimabilidad de la principal que acompañan (misma variación).

## 9. Limitaciones
- **Frase de limitación (K9; obligatoria al difundir la cifra principal, tal cual):** «Entre 2020T4 y 2022T1, la renta media de los contratos nuevos registrados en el Incasòl en los 49 municipios sujetos a la Ley 11/2020 (sin Barcelona ciudad) se situó, respecto a 2019, un 3,8 % por debajo (log −0,038; IC95 −0,051 a −0,026) de la de municipios catalanes no regulados con mercado tensionado. La diferencia no es estable: es máxima en 2021T1 (−0,058), se reduce de forma gradual hasta no distinguirse de cero en 2022T1, antes de la STC 37/2022, sin cambio posterior, y baja a −0,023 (IC95 −0,045 a −0,001) cuando se permiten trayectorias trimestrales distintas según el tamaño del municipio. Con estos datos no se separa la parte asociada a la norma de un choque transitorio de la COVID-19 en los municipios grandes ni de un cambio en la composición de los contratos registrados, y la sensibilidad a tendencias diferenciales (Honest DiD con M̄ ≥ 0,5) no es evaluable con la potencia disponible. La magnitud coincide con la de Jofre-Monseny et al. (2023), que usan el mismo registro y el mismo episodio. Clase V18: SUGESTIVO; capa del proyecto C4.»
- Incasòl público solo da la renta media por municipio y trimestre, sin renta anterior, superficie ni tipo de contrato: no se separa composición de precio y no se contrasta el desvío a la temporada.
- La COVID coincide con el posterior; el control de JMS se define por el crecimiento de la renta de 2014-2019 (criterio legal de mercado tensionado), lo que condiciona la comparación (la coprincipal V9-D1b, sin ese criterio, da un coeficiente mayor).
- Las 4 provincias catalanas no bastan como clusters; la unidad de agrupación es el municipio.

## 10. Datos que los desbloquearían
Microdatos de contratos del registro de fianzas con renta, renta anterior, superficie y tipo de contrato (tareas_autor, punto 4); compraventas municipales de todos los municipios; EMAL y zonas tensionadas con más trimestres posteriores; evaluación diferida de H1 y H2 de V15 para A1.

## Robustez B6 (a posteriori)

Pruebas pedidas por la ronda 1 del abogado del diablo (hallazgos 1, 2, 4, 5 y 6; docs/v18/revision_estimaciones/ronda1_e2_e8.md). **Se declaran a posteriori**: se añadieron después de ver los
resultados de E2, no cambian la especificación principal ni su clase por sí solas y entran como robustez (desviación B6-2 de docs/v18/desviaciones_e2_e8.md). Código: `src/v18/estimacion/e2_robustez.py`;
SEED 20261010; 23 s; inferencia de Webb con 4.999 réplicas por municipio en las variantes (9.999 en E2-R1c-v1) y 999 placebos de Conley-Taber en el SDID. q_bh: Benjamini-Hochberg al 10 % sobre las variantes de la renta de esta sección (B6b, B6c-1 a B6c-3, B6d; exploratorias);
los diagnósticos, los placebos y E2-R1c-v1 (una sola variante) llevan su p propio, sin ajuste. Análisis V18; capa C4; nivel de evidencia EXPLORATORIO.

### Lectura
- (a) Tendencia: el coeficiente por trimestre sube +0.0095 por trimestre en 2021T1-2022T1 (IC95 0.0042; 0.0147; p = 0.001): ya durante la vigencia pierde magnitud trimestre a trimestre (ajustado: -0.0541 en 2021T1); con la ventana 2020T4-2022T1 la pendiente es +0.0032 (p = 0.153). El coeficiente medio de la principal (-0.0412) no describe un nivel estable. Salto en 2022T2 sobre la extrapolación de la recta: -0.0104 (IC95 -0.0338; 0.0131; p = 0.384): observado -0.0171 frente a -0.0068 extrapolado; media 2022T2-2022T4: -0.0042 (p = 0.722). El observado es MÁS negativo que la extrapolación (no hay una desaparición abrupta del coeficiente en 2022T2): no se detecta un salto en la fecha de la STC a este nivel de potencia, y el coeficiente se aproxima a cero de forma gradual.
- (b) Covariables por trimestre: B6b-1 -0.0408 (IC95 -0.0525; -0.0292; p Webb 0.0002); B6b-2 -0.0304 (IC95 -0.0496; -0.0112; p Webb 0.0026); B6b-3 -0.0311 (IC95 -0.0501; -0.0121; p Webb 0.0026); B6b-4 -0.0309 (IC95 -0.0502; -0.0117; p Webb 0.0026); principal -0.0412. HUT × trimestre deja el coeficiente en -0.0408 (por debajo de −0,03); ln(población) × trimestre lo reduce a -0.0304 (queda por debajo de −0,03, criterio de la ronda), con IC95 que no llega a cero (límite superior -0.0112).
- (c) Controles emparejados: B6c-1 -0.0507 (p Webb 0.0002; pretendencias p = 0.88); B6c-2 -0.0462 (p Webb 0.0004; pretendencias p = 0.14); B6c-3 -0.0470 (p Webb 0.0002; pretendencias p = 0.91). Placebo de 2017: sin tendencia +0.0121 (p = 0.073); con tendencia propia de los regulados +0.0270 (p = 0.017, de signo contrario al de la principal); con tendencia y controles emparejados +0.0081 (p = 0.447). El placebo de signo contrario indica que los regulados subían más que los controles en 2017-2019 (lo que, si se revierte, sesgaría hacia un coeficiente más negativo); el emparejamiento por ese crecimiento no reduce el coeficiente.
- (d) SDID: B6d-1 τ = -0.0438 (Conley-Taber p = 0.001, mínimo posible 0,001; razón de variabilidad previa 0.46, conservadora (tratados menos variables que los controles); donantes efectivos 111 de 112; DiD simple -0.0411); B6d-2 τ = -0.0502 (Conley-Taber p = 0.001, mínimo posible 0,001; razón de variabilidad previa 0.47, conservadora (tratados menos variables que los controles); donantes efectivos 179 de 181; DiD simple -0.0500). Los pesos de unidad quedan casi uniformes (la regularización de ζ es fuerte con 59 tratados): SDID reproduce al DiD y no cambia la lectura; la dependencia del control (hallazgo 5) se aborda mejor con B6c.
- (e) E2-R1c-v1: -0.0180 (IC95 -0.0709; 0.0348; p Webb 0.4807); en la misma muestra con la población como denominador -0.0138 (p Webb 0.5866); la R1c principal, con 182 controles, da +0,0173. Criterio de AD-E2 (caída ≥ 5 % con p < 0,05): no se cumple, pero el IC95 incluye caídas mayores que 5 % (hasta -0.071): no se descarta el desvío a la temporada o a no depositar la fianza. mínimo 30/30: True; MDE80 0.0630 (umbral 0.10, 2δ).

### Tabla
| id | rol | n_tratados | n_controles | coef | se | p_cr1 | p_webb | ic95_lo | ic95_hi | q_bh |
|---|---|---|---|---|---|---|---|---|---|---|
| E2-R1-B6a-14T-2021T1-2022T1-pendiente | diagnóstico | 59 | 112 | 0.0095 | 0.0027 | 0.0005 | — | 0.0042 | 0.0147 | — |
| E2-R1-B6a-14T-2021T1-2022T1-salto-2022T2 | diagnóstico | 59 | 112 | -0.0104 | 0.0119 | 0.3838 | — | -0.0338 | 0.0131 | — |
| E2-R1-B6a-14T-2020T4-2022T1-pendiente | diagnóstico | 59 | 112 | 0.0032 | 0.0022 | 0.1531 | — | -0.0012 | 0.0075 | — |
| E2-R1-B6a-14T-2020T4-2022T1-salto-2022T2 | diagnóstico | 59 | 112 | 0.0001 | 0.0117 | 0.9903 | — | -0.0230 | 0.0232 | — |
| E2-R1-B6a-20T-2021T1-2022T1-pendiente | diagnóstico | 59 | 108 | 0.0087 | 0.0027 | 0.0013 | — | 0.0034 | 0.0139 | — |
| E2-R1-B6a-20T-2021T1-2022T1-salto-2022T2 | diagnóstico | 59 | 108 | -0.0112 | 0.0119 | 0.3475 | — | -0.0347 | 0.0123 | — |
| E2-R1-B6a-20T-2021T1-2022T1-salto-2022T2-2022T4 | diagnóstico | 59 | 108 | -0.0042 | 0.0117 | 0.7223 | — | -0.0274 | 0.0190 | — |
| E2-R1-B6a-20T-2020T4-2022T1-pendiente | diagnóstico | 59 | 108 | 0.0024 | 0.0022 | 0.2759 | — | -0.0019 | 0.0066 | — |
| E2-R1-B6a-20T-2020T4-2022T1-salto-2022T2 | diagnóstico | 59 | 108 | -0.0010 | 0.0117 | 0.9352 | — | -0.0240 | 0.0221 | — |
| E2-R1-B6a-20T-2020T4-2022T1-salto-2022T2-2022T4 | diagnóstico | 59 | 108 | 0.0124 | 0.0110 | 0.2620 | — | -0.0093 | 0.0341 | — |
| E2-R1-B6b-1 | variante | 59 | 112 | -0.0408 | 0.0059 | 0.0000 | 0.0002 | -0.0525 | -0.0292 | 0.0006 |
| E2-R1-B6b-2 | variante | 59 | 112 | -0.0304 | 0.0097 | 0.0021 | 0.0026 | -0.0496 | -0.0112 | 0.0026 |
| E2-R1-B6b-3 | variante | 59 | 112 | -0.0311 | 0.0096 | 0.0015 | 0.0026 | -0.0501 | -0.0121 | 0.0026 |
| E2-R1-B6b-4 | variante | 59 | 112 | -0.0309 | 0.0097 | 0.0018 | 0.0026 | -0.0502 | -0.0117 | 0.0026 |
| E2-R1-B6c-1 | variante | 59 | 43 | -0.0507 | 0.0120 | 0.0001 | 0.0002 | -0.0745 | -0.0268 | 0.0006 |
| E2-R1-B6c-2 | variante | 59 | 37 | -0.0462 | 0.0105 | 0.0000 | 0.0004 | -0.0669 | -0.0254 | 0.0009 |
| E2-R1-B6c-3 | variante | 59 | 96 | -0.0470 | 0.0072 | 0.0000 | 0.0002 | -0.0613 | -0.0327 | 0.0006 |
| E2-R1-B6c-4 | placebo | 60 | 197 | 0.0121 | 0.0067 | 0.0732 | — | -0.0011 | 0.0254 | — |
| E2-R1-B6c-5 | placebo | 60 | 197 | 0.0270 | 0.0112 | 0.0170 | — | 0.0049 | 0.0491 | — |
| E2-R1-B6c-6 | placebo | 60 | 43 | 0.0081 | 0.0105 | 0.4465 | — | -0.0129 | 0.0290 | — |
| E2-R1-B6d-1 | variante | 59 | 112 | -0.0438 | 0.0091 | — | 0.0010 | -0.0617 | -0.0259 | 0.0015 |
| E2-R1-B6d-2 | variante | 59 | 181 | -0.0502 | 0.0086 | — | 0.0010 | -0.0666 | -0.0338 | 0.0015 |
| E2-R1c-v1 | variante | 59 | 44 | -0.0180 | 0.0266 | 0.4995 | 0.4807 | -0.0709 | 0.0348 | — |
| E2-R1c-v1-ref | referencia | 59 | 44 | -0.0138 | 0.0265 | 0.6043 | 0.5866 | -0.0663 | 0.0388 | — |

### Notas por fila
| id | nota |
|---|---|
| E2-R1-B6a-14T-2021T1-2022T1-pendiente | coeficiente ajustado al inicio de la ventana -0.0541 |
| E2-R1-B6a-14T-2021T1-2022T1-salto-2022T2 | observado -0.0171; extrapolado -0.0068 |
| E2-R1-B6a-14T-2020T4-2022T1-pendiente | coeficiente ajustado al inicio de la ventana -0.0362 |
| E2-R1-B6a-14T-2020T4-2022T1-salto-2022T2 | observado -0.0171; extrapolado -0.0173 |
| E2-R1-B6a-20T-2021T1-2022T1-pendiente | coeficiente ajustado al inicio de la ventana -0.0527 |
| E2-R1-B6a-20T-2021T1-2022T1-salto-2022T2 | observado -0.0204; extrapolado -0.0092 |
| E2-R1-B6a-20T-2021T1-2022T1-salto-2022T2-2022T4 | observado -0.0047; extrapolado -0.0005 |
| E2-R1-B6a-20T-2020T4-2022T1-pendiente | coeficiente ajustado al inicio de la ventana -0.0337 |
| E2-R1-B6a-20T-2020T4-2022T1-salto-2022T2 | observado -0.0204; extrapolado -0.0195 |
| E2-R1-B6a-20T-2020T4-2022T1-salto-2022T2-2022T4 | observado -0.0047; extrapolado -0.0171 |
| E2-R1-B6b-1 | principal -0.0412; criterio de la ronda: por debajo de −0,03: sí |
| E2-R1-B6b-2 | principal -0.0412; criterio de la ronda: por debajo de −0,03: sí |
| E2-R1-B6b-3 | principal -0.0412; criterio de la ronda: por debajo de −0,03: sí |
| E2-R1-B6b-4 | principal -0.0412; criterio de la ronda: por debajo de −0,03: sí |
| E2-R1-B6c-1 | pretendencias (contraste conjunto) p = 0.885; principal -0.0412 |
| E2-R1-B6c-2 | pretendencias (contraste conjunto) p = 0.143; principal -0.0412 |
| E2-R1-B6c-3 | pretendencias (contraste conjunto) p = 0.910; principal -0.0412 |
| E2-R1-B6c-4 | adopción falsa en 2017; el coeficiente principal del placebo sin tendencia fue +0,0146 (p = 0,056), de signo contrario al de la principal |
| E2-R1-B6c-5 | adopción falsa en 2017; el coeficiente principal del placebo sin tendencia fue +0,0146 (p = 0,056), de signo contrario al de la principal |
| E2-R1-B6c-6 | adopción falsa en 2017; el coeficiente principal del placebo sin tendencia fue +0,0146 (p = 0,056), de signo contrario al de la principal |
| E2-R1-B6d-1 | τ(SDID) -0.0438; DiD simple en los mismos periodos -0.0411; razón de variabilidad previa tratados/controles 0.46 (conservadora (tratados menos variables que los controles)); donantes efectivos 111.1; 53 donantes en cada placebo (M |
| E2-R1-B6d-2 | τ(SDID) -0.0502; DiD simple en los mismos periodos -0.0500; razón de variabilidad previa tratados/controles 0.47 (conservadora (tratados menos variables que los controles)); donantes efectivos 179.2; 122 donantes en cada placebo ( |
| E2-R1c-v1 | pretendencias p = 0.418; MDE80 0.0630; criterio AD-E2 (cae ≥ 5 % con p < 0,05): no |
| E2-R1c-v1-ref | pretendencias p = 0.399; MDE80 0.0630; criterio AD-E2 (cae ≥ 5 % con p < 0,05): no |

### Cómo se hizo
- **(a)** Estudio de eventos (base 2019T4) en los paneles equilibrados 2019T1-2022T2 (14 trimestres) y 2019T1-2023T4 (20): la recta se ajusta por mínima distancia (GLS con la covarianza agrupada por municipio) a los coeficientes de 2021T1-2022T1 (y, como variante, de 2020T4-2022T1); el salto es el coeficiente de 2022T2 menos el valor de la recta extrapolada, con su error típico conjunto (t de G−1 gl). La muestra de estos paneles es menor que la de la principal porque exige contratos en más trimestres.
- **(b)** Covariables por trimestre: x_i × 1[t = k] para cada trimestre; la densidad HUT usa IDESCAT 2019 (sin dato = 0) entre los habitantes del padrón de 2019; la población municipal del padrón está en el repositorio. B6b-4 añade el paro registrado de 2019 (los ERTE por municipio no están en el repositorio).
- **(c)** Emparejamiento con reposición por el crecimiento anual de la renta 2017-2019 (y 2014-2017 en B6c-2) con el conjunto de no regulados sin el criterio de crecimiento de JMS; el peso del control es el número de veces elegido. El placebo de 2017 usa Incasòl anual 2014-2019, adopción falsa en 2017, con y sin una tendencia lineal propia de los regulados.
- **(d)** SDID con los pesos de unidad ω (símplex, con regularización) y de tiempo λ de `sdid.py`; pre = 2019T1-2020T2, post = 2020T4-2022T1 (como la principal; 2020T3 queda fuera). La inferencia por placebos de Conley-Taber solo es válida si los tratados son intercambiables con los controles (Monte Carlo de V18): se rotula la razón de variabilidad temporal previa entre tratados y controles. Con JMS hay pocos donantes por placebo.
- **(e)** E2-R1c-v1: estimabilidad (mínimo de 30/30 y MDE80 frente al umbral 2δ = 0,10) calculada antes del coeficiente. Como el denominador (hogares inquilinos) es fijo en el tiempo, lo absorbe el efecto fijo de municipio: la variante equivale al log de contratos en la muestra de municipios con Censo 2021 (de 10.000 habitantes o más), y su contribución es el cambio de muestra y de unidades.

### Qué dicen estas pruebas sobre la clase de E2-R1
- Prueba 1 de la ronda (tendencia y salto): pendiente significativa; salto en 2022T2 sobre la extrapolación no distinguible.
- Prueba 2 (COVID y turismo por trimestre): HUT × trimestre -0.0408 (por debajo de −0,03); ln(población) × trimestre -0.0304 (por debajo de −0,03).
- Placebo de 2017 con tendencia propia: +0.0270 (p = 0.017), de signo contrario al de la principal: no activa el fallo decisivo del plan (que exige el mismo signo); con controles emparejados el coeficiente de la principal sigue entre -0.0507 y -0.0462.
- Reglas escritas del plan (líneas 118-130): ninguna de estas pruebas es un fallo decisivo ni un tope pre-registrado; ninguna variante cambia de signo; las pretendencias de las muestras emparejadas son compatibles con cero. Por las reglas escritas, la clase provisional de E2-R1 sigue siendo SUGESTIVO. Las pruebas 1 y 2 limitan la lectura: el coeficiente no es un nivel estable (pierde magnitud durante la vigencia) y con ln(población) × trimestre baja a -0.0304. La propuesta del abogado («ASOCIACIÓN si fallan las pruebas 1-2») usa un criterio (por debajo de −0,03) que no estaba en el pre-registro: aplicado literalmente, la prueba 2 no falla.
