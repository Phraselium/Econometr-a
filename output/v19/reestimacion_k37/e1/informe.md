# V18 · E1 · Vivienda turística (Barcelona con registro HUT y SERPAVI; otras ciudades no selladas)

**Análisis V18; capa C4; pre-registro interno plan-replicacion-v18.** Nivel de evidencia EXPLORATORIO. La clasificación V18 va en el campo `clasificacion_v18` y no cambia la capa. I8: la réplica ciega de E1-R4 se hizo y, con la lectura de la ficha de K8 bis, coincide con la principal (output/v18/replica/e1_r4); E1-R3 no tiene réplica ciega y su clase es provisional hasta I8.
Código: `src/v18/estimacion/e1_turismo.py` (+ `e1_adquisicion.py`, `e1_datos.py`, `e1_diseno.py`, `e1_estim.py`, `e1_mde.py`, `e1_nucleo.py`, `e1_resultados.py`, `e1_salidas.py`); SEED 20261010; sin red en la estimación; 181 s.

## 1. Resumen
- **Lo que supera la estimabilidad (adenda 1.3)**: E1-R1 (efectos fijos con tendencias por barrio, 2018-2024), E1-R3 (estudio de eventos de dosis, 2011-2019) y E1-R4 (Sagrada Família), más la coprincipal E1-P-H3 (H3 de V15 en la muestra V18).
- **E1-R1**: coeficiente por pp de densidad HUT = **0.0006** (IC95 -0.0002; 0.0015; CR1 p 0.1494, Webb 0.1401; p tras Holm 0.4719). Clase V18: **ASOCIACIÓN**. Razón con la referencia (0,038): 0.02, etiqueta no coherente.
- **E1-R3**: coeficiente por pp de densidad HUT de 2018T2 = **0.0061** (IC95 0.0040; 0.0083; p corregido tras Holm 0.0000). Clase V18: **ASOCIACIÓN**. Razón con la referencia (0,038): 0.16, etiqueta no coherente.
- **E1-R4**: 0.0015 (IC95 de Webb -0.0251; 0.0470; p de Webb 0.7134, tras Holm 1.0000). Clase V18: **SUGESTIVO (efecto nulo acotado)**. Es la diferencia en diferencias del radio de 500 m frente al anillo de 500-1.000 m sin los adelantos de 2011-2012 como regresores (K8 bis); la versión con adelantos (E1-R4-v3, estudio de eventos) da -0.0001, IC90 de Webb (-0.0194; 0.0349), clase SUGESTIVO (efecto nulo acotado).
- **E1-P-H3**: 0.0001 por DT intra-sección (IC95 -0.0007; 0.0008; p 0.8892). Cifra de V15: 0,0030, p = 0,931. No se clasifica.
- **NO ESTIMABLES por la regla previa** (se publica el MDE, no el coeficiente): **E1-R2** (primera etapa nula: F efectivo 0.018) y **E1-A1** (MDE80 0.041 frente a 0,038; F efectivo 7.82).
- Consecuencia para B5: la estimación propia designada de E1 es E1-A1 y su respaldo E1-R2; las dos son NO ESTIMABLES por variación, de modo que **E1 no tiene estimación propia estimable** (la adenda 1.9 solo prevé el respaldo cuando la propia es NO ESTIMABLE, y también lo es). Lo dice el informe; no se sustituye por E1-R3 ni E1-R4.
- Ninguna estimación IDENTIFICADO: no hay contradicción con una conclusión publicada (parada G no activada).

