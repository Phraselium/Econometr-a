# V18 · E6 · Obra nueva y alquileres cercanos (piloto de la provincia de València)

**Análisis V18; capa C4; pre-registro interno plan-replicacion-v18.** Nivel de evidencia EXPLORATORIO. La clasificación V18 va en el campo `clasificacion_v18` y no cambia la capa. E6-R1 no tiene réplica ciega: su clase es provisional hasta I8.
Código: `src/v18/estimacion/e6_obra_nueva.py` (+ `e6_datos.py`, `e6_diseno.py`, `e6_estim.py`, `e6_salidas.py`, `e1_nucleo.py`, `e1_datos.py`, `_e2e8_comun.py`); SEED 20261010; sin red; 34 s.

## 1. Resumen
- **E6-R1 supera la estimabilidad previa (adenda 1.3)** con los bloques de V15 y V16 abiertos para los modelos (V19 K37) y se estima; E6-A1, E6-A2, E6-R2 y E6-A3 siguen NO ESTIMABLES.
- **E6-R1** (cohortes 2015-2018, secciones contiguas sin la propia, edificios de 20 viviendas o más): 66 secciones tratadas y 144 de control; MDE80 = 0.0408 frente al umbral 0,062 (R = 10.000: 0.0407). Coeficiente medio de k = 0..3: **0.0097** (IC95 -0.0382; 0.0576; CR1 p 0.6868, Webb 0.6786; tras Holm 0.6868). Clase V18: **ASOCIACIÓN**. Razón con −0,062 (Asquith et al.): -0.16, etiqueta no coherente.
- **E6-A1** (50 viviendas, anillo de 250 m): 6 secciones tratadas (mínimo 30): NO ESTIMABLE por datos.
- **E6-R2 y E6-A3** (instrumento de lluvia de Mense): NO ESTIMABLES (X1) sin la lluvia de AEMET; E6-A2 sin la descarga masiva del Catastro.
- Consecuencia para B5: la estimación propia de E6 es E6-R2 (sin respaldo: E6-R1 está en otra unidad y no se combina). **E6 no tiene estimación propia**: la magnitud de E6 sale solo de la literatura en B5.
- E6-R1 está en otra unidad que la estimación propia designada (E6-R2) y no entra en B5 (adenda 1.9). Ninguna estimación IDENTIFICADO contradice lo publicado (parada G no activada).

## 2. Datos y sellado
- **Secciones.** 1830 secciones INE de la provincia de València; quedan 1830: los bloques de V15 y V16 están abiertos para los modelos (V19 K37). La provincia 46 no está sellada en v6.
- **Edificios.** Microdatos del Catastro (INSPIRE, 92 municipios de la provincia, descarga de 2026-08-21; microdatos no versionados, agregados en data/raw/v11/catastro_inspire): 11798 edificios residenciales con año de construcción en 2011-2024 y en secciones no selladas. Cada edificio se asigna a la sección INE 2025 que contiene su centro; el año es el fin de obra del Catastro y mide solo edificios que siguen en pie.
- **Sellado y exposición.** La exposición a edificios de secciones selladas no es observable: se excluyen las unidades con alguna sección contigua sellada (0 de 1830). Las pilas usan solo edificios de secciones no selladas.
- **SERPAVI** (VC, €/m²): 1606 secciones de la provincia no selladas con algún año; todas las lecturas con `sellado.filtrar` (tope 2024).

## 3. Diseño (sin resultados)
Definiciones operativas fijadas antes de estimar (docs/v18/desviaciones_e1_e6.md, D-E6-1 a D-E6-4 y D-E6-8): edificio cualificado, unidad, «contigua», pila por cohorte, tratadas y controles, k = año − (T + 1), ventana T−4..T+4 (k = −5..3) y referencia k = −5. Controles: unidades cuyo primer edificio expuesto es de T+6 a 2024; ni unas ni otras tienen edificio propio cualificado en la ventana, y las tratadas no tienen otro edificio expuesto en la ventana.

| cohorte | tratadas | controles | municipios tratadas | municipios controles | València ciudad (tratadas) |
|---|---|---|---|---|---|
| 2015 | 27 | 142 | 9 | 21 | 5 |
| 2016 | 26 | 97 | 4 | 16 | 14 |
| 2017 | 5 | 55 | 1 | 12 | 5 |
| 2018 | 8 | 20 | 3 | 7 | 3 |