## 2. Datos y sellado
- **Barcelona.** 1068 de las 1.068 secciones de Barcelona (bloques de V15 y V16 abiertos para los modelos, V19 K37), en 73 barrios; 1068 con SERPAVI; viviendas del Censo 2021 como denominador. No queda ninguna sección fuera por el sellado (K37): de los puntos del registro en 2018T4 se asignan a secciones no selladas 9555 de 9581 (99.7 %). Quedan los distritos de Ciutat Vella y l'Eixample, que concentran las licencias.
- **HUT.** El registro del Ajuntament trae coordenadas por licencia; cada punto se asigna a la sección INE que lo contiene (data/manual/v11/bcn_hut_trimestral; cortes de 2018T2 y de 4T de 2018 a 2024). El valor anual es el corte más cercano al 31 de diciembre (regla 1.3): en esos años es el de 4T. La densidad es HUT por 100 viviendas del Censo 2021 por sección. La asignación por punto sustituye a la agregación por barrio de la base (la base solo tiene series por barrio desde 2023): desviación D2.
- **SERPAVI** (VC, €/m²): 1052 secciones en 2011 y 1061 en 2024; todas las lecturas con `sellado.filtrar` (tope 2024).
- **Otras ciudades.** València (588 de 588 secciones tras el sellado), Sevilla (522 de 522), Málaga (435 de 435) y Alicante (246 de 246). INE-VUT por sección (media anual 2021-2024).
- **Atractivos, ayuntamientos, hospitales y universidades** de OpenStreetMap (extractos regionales de 2026-10-19; atractivos: Barcelona 136, València 51, Sevilla 65, Málaga 58, Alicante 33); **Google Trends** «airbnb» (término) en ES-CT, una descarga; **noches** de Eurostat por NUTS3; correspondencia sección-barrio de Open Data BCN. Todas con la marca `posterior_prereg` y manifiesto en data/raw/v18/_manifest_e1e6.csv.

Auditoría del geocodificado del registro HUT (puntos del fichero, con coordenadas y asignados a secciones no selladas):

| corte | filas_fichero | con_coordenadas | en_secciones_no_selladas |
|---|---|---|---|
| 2018T2 | 9603 | 9603 | 9578 |
| 2018T4 | 9581 | 9581 | 9555 |
| 2019T4 | 9572 | 9572 | 9487 |
| 2020T4 | 9536 | 9536 | 9451 |
| 2021T4 | 9403 | 9403 | 9318 |
| 2022T4 | 9411 | 9411 | 9328 |
| 2023T4 | 14120 | 9923 | 9836 |
| 2024T4 | 10417 | 10417 | 10395 |

## 3. Estimabilidad (adenda 1.3), calculada antes de mirar ningún coeficiente
MDE80: R = 2.000 réplicas, SEED 20261010; el ruido se remuestrea por barrio de los residuos del periodo previo de cada diseño («ya visto»: V15 y V16 no publican la σ residual de ln SERPAVI por sección) con la variación real del tratamiento; el valor crítico es el mayor entre el nominal t(G−1) y el empírico del propio Monte Carlo (corrección por tamaño). En los diseños con IV, el MDE es el del contraste de Anderson-Rubin por cluster.

| id | unidades | obs | clusters | mínimo de datos | MDE80 | umbral | decisión |
|---|---|---|---|---|---|---|---|
| E1-R1 | 1061 | 7422 | 72 | barrios con cambio >= 10 % del stock HUT 2018-2024: 26 (mínimo 20) | 0.0017 | 0.0380 | estimable |
| E1-R2 | 1061 | 7422 | 72 | primera etapa y instrumento reales; F efectivo publicado (no es un criterio de estimabilidad) | — | 0.0380 | NO ESTIMABLE |
| E1-A1 | 1703 | 6658 | 49 | primera etapa y instrumento reales; F efectivo publicado (no es un criterio de estimabilidad) | 0.0413 | 0.0380 | NO ESTIMABLE |
| E1-R3 | 1060 | 9506 | 71 | dosis de 2018T2 con variación entre secciones y barrios | 0.0054 | 0.0692 | estimable |
| E1-R4 | 95 | 855 | 7 | radio 25/25 y anillo 70/70 secciones no selladas (mínimo 75 % en cada uno) | 0.0304 | 0.1000 | estimable |
| E1-R2-v5 | 1061 | 3174 | 72 | primera etapa y instrumento reales; F efectivo publicado (no es un criterio de estimabilidad) | 0.0868 | 0.0380 | NO ESTIMABLE |

Primera etapa de las especificaciones con instrumento y de sus variantes, **sin el resultado** (ln SERPAVI sustituido por 0): F efectivo de Montiel Olea-Pflueger y coeficiente.

| id | n | G | F_efectivo | pi |
|---|---|---|---|---|
| E1-R2 | 7422 | 72 | 0.02 | 0.0001 |
| E1-R2-v1 | 7422 | 72 | 0.09 | 0.0009 |
| E1-R2-v2 | 5302 | 72 | 0.00 | 0.0005 |
| E1-R2-v3 | 7422 | 72 | 0.01 | 0.0001 |
| E1-R2-v4 | 7422 | 72 | 0.01 | 0.0001 |
| E1-R2-v5 | 3174 | 72 | 12.47 | -0.1683 |
| E1-R2-v6 | 7422 | 72 | 0.21 | 0.0005 |
| E1-R2-v8 | 7422 | 72 | 0.00 | 0.0000 |
| E1-R2 [subperiodo 2018-2019] | 2119 | 72 | 0.02 | 0.0013 |
| E1-R2 [subperiodo 2020-2021] | 2120 | 72 | 0.01 | -0.0001 |
| E1-R2 [subperiodo 2022-2024] | 3183 | 72 | 1.09 | -0.0147 |
| E1-A1 | 6658 | 49 | 7.82 | 0.0619 |
| E1-A1-v1 | 5036 | 49 | 7.25 | 0.1064 |
| E1-A1-v2 | 10883 | 59 | 1.78 | 0.0247 |
| E1-A1-v4 | 6658 | 49 | 10.12 | 0.0671 |
| E1-A1-v5 | 6662 | 49 | 8.59 | 0.3252 |
| E1-A1-v6 | 2298 | 19 | 6.78 | -0.0444 |
| E1-A1-v7 | 1897 | 11 | 3.64 | 0.3696 |
| E1-A1-v8 | 1538 | 11 | 5.00 | 0.0725 |
| E1-A1-v9 | 925 | 8 | 2.73 | 0.0399 |
| E1-A1-v10 | 6586 | 48 | 10.02 | 0.0373 |
| E1-A1-v11 | 6658 | 49 | 9.71 | 0.0574 |
| E1-R2 [placebo hospitales] | 7422 | 72 | 0.84 | 0.0011 |
| E1-A1 [placebo hospitales] | 6658 | 49 | 0.06 | -0.0035 |
| E1-R2 [placebo universidades] | 7422 | 72 | 0.01 | -0.0001 |
| E1-A1 [placebo universidades] | 6658 | 49 | 5.91 | -0.0415 |

- **E1-R1 supera la estimabilidad**: barrios con cambio >= 10 % del stock HUT 2018-2024: 26 (mínimo 20) y MDE80 0.0017 frente al umbral 0,038. Se estima con sus variantes del anexo A (E1-R1-v4, fianzas por barrio, sigue NO ESTIMABLE por datos: desviación D6).
- **E1-R2-v5 (suplementaria, solo diseño)**: la variante con el % INE-VUT como endógena (2022-2024) tiene F efectivo 12.47, coeficiente de la primera etapa -0.168 y MDE80 0.0868 frente a 0,038. Una variante solo se estima si su principal es estimable (anexo A); el dato queda para la revisión.
- **Placebos del instrumento (solo primera etapa)**: con la proximidad a hospitales y a universidades × el mismo «cuándo», el F efectivo es 0.84 y 0.01 en E1-R2 (instrumento real: 0.02) y 0.06 y 5.91 en E1-A1 (real: 7.82). La forma reducida sobre el resultado no se calcula (no se estima el resultado).
- **E1-R2 y E1-A1**: la proximidad × Trends (o × noches), con efectos de sección y de año (o de municipio × año) y la distancia al centro × año, casi no predice la exposición; el AR no alcanza el 80 % de potencia con efectos de magnitud razonable. Sus variantes se documentan solo en la primera etapa.

## 4. Resultados de las especificaciones estimadas
| id | n_obs | n_unidades | G | coef | ic95_lo | ic95_hi | p_cr1 | p_webb | p_i7 | p_holm | clase |
|---|---|---|---|---|---|---|---|---|---|---|---|
| E1-R1 | 7422 | 1061 | 72 | 0.0006 | -0.0002 | 0.0015 | 0.1494 | 0.1401 | 0.1494 | 0.4719 | ASOCIACIÓN |
| E1-R3 | 9506 | 1060 | 71 | 0.0061 | 0.0040 | 0.0083 | 0.0000 | 0.0001 | 0.0000 | 0.0000 | ASOCIACIÓN |
| E1-R4 | 855 | 95 | 7 | 0.0015 | -0.0251 | 0.0470 | 0.7932 | 0.7134 | 0.7134 | 1.0000 | SUGESTIVO (efecto nulo acotado) |
| E1-P-H3 | 58040 | 14530 | 1595 | 0.0001 | -0.0007 | 0.0008 | 0.8892 | — | 0.8892 | 1.0000 | no se clasifica |