## 4. Estimabilidad (adenda 1.3), calculada antes de mirar ningún coeficiente
MDE80 de la media de k = 0..3, con CR1 t(G−1) por sección del edificio. El ruido se remuestrea por cluster de los residuos de 2011-2014 (ln SERPAVI tras efectos de sección y de municipio × año; «σ ya vista»: V15 y V16 no publican la σ residual de este resultado) con la variación real de las pilas; la ventana temporal se recicla de forma circular (4 años previos para 9 de ventana). Valor crítico: el mayor entre el nominal t(G−1) y el empírico del propio Monte Carlo (tamaño nominal del CR1: 0.059).

| id | tratadas | controles | clusters | MDE80 (R = 2.000) | nominal | corregido por tamaño | R = 10.000 | umbral | decisión |
|---|---|---|---|---|---|---|---|---|---|
| E6-R1 | 66 | 144 | 73 | 0.0408 | 0.0399 | 0.0408 | 0.0407 | 0.062 | estimable |

Recuentos de las variantes y de E6-A1 (diseño, sin resultado):

| id | tratadas | controles | por pila (tratadas/controles) |
|---|---|---|---|
| E6-R1 | 66 | 314 | 2015: 27/142; 2016: 26/97; 2017: 5/55; 2018: 8/20 |
| E6-R1-v1 | 4 | 8 | 2015: 4/3; 2016: 0/3; 2017: 0/1; 2018: 0/1 |
| E6-R1-v2 | 65 | 75 | 2015: 5/55; 2016: 8/20; 2017: 20/0; 2018: 32/0 |
| E6-R1-v3 | 39 | 123 | 2015: 22/48; 2016: 12/38; 2017: 0/25; 2018: 5/12 |
| E6-R1-v4 | 74 | 347 | 2015: 29/159; 2016: 28/104; 2017: 7/62; 2018: 10/22 |
| E6-R1-v5 | 66 | 157 | 2015: 27/64; 2016: 26/57; 2017: 5/7; 2018: 8/29 |
| E6-R1-v6 | 37 | 217 | 2015: 14/100; 2016: 15/68; 2017: 7/37; 2018: 1/12 |
| E6-A1 | 6 | 76 | 2015: 5/31; 2016: 0/21; 2017: 0/17; 2018: 1/7 |

- Las variantes de E6-R1 se estiman con CR1 t(G−1) por sección del edificio (tabla de la sección 4 bis).

## 4 bis. Resultado de E6-R1 y pruebas B4
Coeficiente medio de k = 0..3: 0.0097 (EE 0.0240; IC95 -0.0382; 0.0576); 3420 observaciones, 380 unidades × pila, 73 clusters de edificio (23 con tratadas).
Inferencia: CR1 con t(G−1) por sección del edificio (tamaño nominal del Monte Carlo 0.059: apta); Webb 9.999 p = 0.6786; EE de Conley a 1 km 0.02258 y a 2 km 0.01866. Holm: familia E6 con un contraste estimado (E6-R2, A1 y A3 NO ESTIMABLES), p = 0.6868.

Estudio de eventos (referencia k = −5):

| k | coef | ee |
|---|---|---|
| -4 | -0.0008 | 0.0148 |
| -3 | 0.0046 | 0.0160 |
| -2 | 0.0145 | 0.0163 |
| -1 | -0.0042 | 0.0190 |
| 0 | 0.0100 | 0.0227 |
| 1 | 0.0022 | 0.0220 |
| 2 | 0.0214 | 0.0275 |
| 3 | 0.0053 | 0.0265 |

- Adelantos k = −4..−1 (contraste conjunto): p = 0.218. Pendiente previa detectable al 80 % (Roth): 0.0146; sesgo implicado en k = 0..3: 0.0951 frente a |referencia|/2 = 0,031: no superado (tope SUGESTIVO, adenda 1.2 I3).
- Placebo de fecha (T falso 3 años antes, solo periodo previo): 0.0054, p = 0.746.
- Honest DiD (re-referenciado a k = −1; informativo, como en E1):

| M̄ | IC95 | excluye 0 | lectura |
|---|---|---|---|
| 0.0 | (-0.0112; 0.0391) | False | apto (M̄ = 0) |
| 0.5 | (-0.0344; 0.0758) | False | válido pero conservador; informativo |
| 1.0 | (-0.0708; 0.1215) | False | válido pero conservador; informativo |

- Placebo de resultado (población de 65 años o más por sección): sin dato en el repositorio (desviación C5); cuenta como prueba débil.
- Sin atípicos (1 % extremo de la variación del resultado por unidad × pila): 0.0149 (IC95 -0.0294; 0.0591).
- Equivalencia (TOST, δ = 0,031): IC90 (-0.0303; 0.0498), no dentro de ±0,031.
- Robustez (I5): variantes con el mismo signo 0.80 de 5; IC95 de variantes y B4 hechas solapados con el principal: True. Pruebas B4: sin atípicos 0.0149 (mismo signo); vivienda unifamiliar: no realizable (coeficiente no finito con 4 tratadas y 8 controles; prueba débil); sin València ciudad 0.0086 (mismo signo).