p_cr1 = CR1 con t(G−1) por barrio (E1-R3) o por municipio (E1-P-H3); en E1-R4 la inferencia principal es Webb. p_i7 = p con el valor crítico corregido por el tamaño del Monte Carlo de cada diseño (E1-R3: 0.070 con CR1; E1-R4: 0.055 con Webb). Holm sobre la familia E1 estimada (m = 5: E1-R3, E1-R4, E1-P-H3, E1-R3-v3, E1-R1); E1-R2 y A1 salen antes de ajustar; P-D2 y P-Q2b no se han estimado (desviación D7). Las coprincipales P no se clasifican.

Coeficiente de E1-R3 por desviación típica de la dosis (1.820 pp): 0.0112 (EE 0.0019); por pp: 0.0061. Inferencias alternativas: Webb 9.999 p = 0.0001; EE de Conley a 1 km 0.00192 y a 2 km 0.00163 (CR1: 0.00194; el Monte Carlo de V18 mide para Conley en secciones a 1 km un tamaño de 0,070, «con valor crítico corregido», apto solo si el alcance de la dependencia no supera el corte); Driscoll-Kraay no se usa («no fiable» en su Monte Carlo).

## 5. Pruebas B4
**E1-R1 (efectos fijos con tendencias por barrio, 2018-2024; plan 1.1 d):**

- Placebo de adelanto (HUT en t+1 con la HUT de t como control, sin 2024): -0.00021, p = 0.668 (n = 6361). En R1 hace el papel de la prueba de pretendencias de la clasificación (plan 1.1 f: ASOCIACIÓN si p < 0,01; superada si p > 0,10). R1 no es un estudio de eventos: no hay placebo de fecha ni potencia de Roth.
- Medida alternativa del resultado (por pp): €/mes de vivienda colectiva 0.0008 (IC95 -0.0000; 0.0017); vivienda unifamiliar -0.0119 (IC95 -0.0189; -0.0048). Fianzas por barrio: no existen en abierto (desviación D6).
- Sin atípicos (1 % superior de exposición y 1 % extremo de la variación del resultado; 22 secciones): 0.00059 (IC95 -0.00030; 0.00147).
- Variantes enumeradas con el mismo signo: 0.89 de 9; IC95 solapados con el principal: False; cambio de signo en una prueba B4: True.
- Inferencia: CR1 con t(71) por barrio (tamaño del Monte Carlo de este diseño 0.052); Webb 9.999 p = 0.1401; EE de Conley a 1 km 0.00024 y a 2 km 0.00024 (CR1: 0.00043).
- Equivalencia (TOST, δ = 0,019 por pp): IC90 (-0.00009; 0.00134), dentro de ±0,019.
- I de Moran de los residuos medios por sección (5 vecinos): I = 0.026, p unilateral 0.016.
- Placebo de resultado (población de 65 años o más por sección, 2021-2024): sin dato en el repositorio (desviación C5); cuenta como prueba débil.

**E1-R3 (estudio de eventos de dosis; base 2013; coeficientes por DT de la dosis):**

| año | coef por DT de la dosis | ee |
|---|---|---|
| 2011 | -0.0101 | 0.0022 |
| 2012 | -0.0067 | 0.0018 |
| 2014 | 0.0063 | 0.0016 |
| 2015 | 0.0070 | 0.0018 |
| 2016 | 0.0094 | 0.0019 |
| 2017 | 0.0133 | 0.0026 |
| 2018 | 0.0149 | 0.0025 |
| 2019 | 0.0162 | 0.0024 |