Variantes enumeradas (anexo A):

| id | resultado | tratadas | controles | coef | IC95 | p CR1 |
|---|---|---|---|---|---|---|
| E6-R1-v1 | [M] SERPAVI de vivienda unifamiliar | — | — | — | — | — |
| E6-R1-v2 | [E] fecha de evento = terminación − 2 | 65.0 | 55.0 | -0.0944 | (-0.1776; -0.0111) | 0.0273 |
| E6-R1-v3 | [U] sin València ciudad | 39.0 | 50.0 | 0.0086 | (-0.0725; 0.0896) | 0.8310 |
| E6-R1-v4 | [U] con la sección propia | 74.0 | 159.0 | 0.0153 | (-0.0331; 0.0638) | 0.5300 |
| E6-R1-v5 | [C] cerca frente a lejos (contiguas de segundo orden) | 66.0 | 143.0 | 0.0152 | (-0.0143; 0.0447) | 0.2978 |
| E6-R1-v6 | [U] umbral de 10 viviendas | 37.0 | 105.0 | 0.0036 | (-0.0590; 0.0663) | 0.9084 |

**Clasificación E6-R1: ASOCIACIÓN.** Fallos decisivos: —. Pruebas débiles: prueba B4 no realizable: vivienda unifamiliar; placebo de resultado sin dato en el repositorio. Topes: tope SUGESTIVO por la potencia de Roth: el sesgo implicado por la pendiente detectable supera |referencia|/2 = 0,031 (adenda 1.2, I3). E6-R1 no tiene réplica ciega: su clase es provisional hasta I8.

## 5. E6-R2 (Mense, 2025): NO ESTIMABLE
- la API de AEMET OpenData exige una clave personal (alta con correo electrónico del autor); la consulta sin clave, hecha el 2026-10-20 desde esta sesión, devuelve una respuesta vacía. Sin la lluvia de AEMET, E6-R2 es NO ESTIMABLE (plan 1.6, X1); no se sustituye por otra fuente (ERA5, Open-Meteo) sin orden expresa del autor.
- Disponible: terminadas trimestrales por provincia (MIVAU, 2008T1-2026T2), IPVA provincial (2011-2024) e IPC de alquiler provincial. Con 39 provincias no selladas (las 11 de v6 fuera) el diseño tendría cluster por provincia con Webb (G < 40), según el plan.
- Los placebos de la adenda (lluvia de enero a marzo sobre T^Q4; lluvia sobre la renta ADRH y el empleo; lluvia de julio a septiembre de t−1 sobre las pernoctaciones de t) y la primera etapa no se pueden calcular sin la lluvia.

## 6. Desviaciones (detalle y fechas en docs/v18/desviaciones_e1_e6.md)
D-E6-1 definición operativa de edificio, unidad y exposición; D-E6-2 unidades con vecina sellada excluidas; D-E6-3 pilas con controles aún no expuestos y referencia k = −5 en lugar de Sun-Abraham con nunca tratadas; D-E6-4 regla de evento único en la ventana; D-E6-5 caché de edificios fuera del repositorio; D-E6-6 E6-R2 NO ESTIMABLE sin AEMET (tarea del autor); D-E6-7 E6-R1 NO ESTIMABLE por 0,0003 sobre el umbral; D-E6-8 ventana temporal circular del ruido.

## 7. Limitaciones y datos que lo resolverían
- Con 66 tratadas en 23 clusters de edificio, casi todas en València ciudad y municipios metropolitanos, el diseño tiene poca variación: el MDE80 queda en el límite de la referencia.
- SERPAVI mide contratos vigentes declarados (stock): diluye el efecto de una obra nueva sobre los alquileres de las secciones contiguas.
- El Catastro solo recoge edificios que siguen en pie: la obra nueva de 2015-2018 está subestimada si hubo demoliciones, y la fecha de inicio de obra no existe (v2 aproxima la terminación − 2).
- Datos: SERPAVI de 2025-2027 (más cohortes y periodo posterior), descarga masiva del Catastro (otras provincias; tareas_autor, punto 1), alquiler por anuncio georreferenciado (puntos 2 y 4) y la clave de AEMET OpenData o la autorización de una fuente alternativa de lluvia (tarea del autor).