- Adelantos (2011 y 2012, contraste conjunto): p = 0.000. Pendiente lineal previa detectable al 80 % (Roth, 2022): 0.0034 por año; sesgo que implicaría en la ventana posterior: 0.0117, frente a la mitad de |referencia| por DT (0.0346): superado. El preperiodo es de solo dos años.
- Placebo de fecha (adopción falsa en 2012, ventana 2011-2013): 0.0067, p = 0.002.
- Tendencia por distancia al centro de 2011-2013 (diagnóstico de la adenda R-15): coeficiente -0.0110, p = 0.000; la variante con distancia × año (v3) pasa a coprincipal.
- Honest DiD (Rambachan-Roth, magnitudes relativas). Según el Monte Carlo de V18 solo M̄ = 0 es apto; con M̄ = 0,5 y 1 es válido pero conservador y no decide (desviación D5):

| M̄ | IC95 | excluye 0 | lectura |
|---|---|---|---|
| 0.0 | (0.0072; 0.0152) | True | apto (M̄ = 0) |
| 0.5 | (-0.0073; 0.0286) | False | válido pero conservador; informativo |
| 1.0 | (-0.0234; 0.0451) | False | válido pero conservador; informativo |

- I de Moran de los residuos medios por sección (5 vecinos): I = 0.014 (E[I] = -0.001), p unilateral 0.150.
- Medida alternativa del resultado (por pp): €/mes de vivienda colectiva 0.0062 (IC95 0.0036; 0.0087); vivienda unifamiliar 0.0348; sin atípicos (1 % superior de dosis y 1 % extremo de la variación del resultado; 22 secciones) 0.0074. Fianzas por barrio: no existen en abierto (desviación D6).
- Placebo de resultado (población de 65 años o más por sección): no aplicable a 2011-2019 (existe solo desde 2021; adenda R-15).

**E1-R4 (Sagrada Família; coeficientes del radio de 500 m frente al anillo; base 2013):**

| año | coef | ee |
|---|---|---|
| 2011 | -0.0002 | 0.0107 |
| 2012 | -0.0046 | 0.0068 |
| 2014 | 0.0028 | 0.0040 |
| 2015 | 0.0025 | 0.0064 |
| 2016 | 0.0011 | 0.0081 |
| 2017 | -0.0064 | 0.0081 |
| 2018 | 0.0000 | 0.0083 |
| 2019 | -0.0006 | 0.0087 |

- Equivalencia (TOST, δ = 0,05): el IC90 por inversión del contraste de Webb (-0.0121; 0.0254) queda dentro de ±0,05: el nulo queda acotado. Variante con adelantos (E1-R4-v3): IC90 de Webb (-0.0194; 0.0349), dentro de ±0,05; clase SUGESTIVO (efecto nulo acotado). Con 7 clusters, 4 con tratadas (la mitad), el Monte Carlo de V18 mide el Webb por barrio con un tamaño propio de 0.055 (medido sobre el diseño con adelantos: sin ellos la ventana circular del Monte Carlo es degenerada; desviación D14). IC por inversión con 9.999 réplicas.
- Adelantos (2011 y 2012): p = 0.740; pendiente detectable 0.0160; sesgo implicado 0.0561 (umbral δ = 0,05). Placebo de fecha (adopción falsa en 2012): -0.0021, p = 0.852.
- Honest DiD:

| M̄ | IC95 | excluye 0 | lectura |
|---|---|---|---|
| 0.0 | (-0.0132; 0.0130) | False | apto (M̄ = 0) |
| 0.5 | (-0.0354; 0.0372) | False | válido pero conservador; informativo |
| 1.0 | (-0.0656; 0.0694) | False | válido pero conservador; informativo |

- Geometría: radio 25 de 25 secciones no selladas (1.00) y anillo 70 de 70 (1.00): se cumple el 75 % de la adenda 1.5. 7 barrios, 4 con tratadas.
- Réplica ciega (B6, K8 y K8 bis): 693 era el número de observaciones (77 secciones × 9 años), no de secciones; el control principal ya era el anillo de 500-1.000 m y «resto de Barcelona» es E1-R4-v1. La réplica da 21 y 56 secciones (0801902055 está a 499,7 m del templo con la geometría del INE y a 507,3 m con la del Ajuntament). La diferencia entre las dos estimaciones era una lectura de la ficha: según K8 bis la principal es la diferencia en diferencias sin los adelantos de 2011-2012 como regresores (coeficiente 0.0015); los adelantos quedan como diagnóstico de pretendencias y su estimación con ellos pasa a la variante E1-R4-v3 (estudio de eventos con adelantos): -0.0001, IC90 de Webb (-0.0194; 0.0349). Cuando la ficha admite dos lecturas con clases distintas se toma la más prudente.
- Medida alternativa: €/mes 0.0121; vivienda unifamiliar —. Moran de los residuos: I = -0.063, p unilateral 0.811.

## 6. Variantes enumeradas (anexo A)
Benjamini-Yekutieli al 10 % dentro de cada identificador. E1-R3 y E1-R4 con CR1 (E1-R4-v2 y E1-R4-v3, con 1.999 réplicas de Webb). Las variantes de E1-R2 y E1-A1 no se estiman (principal NO ESTIMABLE). E1-R3-v3 figura además como coprincipal en la familia de Holm cuando la tendencia por distancia de 2011-2013 es significativa al 10 % (adenda R-15); el q de cada variante es el de Benjamini-Yekutieli con su p de CR1 (E1-R4-v2 y v3: con su p de Webb).

| id | resultado | n_obs | coef | ic95_lo | ic95_hi | p_cr1 | p_webb | q_by |
|---|---|---|---|---|---|---|---|---|
| E1-R1-v1 | [E] sin tendencias por barrio | 7422 | 0.0005 | -0.0004 | 0.0014 | 0.2510 | — | 0.9129 |
| E1-R1-v2 | [E] tendencias cuadráticas | 7422 | 0.0006 | -0.0002 | 0.0014 | 0.1446 | — | 0.9129 |
| E1-R1-v3 | [V] sin 2020-2021 | 5302 | 0.0007 | -0.0002 | 0.0015 | 0.1145 | — | 0.9129 |
| E1-R1-v5 | [M] HUT reconstruida por año de expediente | 7422 | 0.0493 | 0.0015 | 0.0972 | 0.0436 | — | 0.9129 |
| E1-R1-v6 | [U] sin el 1 % superior de exposición | 7345 | 0.0005 | -0.0004 | 0.0014 | 0.2408 | — | 0.9129 |
| E1-R1-v7 | [P] ponderada por viviendas | 7422 | 0.0006 | -0.0003 | 0.0016 | 0.1997 | — | 0.9129 |
| E1-R1-v8 | [C] distancia al centro × año | 7422 | 0.0005 | -0.0003 | 0.0013 | 0.1935 | — | 0.9129 |
| E1-R1-v9 | [U] barrio como unidad | 499 | -0.0010 | -0.0113 | 0.0093 | 0.8408 | — | 1.0000 |
| E1-R1-v10 | [C] ADRH en 2019-2023 | 4241 | 0.0017 | -0.0018 | 0.0053 | 0.3304 | — | 1.0000 |
| E1-R3-v1 | [V] base 2012 | 9506 | 0.0098 | 0.0072 | 0.0124 | 0.0000 | — | 0.0000 |
| E1-R3-v2 | [E] dosis binaria del decil superior | 9506 | 0.0069 | 0.0030 | 0.0107 | 0.0007 | — | 0.0028 |
| E1-R3-v3 | [C] distancia × año | 9506 | 0.0021 | -0.0003 | 0.0044 | 0.0849 | — | 0.1938 |
| E1-R3-v4 | [U] barrio como unidad | 623 | 0.0110 | 0.0044 | 0.0175 | 0.0014 | — | 0.0040 |
| E1-R3-v5 | [U] sin el 1 % superior | 9407 | 0.0070 | 0.0040 | 0.0100 | 0.0000 | — | 0.0001 |
| E1-R4-v1 | [C] resto de Barcelona como control | 9506 | 0.0115 | 0.0003 | 0.0228 | 0.0444 | — | 0.2444 |
| E1-R4-v2 | [E] radios de 300 m y 300-800 m | 540 | -0.0006 | -0.0156 | 0.0143 | 0.9154 | 0.8680 | 1.0000 |
| E1-R4-v3 | [E] estudio de eventos con adelantos de 2011-2012 como regresores | 855 | -0.0001 | -0.0246 | 0.0397 | 0.9898 | 0.9905 | 1.0000 |

## 7. Clasificación (I1-I8 revisados)
- **E1-R1: ASOCIACIÓN.** Fallos decisivos: cambio de signo en una prueba B4 (vivienda unifamiliar). Pruebas débiles: placebo de resultado sin dato en el repositorio; IC95 de alguna robustez no solapa con el principal. Topes: tope de la especificación: SUGESTIVO (efectos fijos con tendencias por barrio, sin instrumento; la exogeneidad estricta no se contrasta; plan 1.1 f). Sin réplica ciega: clase provisional hasta I8.
- **E1-R3: ASOCIACIÓN.** Fallos decisivos: pretendencias p = 0.000 < 0,01; placebo de fecha significativo, del mismo signo y de al menos la mitad del efecto. Pruebas débiles: inferencia con valor crítico corregido por tamaño (tamaño del Monte Carlo de este diseño: 0.070); IC95 de alguna robustez no solapa con el principal. Topes: tope de la especificación: SUGESTIVO (sin instrumento; la exogeneidad estricta no se contrasta).
- **E1-R4: SUGESTIVO (efecto nulo acotado).** Fallos decisivos: —. Pruebas débiles: potencia de Roth: el sesgo implicado por la pendiente detectable supera la mitad de |referencia|; mismo signo en 33% de las variantes enumeradas (< 80 %). Topes: tope de la especificación: SUGESTIVO (un solo grupo tratado: la Sagrada Família).
- E1-P-H3, coprincipal: no se clasifica; su cifra publicada (V15) se muestra al lado.
- I6 como etiqueta: Segú (2018), IV lineal, por pp de densidad: 0,038 (0,012), ficha NO VERIFICADA (adenda, anexo B). E1-R3: razón 0.16, no coherente. La magnitud difiere de la referencia por la medida (licencias HUT, no anuncios activos), por SERPAVI (contratos vigentes declarados: stock, que diluye el cambio) y por el periodo (2014-2019, con la dosis medida en 2018T2). No interviene en la clase ni en B5.
- I8: la réplica ciega de E1-R4 se hizo y, con la lectura de la ficha de K8 bis, coincide con la principal (output/v18/replica/e1_r4); E1-R3 no tiene réplica ciega y su clase es provisional hasta I8. En las dos especificaciones estimadas la clase describe el diseño; el lenguaje es el de una asociación estimada.

## 8. Comparación con lo ya visto en el proyecto
- H3 (V15): 0,0030 por DT intra-sección, p = 0,931 (2021-2024, toda España en entrenamiento). E1-P-H3 lo repite en la muestra V18: 0.0001 (p 0.889).
- Q2a/Q2c (V16), V9-D2 (Cataluña) y V9-D3 (València): asociaciones no concluyentes o con pretendencias rechazadas; E1-R3 y E1-R4 no sustituyen a ninguna de esas lecturas (periodos y unidades distintos) y no promueven de capa.
- V17 B4 y el informe integral (III.4): «turísticos: no concluyente». Una estimación NO CONCLUYENTE o SUGESTIVO no contradice esa conclusión; ninguna es IDENTIFICADO ni NO CONCLUYENTE con equivalencia (parada G3 no activada).

## 9. Desviaciones (detalle y fechas en docs/v18/desviaciones_e1_e6.md)
D1 Overpass no accesible: OSM por extractos regionales. D2 HUT por punto en lugar de por barrio. D3 Censo 2021 sin clave en sellado_v18.json. D4 INE-VUT porcentaje y plazas heredan el tope de viviendas turísticas. D5 Honest DiD solo informativo. D6 fianzas por barrio inexistentes. D7 coprincipales P-D2 y P-Q2b no estimadas. D8 E1-A2 no estimada. D9 definición operativa del instrumento y del «primer/último valor anual».

## 10. Limitaciones y datos que lo resolverían
- El stock de licencias HUT casi no varía tras 2018: el diseño de E1 con licencias no tiene primera etapa. La exposición con variación es el anuncio activo (InsideAirbnb, histórico por la Archived Data Request; tareas_autor, punto 14), no la licencia.
- SERPAVI mide contratos vigentes declarados (stock), no anuncios; no se contrasta la composición a escala de sección (el recuento de contratos por sección tiene el tope sellado entero).
- El preperiodo de E1-R3 y E1-R4 es de dos años (2011-2012): la potencia para detectar tendencias previas es baja.
- Precio de compra por barrio (X1): serie de compraventa de Open Data BCN o microdatos de portales (tareas_autor, punto 2).
