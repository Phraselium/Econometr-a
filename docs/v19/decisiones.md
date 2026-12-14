# V19 · Decisiones (ampliación a posteriori)

**K1 (2026-12-05, orden del autor).** El autor pide continuar el estudio de vivienda «hasta el final» con tres preguntas nuevas: a partir de
cuándo construir dejaría de ser la solución, si hay un problema de concentración del empleo (y de la demanda) en pocas zonas y cuándo
terminaría, y más fuentes bibliográficas y publicaciones de organismos, ordenadas por autoridad y nivel. Se hace como ampliación
**a posteriori** (V19), capa C4, contable y descriptiva, sin pre-registro: no abre una versión nueva de estimación (la recomendación de
cerrar las versiones de análisis de octubre se mantiene) y no evalúa nada sellado. Entra en el documento final como parte IV bis y
anexo F, con 30 cifras V19-* en cifras_clave (ERRATA del 2026-12-05; check_v13 las admite solo desde output/v19/hechos.json).

**K2 (guarda de fuga v6).** Toda lectura provincial pasa por holdout.excluir_sellados_v6(): las once provincias selladas en v6 (07, 22,
26, 28, 30, 31, 33, 35, 38, 44 y 50; entre ellas Madrid) no se leen por debajo del nivel nacional. Consecuencia: la concentración del
empleo se mide sin Madrid, el mayor polo, y queda infravalorada. Se dice en el texto. Para Madrid solo se citan documentos (Banco de
España). Abrir esas provincias exigiría una decisión del autor sobre la muestra sellada v6, que no se toma aquí.

**K3 (coste de reposición, juicio experto).** El criterio de precio de P1 compara el valor tasado de 2025 con un coste de reposición sin
suelo: coste de ejecución de 1.100, 1.375 o 1.645 €/m² (bajo, central, alto), por 1,15 (honorarios, licencias y tributos) y por 1,15
(margen del promotor). El techo es el coste del edificio plurifamiliar en Cataluña en 2025 según la patronal APCE (fuente secundaria,
NO VERIFICADA); el suelo del rango es un supuesto (en torno a dos tercios del de Cataluña en provincias con costes laborales menores).
El umbral de 1,25 veces es el de Glaeser y Gyourko (2018). Es una calibración, no un dato: se publica con el rango completo y el rótulo.

**K4 (calendario del cierre).** Brecha de stock G_t = G_{t-1} + ΔH_t + R − Q, con G_0 = atraso A de v5.1 (mínimo, central y máximo),
ΔH_t de la Proyección de Hogares del INE 2026-2041 (tabla 54562), R = reposición central de v5.1 entre diez y Q constante (producción
2024-2025 de V17 por 1; 1,5; 2; 2,5 y 3). Variante: G_0 = A − M (vacías movilizables en zonas con presión de v5.1, central). No se restan
las viviendas liberadas por envejecimiento (regla de v5.1: la proyección del INE ya las descuenta). Las provincias usan sus propios A, R
y ΔH y su producción media de 2021-2025 (altas libres y protegidas de V17), sin trasladar viviendas entre provincias.

**K5 (concentración).** Cinco provincias no selladas con más empleo en 2014 (EPA, medias anuales de cuatro trimestres); cuotas sobre el
empleo nacional (52 provincias); índice de disimilitud de Duncan entre repartos provinciales (41 provincias); convergencia beta por MCO
con errores HC3. Es una asociación descriptiva, sin lenguaje causal.

**K6 (bibliografía).** Orden por autoridad (estadística oficial, bancos centrales, organismos internacionales y europeos, instituciones
españolas, literatura revisada, documentos de trabajo, centros de análisis, fuentes sectoriales) y, dentro, por nivel. Crossref no es
accesible desde el entorno (proxy 403): las referencias nuevas van como NO VERIFICADA con URL comprobada; su verificación queda como
tarea (docs/v19/estado.md).

## Revisión V19.1 tras el panel crítico (2026-12-05)

**K7 (topes de sellado de V18; sustituye en parte a K2).** El autor pidió un panel crítico de la primera versión («tratemos de llegar a
la verdad, no pasar nada por alto»). El econometrista señaló que V19 leía 2025 de dos series con tope de entrenamiento en 2024 en
docs/v18/sellado_v18.json (ocupados_epa|provincia|A y valor_tasado|provincia|A) y municipios de los bloques sellados de V15 y V16.
Se corrige: cada serie se corta en sellado.tope(); el fichero municipal se cruza por código INE (diccionario de municipios de 2026)
y pasa por sellado.mascara_v15_v16() (43 municipios fuera); los solares pasan por sellado.filtrar(). Nada sellado se evalúa.

**K8 (coste mínimo de Glaeser y Gyourko; sustituye a K3).** El coste de K3 no incluía el suelo y el umbral de 1,25 se aplicaba a un
coste distinto del original. Coste mínimo = construcción por contrata × 1,25 (suelo en el 20 % de la suma) × 1,17 (margen), con la
construcción en 1.100, 1.375 o 1.645 €/m² construido (UVE, IVE y UPV para el extremo bajo; APCE para el alto; juicio experto).
Bandas del original: < 0,75, 0,75-1,25, > 1,25 y > 2. Costes blandos, +15 % como sensibilidad. Las cifras P1-PROV-Q-BAJO-COSTE y
P1-MUN-Q-SOBRE-COSTE se retiran; entran P1-PROV-Q-BAJO-075, P1-MUN-Q-SOBRE-GG, P1-MUN-Q-BAJO-075 y P1-ATRASO-CUOTA-Q-BAJO; cambian de
definición P1-PROV-Q-SOBRE-GG y P1-Q-NACIONAL (ERRATA).

**K9 (rampa de producción; completa K4).** La producción no puede triplicarse en 2026: lo terminado en 2026-2027 ya está visado o en
obra, la obra dura unos tres años y el suelo, de 10 a 15. Variante en rampa: la producción actual hasta 2027 y subida lineal hasta el
objetivo en 2031. Se publica la brecha a 2041 del triple en rampa (P1-BRECHA-2041-X3-RAMPA).

**K10 (base de producción).** La base de 83.700 al año (V17, fin de obra de 2024-2025) es menor que las cifras oficiales (unas 92.000
terminadas en 2025, Banco de España; 100.980 en 2024, Observatorio de Vivienda y Suelo). No se cambia la base (es la serie del
proyecto, con suma provincial igual a la nacional); se publica el calendario por niveles absolutos (output/v19/p1_calendario_niveles.csv)
y se citan las tres bases en el texto.

**K11 (incertidumbre).** Rejilla de 27 combinaciones (hogares del INE × 0,8-1,2; reposición × 1-5; atraso mínimo a máximo) para el
triple constante y en rampa; se publica la parte que no cierra antes de 2041. Las brechas a 2041 se redondean a decenas de millar.
Se retira P1-ANIO-FLUJO-BAJO-ACTUAL: dependía de un margen de unas 600 viviendas.

**K12 (contraste de Gibrat; sustituye a K5 en la pendiente).** La «convergencia beta» sobre el tamaño del empleo es un contraste de
Gibrat. Se publica en tres ventanas (2014-2024, 2002-2024, 2007-2019), con la versión ponderada en la nota, y la cuota del aumento del
empleo con 3, 5 y 10 provincias. P2-BETA-* se retiran; entran P2-GIBRAT-*. Las cifras de empleo pasan de 2025 a 2024 (K7).

**K13 (suelo).** Nueva pregunta del autor: «¿No hay un límite en el que se agota el suelo?». Se responde en el apartado 5 de la parte
IV bis separando cuatro límites: físico (solares del Catastro, MITECO), planificado y jurídico (Banco de España y Funcas, cifras de
documento), económico (precio del suelo frente al valor tasado, MIVAU) y de gestión, plazo, agua e inundabilidad (documental). Tres
cifras nuevas P4-* y P1-NECESIDAD-ACUM-2041. El cruce del SNCZI con el Catastro y el SIU por municipio quedan como tareas.

**K14 (lenguaje y alcance).** Se retira el lenguaje de efecto en C4 («construir solo alivia», «no procede de la escasez física»,
«solo añade viviendas vacías»). La brecha de stock se presenta como condición necesaria; el criterio económico es la convergencia del
precio al coste mínimo mercado a mercado. Lo que el panel pidió y cambia partes ya publicadas (veredictos de las partes II, VII y VIII;
medidas fiscales de 2026; coste público) queda para el autor (docs/v19/critica/sintesis.md, sección 3).

## V19.2: suelo y demanda por áreas urbanas, con Madrid (2026-12-05)

**K15 (apertura de Madrid).** El autor preguntó si había que tener en cuenta el suelo donde más se demanda y si el estudio estaba al
nivel de un informe de la OCDE o del Banco de España. Se le propusieron cinco cambios y abrir Madrid, avisándole de que abrirla gasta
su validación sellada v6. Respondió: «Hazlo todo» (2026-12-05, 11:36 UTC). Se registra la apertura de la provincia 28 (todos los niveles)
en docs/v19/aperturas_v6.json y en docs/v2/holdout_accesos.md con holdout.registrar_apertura_v6(); la lectura pasa por
holdout.excluir_sellados_v6_salvo_abiertas(). Consecuencia: ningún evaluate_v6 posterior puede tratar a Madrid como fuera de muestra; las
otras diez provincias siguen selladas. Las cuentas de Madrid que V17 dejó en blanco se toman de v5 A4 (publicado antes del sellado v6).
Cambian de valor las cifras provinciales y de concentración de V19 (ERRATA).

**K16 (áreas urbanas).** La provincia no es el mercado. Se agrega por áreas urbanas: las del Atlas de las Áreas Urbanas del MIVAU si
están en data/raw/v19/areas_urbanas/; si no, una aproximación propia declarada (núcleos de 100.000 habitantes o más en 2025, unidos si
distan menos de 25 km; municipios a menos de 25 km de un núcleo). Demanda: padrón 2015-2025, afiliados de diciembre de 2015 y 2024
(cota inferior), hogares nuevos 2026-2040 del INE repartidos por la población municipal de 2025 (juicio experto). Oferta: viviendas y
solares del Catastro (territorio común). Un área con un núcleo sellado sale entera; la tabla da la parte de la población excluida.

**K17 (datos que la nube no alcanza).** El proxy del entorno de la nube bloquea mivau.gob.es, ine.es, ec.europa.eu, miteco.gob.es,
datos.gob.es y crossref.org. Las descargas de las áreas oficiales, el SIU, Red Natura 2000 y zonas inundables, la obra nueva del
MIVAU, EUROPOP2023 y la verificación de referencias se hacen en el PC del autor (sesión remota del 2026-12-05) y se suben a
data/raw/v19/ con manifiesto y sha256. areas_suelo.py las usa en cuanto están; mientras, lo dice en el texto.

**K18 (respuesta de la oferta).** Se publica la variación del log de las viviendas frente a la del valor tasado por área como cociente
descriptivo. No es una elasticidad (precio y cantidad se mueven a la vez); no entra en cifras_clave.

**K19 (revisión humana).** docs/v19/revision_externa_v19.md: perfiles, lecturas y preguntas para dos o tres revisores externos.

**K20 (áreas oficiales).** Con el Atlas Digital de las Áreas Urbanas 2026 del MIVAU en data/raw/v19/areas_urbanas/ (87 grandes áreas
urbanas, 759 municipios), P5 usa las grandes áreas urbanas oficiales y deja la aproximación propia (K16) solo como respaldo si falta el
fichero. Las cifras P5 cambian de valor respecto a la aproximación (ERRATA). Valencia pierde el 44 % de la población de su área por los
bloques sellados de V15 y V16; se dice en el texto.

**K21 (capacidad neta del suelo).** Capacidad = viviendas previstas pendientes de materializar en el suelo en desarrollo del SIU (MIVAU,
campo munnvivpnd), por hogar nuevo proyectado 2026-2040. Solo áreas con cobertura del SIU de al menos el 80 % de su población. Escenarios
de densidad y ejecución: ×0,75 (solo se ejecuta el 75 % de lo previsto; el Banco de España da ejecuciones del 28-46 % del suelo previsto
en las grandes áreas) y ×1,5 (densidad un 50 % mayor). Red Natura 2000: porcentaje de superficie. Zonas inundables (SNCZI, descarga manual del
autor): porcentaje de superficie a 100 años y de flujo preferente, cota inferior (solo tramos estudiados); no se restan del SIU, que no localiza los sectores. La capacidad no descuenta el atraso ni suma el suelo consolidado.

**K22 (escenarios migratorios).** Hogares de cada escenario = hogares del escenario central (INE 54562) × población del escenario /
población central (INE Proyecciones 2026-2075; contraste con EUROPOP2023, variantes BSL, NMIGR, LMIGR y HMIGR, relativas a BSL). Supone
el tamaño medio del hogar igual entre escenarios: con saldo nulo exagera la caída de hogares, porque el envejecimiento eleva la tasa de
jefatura; por eso el rango publicado excluye el saldo nulo y lo da en nota. Calendario con el atraso central y la reposición central.

**K23 (precio de la vivienda reciente).** Robustez del criterio de precio con el valor tasado de la vivienda libre de hasta 5 años
(MIVAU). El MIVAU no publica un corte a 2 años; se usa el de 5. Mismas provincias, mismo año (2024, tope V18) y mismo coste.

**K24 (bibliografía).** Crossref consultado desde el PC del autor: 162 de 164 DOI existen. Sin cuartil Scimago (403), ninguna referencia
pasa a VERIFICADA; las que tienen DOI comprobado se marcan «DOI verificado; cuartil no verificado».

**K25 (cuartil del año de publicación).** Por decisión del autor (2026-12-05), el cuartil es el SJR del año de publicación de cada
artículo; para 2026, el SJR 2025 rotulado como aproximación; antes de 1999, «no disponible». src/v19/cuartiles.py, sin red. Ampliación del mismo día, aceptada por el autor: si falta la tabla del año
(o la revista no está indexada ese año), SJR 2025 rotulado «aproximación» con el motivo; no se descargan más tablas.

**K26 (informe ejecutivo, versión 2).** Por petición del autor (2026-12-05: «el encuadre no es del todo bueno… fuentes citadas y
cifradas con su link… explica y refuta las críticas y argumentos políticos… hilo conductor»), src/v19/informe_ejecutivo.py se rehace:
resumen con situación, complicación y resolución; árbol de cinco preguntas (qué ha pasado, por qué, dónde, qué funciona, hasta cuándo) con
un marcador de sección en cada página; nuevas páginas de precio nominal y real, esfuerzo, crédito, comparación europea, producción frente
a hogares, demografía, componente común, contabilidad de la subida (versión de juicio experto, rotulada), tabla de factores, debate público
(nueve afirmaciones: seis con el veredicto de la auditoría de V17 y tres rotuladas «lectura de este informe»), medidas con su veredicto,
contraste con las instituciones y confianza con «qué la cambiaría»; anexo de 50 fuentes numeradas por autoridad con enlace, citadas en el
pie de cada página. Las cifras nuevas que dibuja salen de src/v19/series_nacionales.py (P7, 11 cifras V19-P7-*, descriptivas, C4, con los
topes de sellado de V18; sin estimación). Ninguna cifra publicada cambia. Los enlaces vienen de los registros de descarga del repositorio y
de docs/v19/bibliografia_autoridad.md; no se pudieron abrir desde la nube (proxy).

## K27 (2026-12-05) · Informe ejecutivo v3: densidad, ciclos, Europa y econometría

A petición del autor («mucho hueco en blanco en algunas y mucho texto en otras»; «¿qué pasa con nuestra parte econométrica…, por qué has
descartado lo que has descartado y qué criterio de inclusión has seguido?»; «¿y el análisis histórico? ¿y el europeo?»; «revisa de nuevo el
repositorio»), el informe pasa a 31 páginas: tarjetas del resumen con una cifra grande; tres viñetas por página; impresión que llena la
página; debate en una página de nueve tarjetas con cifra; contabilidad de la subida titulada «de cada 100 puntos»; déficit frente a Banco de
España y Comisión en el contraste. Páginas nuevas: cinco ciclos 1995-2026 (V8-OBS, V12-B1, V8-M8, V8-M1, crédito y terminadas de P7),
España frente a la UE-27 (CA-EU, mediana y percentil 75), y la sección «Lo que mide la econometría» (14 diseños de V18 con estimación, IC95,
p ajustado, clase y literatura; largo plazo, predicción y votos de V8; método y criterio de inclusión). Titularidad (V12-B5) y zonas
tensionadas (V9-D1a, con pretendencias) entran en el debate y las medidas. Los p ajustados y los F se leen de
output/v18/estimacion/*/resultado.json; ninguna cifra de cifras_clave cambia y no hay estimación nueva (C4 donde aplica).

## K28 (2026-12-05) · Informe ejecutivo: lectura independiente, página humana y versión móvil

Tres lectores independientes (progresista, liberal-conservador, no economista) revisaron la v3. Se aplicó lo que se sostiene sin cambiar
datos: medidas de precio reconciliadas en una frase; déficit hasta 2024, hasta 2025 y atraso con emancipación; «de los 14,9 puntos…»;
la migración como motor contable de hogares separada de «culpar a un grupo»; límites del Catastro; «el precio cubre el coste» en lugar de
«rentable»; «referencia, no objetivo» para la media social de la UE; agilidad de planeamiento y licencias; temas no evaluados declarados;
glosario. **Corrección de lectura:** los veredictos de V17 de la tabla de medidas se emiten sobre los enunciados anteriores del propio
proyecto (columna «antes»), no sobre la medida; la v2-v3 los mostraba como veredicto sobre la medida (p. ej., «ayudas: incorrecta»). La tabla
pasa a resumir el texto corregido («después») con una columna uniforme «efecto medido en España», y los veredictos del debate se rotulan
como lectura de este informe sobre la afirmación pública. Ninguna cifra cambia. Nuevas: página «Lo que cuesta entrar» y movil.html (siete
pantallas, mismas cifras de cifras_clave).

## K29 (2026-12-05) · Ediciones revisadas de la ECP del INE en el informe ejecutivo

Comprobación de las cifras más recientes del INE (descargas desde el PC del autor; la nube no llega a servicios.ine.es). Solo dos
revisiones afectan a cifras dentro del tope de sellado de V18: la población a 1-1-2026 (ECP320) y los hogares a 1-1-2026 (ECP355533). El autor
eligió «Adoptar las dos revisiones». Se guarda un extracto literal con URL y sha256 de los JSON originales en
data/raw/v19/ine_revisiones_20261205/, y src/v19/revisiones_ine.py emite V19-P8-* con la identidad contable de V17-D3 (saldo vegetativo
sin cambios). El informe ejecutivo pasa a las P8; las V17-D3 se conservan (ERRATA). V19-P7-HOGARES-POR-VIVIENDA-2021-2025 sigue con la
base pública (diferencia de 376 hogares, sin efecto en la cifra redondeada). No se adoptan datos posteriores al tope (IPV, EPA,
hipotecas y compraventas de 2026T3, ECP de 1-4-2026 en adelante): abrirlos exigiría cambiar los topes de V18 y gastar validación sellada.

## K30 (2026-12-05) · Publicaciones de 2026 en la bibliografía y el informe ejecutivo

Orden del autor del 2026-12-05 («si hay nuevos estudios y publicaciones que incluir, limitaciones… hazlo»; tarjeta «Las dos cosas»).
Se añaden seis publicaciones de 2026 (docs/v19/bibliografia_autoridad.md, refs. 35-40) y tres limitaciones. El informe ejecutivo las
cita en texto, sin cifras propias de ellas (la regla de cifras_clave se mantiene): BdE IEF otoño 2026 en la página de crédito; FMI WP
2026/065 en concentración; Fedea DT 2026/02 en factores; Pérez García (2026) y Defensor del Pueblo (2026) en medidas. Ninguna cifra de
cifras_clave cambia. La reestimación con datos posteriores al corte queda pendiente de la decisión del autor sobre la evaluación sellada
(docs/v18/plan_replicacion_adenda.md, 1.11): los datos mínimos de las 7 hipótesis son de 2027-2028.

## K31 (2026-12-05) · Apertura del corte temporal de V15 y V18 y reestimación con datos hasta 2026T3

Orden del autor en dos tarjetas: «Sí: reestimar con datos a 2026T3» (22:08 UTC) y «Todo ahora» (22:11 UTC), ambas con la consecuencia
escrita: las 7 hipótesis de la evaluación sellada de V18 (E1-A1, E2-A1, E3-A1, E3-A2, E3-A3, E5-R1, E6-R2) y las 5 de V15 (H1-H5) quedan
**cerradas sin evaluación, en C4 de forma definitiva**. Ninguna podrá llegar a C3 con estos datos. Registro: docs/v19/apertura_corte.json
y docs/v2/holdout_accesos.md (src/holdout.py: apertura_corte, registrar_apertura_corte; evaluate_v15 rechaza las cerradas).

- **Topes nuevos, fijados antes de descargar ni ver datos:** 2026T3 (trimestral), 2025 (anual), 2026-09 (mensual); nunca por debajo del
  tope de V18; las fechas únicas no cambian; ediciones hasta 2026-12-31. src/v18/sellado.tope los aplica con el manifiesto por defecto.
- **Sin cambio:** exclusiones espaciales (provincias v6 salvo Madrid, bloques de V15 y V16); ventanas de los episodios históricos (E2 Ley
  11/2020, E3 1998-2010, E6 cohortes, E8 ITP), que no dependen del corte.
- **Qué se reestima:** las especificaciones cuya muestra termina en el tope (E1 si hay SERPAVI 2025, E2-A1 y E2-A2, E5, E6-R2 si hay
  IPVA 2025, E7, E9, E12, F1-F3). Código de estimación sin cambios salvo el fin de la ventana; el resultado anterior se conserva y se
  compara. Toda cifra de cifras_clave que cambie va a ERRATA.
- **Dónde:** en el PC del autor (Remote Control): la base completa (data/base/hechos.parquet) y la red a INE, MIVAU y BdE solo están allí.

### K31 · Resultado (2026-12-05, noche)

- **Qué datos hay de verdad.** Las descargas del PC del autor (data/raw/v19/actualizacion_20261205, 38 ficheros) traen 2026T3 del INE
  (IPV, compraventas, EPA, IPC de alquiler, CNT), del BdE y del BCE. NO hay edición nueva del MIVAU (valor tasado hasta 2026T2, visados y
  obra hasta 2026-06: las 21 tablas del CDN son idénticas byte a byte; data/raw/v19/actualizacion_20261205/comprobacion_mivau_e359.csv),
  ni de los choques monetarios de Jarociński y Karadi (2025-10 en la publicación vigente), ni del empleo provincial de Eurostat (2024), ni de
  la renta de los hogares de la CNT para 2026T3, ni del IPVA (el de 2025 sale en 2027), ni de SERPAVI 2025.
- **Paso A** (src/v19/actualizacion.py): 2025 en 8 series anuales provinciales por agregación exacta de sus trimestres (324 filas tras la guarda de fuga v6).
- **Paso B** (src/v19/paso_b_overlay.py): los paneles y la base se reconstruyen en una copia aparte con los ficheros nuevos y solo se
  añaden los periodos nuevos de las claves de V18 cuyo histórico común coincide exactamente con la base (16 filas tras la guarda de fuga v6, 2026T3 en IPV nacional
  y de las CCAA no selladas, compraventas, crédito nuevo, euríbor, IPC de alquiler y tipo hipotecario). Las series que el origen ha revisado hacia
  atrás (deflactor, PIB, población trimestral) NO se alargan: no se mezclan ediciones. Las filas quedan en
  output/v19/actualizacion/paso_b_filas.csv.gz (versionado), así que la base se reproduce sin la copia.
- **Ventanas.** Una ventana atada al corte termina en el tope o en el último periodo publicado si es anterior (E8: fin_ventana y
  sin_cola_vacia; BVAR: fin = último trimestre del valor tasado y sin cola incompleta; E7 LP: las dos proyecciones de la razón a h = 12
  en la misma muestra). Con el corte de V18 (V19_SIN_CORTE=1) E7, E7-BVAR y E8 se reproducen byte a byte.
- **Resultado** (output/v19/reestimacion/comparacion.csv): cambian 9 de 108 cifras (E12 ×6 con 2025, E7-R1-cv, E8-R2 y E8-A2, dos MDE
  que bajan sin llegar al umbral) y **ninguna cambia de clase**. E5, E7-A1 (BVAR), E7-R1 (precio), E8-R1 y F1-F3 no cambian.
- **E2 (Incasòl)** no se reestima: la descarga del 2026-12-05 (en el PC del autor, fuera del repositorio; sha256 e70d9bfb…) añade 2026T2
  pero revisa 2026T1 (de 686 rentas, 290 pasan a vacío y 32 se redondean); el dato no es redistribuible y la base de la nube no lo lleva.
  E2-R1 tiene la ventana fija de la Ley 11/2020 (2019T1-2022T1) y no cambia; E2-A1 y E2-A2 son MDE (NO ESTIMABLE). Queda como tarea
  del autor si quiere el trimestre (habría que tratar la revisión de 2026T1).
- **cifras_clave.** Las V18-* no se sustituyen (son el resultado de V18 con su corte pre-registrado). Cada cifra que cambia entra como
  V19-K31-<id> (src/v19/reestimacion_hechos.py, en `make v19`), con entrada en ERRATA.md (informativa: no es un error). El informe ejecutivo
  cita la reestimación en el anexo de econometría.

## K32 (2026-12-06) · Informe ejecutivo para lectores no economistas, con mapas

- **Orden del autor (2026-12-06, 08:04):** el informe «se hace largo», la formación de hogares por origen «no queda clara», una idea por diapositiva con gráficos más grandes y menos texto; explicar el problema a largo plazo cuando se acabe el suelo en las regiones con más empleo, el empleo en otras regiones, una posible fecha en que baje el flujo y por qué, por qué se concentra el trabajo; mapas de Europa, España y regiones con barrios; comparación de periodos clara; «a prueba de tontos».
- **Datos nuevos (solo lectura, data/raw):** data/raw/v19/mapas_20261206/ (descargado en el PC del autor, commit 435e0c3: Eurostat NUTS 2 de empleo, PIB y servicios intensivos en conocimiento; INE Proyecciones de Población 2026-2075, flujos; Estadísticas de Migraciones) y data/raw/v19/geo_europa_20261206/ (Nuts2json 2024, EPSG:3035; manifiesto con sha256).
- **Código:** src/v19/svgmapa.py (dibujo SVG sin datos) y src/v19/mapas.py (en `make v19` después de reestimacion_hechos.py): 7 mapas y 4 tablas en output/v19/mapas/, 36 cifras V19-P9-* (C4, descriptivas) y sección P9 de output/v19/informe.md.
- **Guarda de fuga:** holdout.excluir_sellados_v6_salvo_abiertas (Madrid abierta), sellado.mascara_v15_v16 en municipios y secciones y tope de sellado de V18 (K31) o, si la variable no está en el manifiesto, año ≤ 2025. Las comunidades selladas también se excluyen en los mapas NUTS 2 (rayadas). Las proyecciones del INE son supuestos, no datos observados.
- **Resultados que cita el informe:** España es la 10.ª de la UE-27 por subida real del precio desde 2015 y la 2.ª por migración neta por habitante; en 14 de 16 países la región de la capital se queda más empleo nuevo que su peso (Madrid: 15.7 % del empleo en 2015, 17.3 % del creado 2015-2025); el 42.8 % del empleo creado está fuera de las cinco provincias que más crean; Guadalajara (+37.7 por 1.000) y Toledo (+25.8) ganan población de otras provincias; el municipio de Madrid tiene 0.82 viviendas pendientes en el planeamiento por hogar nuevo; la proyección del INE deja las llegadas netas en la mitad de las de 2026 en 2037.
- **Informe:** 35 páginas (36 en PDF con la portada). Nuevas: cómo leer (glosario en lugar del árbol), cuatro épocas comparadas en lenguaje llano (sustituye al mapa de calor de cinco ciclos), Europa en mapas (sustituye a la página de índices y a la de España frente a la UE), «de cada 100 hogares nuevos» (aclara que la parte de los nacidos fuera es contable e ilustrativa), España por provincias (dos mapas), por qué se concentra el trabajo (mapa NUTS 2 y capitales), área de Madrid, barrios, precio frente a coste en mapa, llegada de población (historia y proyección) y largo plazo. Retiradas: tabla de factores, barras de viviendas por 100 habitantes y cuota de las cinco provincias (sus cifras pasan a los mapas). Texto de cada página: título en una frase llana y dos o tres ideas cortas.
- **Bibliografía:** De la Roca y Puga (2017), REStud, Q1 con SJR 2025 como aproximación; DOI sin comprobar en Crossref desde la nube (rotulado NO VERIFICADO en el anexo de fuentes).
- **Sin cambios** en cifras existentes ni en veredictos; solo cifras nuevas V19-P9-*.

### K32 bis (2026-12-06) · Estructura piramidal y terminología canónica
- Petición del autor: lenguaje profesional sin ambigüedades (nominal y real, saldo migratorio, formación de hogares, coste de reposición, pp), menos páginas y solo lo necesario; secciones elegidas como lo haría un consultor o investigador, índice al principio, hilo conductor, MECE, respuesta primero por sección y estructura piramidal.
- Decisión: idea rectora en portada; página 2 «Resumen ejecutivo e índice» con seis respuestas encadenadas (acceso, causa, territorio, debate, solución, horizonte), cada una con su cifra y su página; cada sección abre con su respuesta y las páginas la sostienen. El debate va antes de la solución para descartar explicaciones únicas antes de proponer.
- Se retiran páginas redundantes (cómo leer, alquiler, crédito, varianza común, barras de seis áreas, mapa de empleo, suelo, dos mundos, escenarios). De 35 a 26 páginas más portada. Ninguna cifra nueva ni cambiada; mismo marco de capas.

### K32 ter (2026-12-06) · Formato de consultoría y anexo técnico legible
- Páginas de gráfico con texto al lado (4, 7, 18 y 19): gráfico a todo el ancho y conclusiones numeradas debajo.
- Página 22: solo los 8 diseños estimados en la tabla; los 6 no estimables, aparte y con su motivo en lenguaje llano.
- Página 23: una idea (ningún modelo supera a la inercia del precio) con tres conclusiones; la tabla de votos pasa al documento técnico.
- Página 24: embudo con cifras (14 → 8 → 1 → 0; 70 → 2) y tres reglas con ejemplo. Página 25: cada afirmación con su cifra, semáforo de confianza y qué significa para el lector.
- Sin rutas, nombres de scripts, firma de generación ni versiones internas en el texto visible. Los identificadores de cada cifra pasan a un atributo de datos de la página y a output/v19/informe_ejecutivo/trazabilidad.csv (página, título, cifras), para revisores.

### K32 quater (2026-12-06) · Comentarios del autor sobre el PDF (págs. 6-27)
- Etiquetas de mapas con halo dibujado aparte (sin paint-order) y muestra rayada en SVG: se leen en cualquier visor de PDF.
- Títulos a todo el ancho en todas las páginas. Pág. 7: líneas rotuladas (demanda frente a producción necesaria). Pág. 8: barra de 100 a todo el ancho. Pág. 9: barra única de 2022-2026 y qué se sabe del resto (contribuciones del SVAR con bandas, probabilidad del factor mayor, componente común). Pág. 10: la población sigue al empleo (cuota de afiliados). Pág. 11: gráfico de pesas ordenado por diferencia. Pág. 12: «Madrid no cabe en Madrid». Pág. 13: qué factores locales y por qué importan. Pág. 16: fuentes por fila y «evaluación en España» (pendiente por falta de datos, no ineficacia). Pág. 20: cifras clave arriba. Pág. 27: sin los tres bloques.
- Pág. 14: el autor eligió ordenar por menciones en prensa (GDELT, recuento desde su PC); pendiente.


## K32 quinquies (2026-12-06) · Bucle de revisión, ronda 1
- Revisor con el criterio del autor (pirámide, MECE, respuesta primero, una idea por página, sin metadatos internos): 6,5/10. Aplicados sus hallazgos y los comentarios del PDF del autor: eje y valores en la página de producción, barra 100 % de hogares, candidatos para el «resto» de la subida (SVAR, C4, sin lenguaje causal), mapa de tramos con tarjetas, embudo en el anexo econométrico, bolas de confianza, página de síntesis antes de las fuentes, relleno de huecos en impresión.
- Pendiente: orden del debate por menciones en prensa (GDELT, recuento desde el PC del autor).
- Ronda 2 (revisor: 7,0/10). Aplicado: periodos explícitos en las cifras de producción (media 2024-2025) y hogares (2021-2025); «puntos logarítmicos» en lugar de «pp» para variaciones de log; sin etiquetas de capa ni «proyecto» en el texto; «excluida de este análisis» en los mapas; lenguaje no causal en medidas y debate; págs. de empleo europeo y precio/coste rehechas; síntesis con cifras; URL completas en fuentes. El recuento de prensa por GDELT falló (límite de la API por IP y ventana de unos 3 meses): pendiente de decisión del autor.

## K33 (2026-12-06) · Revisión de coherencia del informe ejecutivo y conciliación de magnitudes
Orden del autor: corregir diez incoherencias sin cambiar la tesis ni rehacer el análisis; conciliar cada magnitud en una cifra de referencia (periodo, unidad e identificador) con comprobación automática; ser lo más honesto y científico posible: si una cifra conciliada contradice un mensaje, cambia el mensaje, no la cifra. Sin fe de erratas, porque el informe no se ha compartido todavía.
- Apertura de las diez provincias v6 restantes (07, 22, 26, 30, 31, 33, 35, 38, 44, 50) para todas las cifras descriptivas (docs/v19/aperturas_v6.json y docs/v2/holdout_accesos.md). La validación sellada v6 queda gastada en todas.
- Reglas de elección fijadas antes de ver el resultado:
  - Precio real por ciclos: deflactor del PIB y ventanas de la contabilidad de V18 (1995T1-2007T4, 2008T1-2013T4, 2014T1-2019T4, 2022T3-2026T2), en %, 100×(e^Δ−1). Es la misma serie del gráfico del precio. Con el IPC y las ventanas de V8 (+112 % y −36 %) se declara como sensibilidad.
  - Precio sobre coste: medida principal el precio de la vivienda de hasta 5 años (compite con la obra nueva); el valor tasado de todo el parque es la sensibilidad.
  - Seis mayores áreas urbanas: regla previa (las seis con más población) con todas las provincias. Entra Asturias central y sale Alicante-Elche (con Alicante: 55 %).
  - Escenario central: el triple gradual. El triple desde 2026 es la cota optimista.
  - Hogares: ECP revisada (K29) como referencia. La descomposición de Shapley usa la edición anterior y lo dice.
  - Esfuerzo del inquilino: sobrecarga oficial por hogar (26,8 %, ECV 2025), no el alquiler nuevo sobre la renta de una persona.
- Cambios de mensaje que impone la conciliación:
  - población nueva en las seis áreas, 69 % → 52 %;
  - provincias por encima del coste, 4 de 40 → 6 de 45;
  - reparto del déficit, 35/23/42 → 36/45/19;
  - el pico del crédito, 62 % en 2010 (no en 2007);
  - el suelo escasea en Madrid, Barcelona, Valencia y Alicante, no en todas las áreas.
- src/v19/conciliacion.py: 33 magnitudes. Escribe output/v19/informe_ejecutivo/conciliacion.{csv,md} y falla en `make check` si el informe imprime otra cifra, una variante antigua o si la tabla está caducada.
- Pendiente, no reproducible desde el repositorio:
  - tipos con ventana desde 2021T4;
  - DOI de De la Roca y Puga (Crossref bloqueado desde la nube);
  - afiliados hasta 2025;
  - mapas provinciales de población (2015-2024) y de terminadas por habitante (2015-2023), por el último dato de la base.

## K34 (2026-12-06) · Revisión independiente: 16 correcciones aprobadas por el autor
- Origen: cinco revisores independientes (síntesis en la carpeta del proyecto, revision_independiente/00_sintesis.md). 30 de 33 magnitudes se reprodujeron a ciegas. El autor aprobó las 16 correcciones (A-P) y las de fuentes tal como se propusieron.
- Decisiones del autor:
  - Producción de referencia = viviendas terminadas libres + protegidas (MIVAU 32101000 y 31306000). La serie solo de libres queda como mínimo declarado (V19-P7-TERMINADAS-LIBRES-MEDIA-2021-2025, min de V19-P1-PROD-ACTUAL).
  - Municipios de los bloques sellados de V15/V16: abiertos SOLO para lo descriptivo (docs/v19/apertura_municipios_v15_v16.json, acceso registrado en docs/v2/holdout_accesos.md). src/v18/sellado.mascara_v15_v16_descriptiva sustituye a mascara_v15_v16 en areas_suelo, mapas y umbral_concentracion.
- Cambios de método:
  - Escenarios: el atraso suma el trimestre de hogares 2025T4→2026T1 que faltaba (V19-P1-HUECO-HOGARES).
  - Producción necesaria a 10 años unificada con los supuestos del objetivo de 2041 (V19-P1-PROD-CIERRE-2036).
  - Serie migratoria única por periodo (Estadística de Migraciones; la expansión 2003-2007 se rotula como otra fuente).
  - Mediana de la UE leída de cobertura; min/max de CA-EU son los percentiles 25 y 75 (sentido_min_max corregido).
- Mensajes que cambian (antes → después): «casi triplicar» → «más que duplicar» (×2,3 cierra en 2041); triple gradual «deja unas 190.000» → «cierra hacia 2039, no antes de 2041 en el 41 % de las combinaciones»; «tres hogares por vivienda» → «más de dos y medio»; «séptima parte» → «sexta parte» de 2005-2007; seis áreas = Madrid, Barcelona, Valencia, Sevilla, Málaga y Bilbao (34 % de las viviendas nuevas); el suelo apenas cubre los hogares nuevos en Madrid, Barcelona y Valencia (Alicante pasa a 1,20).
- Fuentes: 62 numeradas, todas citadas; altas mivau_prot, ine_ipva, ine_ipc, gva, notariado, registradores, Phillips, Shi y Yu (2015, DOI comprobado en Crossref); bajas sin cita.
- conciliacion.py: 39 magnitudes, 0 discrepancias. Sin ERRATA (nada compartido aún).

## K35 (2026-12-06) · Segunda revisión independiente: correcciones A-K aprobadas por el autor
- Cuatro revisores a ciegas sobre 3f535a5 (escenarios, producción, territorio, texto). Todas las cifras de la tesis se reproducían; el autor aprobó las propuestas A-K («Aplicar todas»).
- A · Tesis: «más que duplicar» → «producir de media ×2,3; con la subida gradual, unas 265.000 al año desde 2031» (V19-P1-PROD-CIERRE-2041-RAMPA, -2036-RAMPA).
- B · Atraso coherente con Q (libres + protegidas): central − P/2 y máximo − P, P = protegidas 2021-2025 (56.323). Brecha 2041 al ritmo actual 1,96 M → 1,93 M.
- C · Una sola convención: año a cuyo 1 de enero la brecha está cerrada (calendario devuelve t+1). Triple gradual 2040 (2039-2041); triple desde 2026, 2036.
- D · «41 %» = 11 de 27 combinaciones sin ponderar; sensibilidad a la rejilla en V19-P1-CIERRE-X3-RAMPA-NO-CIERRA-RANGO (p1_rejilla_sensibilidad.csv).
- E · Suelo: «no cubre en Barcelona ni en Valencia; en Madrid, justo en 1».
- F · Seis áreas: se retira «allí se terminan menos viviendas por habitante nuevo que en el resto» (en 2020-2025 no se sostiene: 27 frente a 27); cifras P5-*-2020-2025.
- G · Empleo provincial con las 52 provincias (mapas lee la EPA del bruto: la capa de la base no tenía 2025 en las diez provincias abiertas en K33). H · Ocupados a 10 años recalculados (V19-P1-EMPLEO-INCREMENTO-10A). I · Déficit 2021-2025 sin la variante «sin protegida» (V19-P7-DEFICIT-2021-2025). J · Cuotas de la pág. de la solución rotuladas «de la necesidad acumulada». K · IPV del INE 2015-2025 (V19-P7-IPV-2015-2025).
- Errores corregidos: tabla de confianza y documento final con el mensaje antiguo («quedan unas 0»); mapa de viviendas por habitante con las uniprovinciales (serie CCAA del MIVAU) y nota «sin dato»; redondeo +28,5 %.
- Pendiente (no aprobado en A-K): vacías + triple «en diez años» frente a cálculo de golpe; «una sexta parte» (×6,5) frente a «menos de una sexta parte»; selección por resultado en «las cinco provincias que más empleo crean». Sin ERRATA (nada compartido).

## K36 (2026-12-06) · Tercera revisión (equipo rojo): correcciones L-W aprobadas por el autor
- Cuatro revisores intentaron desmontar cada cifra (síntesis en la carpeta del proyecto, revision_independiente/ronda3/00_sintesis.md). El núcleo se sostiene; cuatro piezas no: alquiler nuevo «donde hay datos», el título de Europa, «19 % a los tipos» y el cierre con vacías en 2031. El autor aprobó L-W («Aplicar todas»).
- L · Alquiler: dato nacional del IPVA (+19,3 % contratos nuevos 2021-2024; en vigor +7,5 %; Comunitat Valenciana +28,5 % como la más alta) (V19-P7-IPVA-*).
- M · Europa: misma ventana 2022-2025 para precio (5.º de 26) y saldo migratorio (6.º de 27) (V19-P9-EU-RANGO-*-2022, V19-P9-EU-N-*).
- N · Tipos: «de −18 % a +19 % según la ventana» (V19-P7-TIPOS-PARTE-VENTANA-COMPLETA); sensibilidad de inmigración con E9 y subida real con el IPV (+20,3 %, V19-P7-IPV-REAL-2022T3-2026T2).
- O · «menos de una sexta parte» de 2005-2007; la prueba GSADF se rotula de poca potencia.
- P · Tesis: primero lo que obliga (unas 265.000 al año desde 2031, ×2,7), después ×2,3 de media. Confianza del calendario «Baja»: tres sensibilidades fuera de la rejilla impiden el cierre en 2041 (rampa con dos años de retraso, 10 % de lo nuevo a vivienda no principal, reposición del 0,15 % del parque; V19-P1-X3-RAMPA-FUERA-*).
- Q · Vacías movilizadas a lo largo de diez años: cierre en 2033 (triple desde 2026) y 2036 (triple gradual) (V19-P1-CIERRE-X3-VACIAS-10A, -RAMPA-VACIAS-10A).
- R · Ocupados: 541.000 para cerrar en 10 años y 363.000 para 2041 (V19-P1-EMPLEO-INCREMENTO-2041). La síntesis proponía unos 473.000 para 2041; la cifra reproducible con la misma producción del objetivo de 2041 es 363.000 y es la que se imprime.
- S · Precio sobre renta un 11 % por debajo de 2007 y al menos el 30 % de compras sin hipoteca (pág. 3); 31,7 % de jóvenes rotulado EPA.
- T · Precio real frente a 2008: −15 % con el valor tasado y −3 % con el IPV del INE (V19-P7-IPV-REAL-FRENTE-PICO).
- U · Empleo con conjunto fijado en 2015: 41,4 % del empleo y 46,4 % del nuevo (V19-P9-PROV-TOP5FIJO-*); tramos de precio/coste con su rango por coste (alto 31-48 %, medio 39-45 %, bajo 7-31 %).
- V · Áreas con poco suelo: 9 (de 4 a 14); 4 con los solares del Catastro; Madrid y Barcelona 1,17 y Valencia 1,10 con solares (V19-P5-SIU-*-SOLARES).
- W · Debate simétrico: «construir más no baja los precios» = contradicha por la literatura (Mense; Asquith, Mast y Reed 2023, Q1, DOI comprobado en Crossref), sin medir en España; suelo «engañosa a escala nacional»; topes «no añaden viviendas y pueden reducir la oferta de alquiler (evidencia mixta en Cataluña)»; el déficit de oferta tampoco tiene magnitud medida en el precio.
- conciliacion.py: 46 magnitudes, 0 discrepancias (nuevas: alquiler_nuevo, ue_rango_2022, tipos_rango, empleo_2041, empleo_top5; se retira parte_sin_reparto, que ya no se imprime como %). Fuentes: 63 numeradas, todas citadas. Sin ERRATA (nada compartido).

## K37 (2026-12-06) · Reestimación con los bloques de V15/V16 abiertos para los modelos
- Orden del autor: «Hazlo» (reestimar los modelos afectados por los cambios del día) y, en la tarjeta, «V15 y V16»: los bloques sellados de V15 y V16 se abren también para los modelos (docs/v19/apertura_modelos_v15_v16.json; acceso en docs/v2/holdout_accesos.md). La evaluación sellada de V15 y de V16 (7 preguntas pendientes) queda cerrada sin hacer: C4 definitiva. V19_SIN_CORTE=1 reproduce V18 con los bloques fuera (output/v19/reestimacion_k37/reproduccion/: E1 y E6 idénticos byte a byte; E2 idéntico salvo A1 y A4, que dependen de la edición de Incasòl).
- Terminadas libres + protegidas (V19_TERMINADAS_TOTAL=1): la sensibilidad no se pudo calcular; las tres variantes (E3-R1q-v1, E3-R2q-v1, E5-R1-v6) heredan NO ESTIMABLE de su principal.
- Reestimados: E1, E2 (+B6), E3, E4/E10-E12, E5, E6 y E8 (src/v19/reestimacion_k37.py; E1, E2 y E6 en el PC del autor con datos descargados el 2026-12-06: Incasòl 47.541 filas, edición de V18 no recuperable; Catastro INSPIRE de València; HUT de Barcelona por la API CKAN).
- Resultado: E2-R1 −0,038 → −0,041 (SUGESTIVO, 59 tratados); E10-A1 1,07 → 1,17 (ASOCIACIÓN; el IC deja de cruzar el cero; sin relación en la variación 2019-2024). Pasan a ser estimables E1-R1 (MDE 0,0017 < 0,038) y E6-R1 (0,041 < 0,062), nunca estimados antes: se escribió su orquestación siguiendo el plan; ambos ASOCIACIÓN con efecto prácticamente nulo. E1-R4: IC90 dentro de ±0,05 (efecto nulo acotado) con dos pruebas débiles nuevas; clase por K8 bis = ASOCIACIÓN, confirmada por el autor el 2026-12-06 (tarjeta: «Asociación»). Ninguna otra clase cambia.
- Revisión independiente (ronda4/, dos revisores): clases de E1-R1 y E6-R1 sostenidas. Correcciones aplicadas: clase propia K12 en las V19-K37-* (solo E2-R1 puede ser SUGESTIVO); comparación con la reproducción (efecto de la edición frente al de los municipios); K7 activa por defecto en los clasificadores comunes (ninguna clase de V18 cambia) con test; solapamiento de IC en las pruebas B4; textos de cobertura calculados; glosario de NO CONCLUYENTE corregido en el informe.
- Decisiones de implementación (después de ver los coeficientes, salvo que se indique): placebo de adelanto como prueba de pretendencias de E1-R1 (plan 1.1 d-f, previo); placebo de resultado ausente = prueba débil (desviación C5, previa); VU como prueba B4 de E1-R1 (ya en el código de V18; D6 la llamaba diagnóstico: dos lecturas, se toma la prudente, K8 bis); «B4 no realizable = prueba débil» solo en E6-R1 y E1-R1 (aplicada a todo, E1-R4 de V18 pasaría a ASOCIACIÓN: decisión del autor).
- El informe ejecutivo mantiene en la tabla las estimaciones pre-registradas (V18) y añade una nota con la reestimación. Las V19-K37-* son provisionales hasta repetir la réplica independiente (I8) con la muestra nueva.
- K38 (2026-12-06): nuevas dimensiones del informe ejecutivo sin análisis nuevo. Decisiones del asistente: (1) «el alquiler sube más que la compra» no se afirma: depende de la medida; lo que sí se sostiene es contratos nuevos frente a vigentes; (2) los escenarios de medidas (V7.1) se presentan frente a no aplicarlas, no como bajadas absolutas; (3) los plazos de cada medida se rotulan como lectura del informe; (4) quién decide se apoya en el reparto de competencias (CE art. 148.1.3.ª, LBRL art. 25.2.a, Ley 22/2009).

- 2026-12-06 · Sostenibilidad del esfuerzo (pregunta del autor «¿qué no estamos viendo?»): la necesidad tras el cierre (102.000/año) es un mínimo porque la reposición central es el 0,026 % del parque; se muestra como sensibilidad el 0,15 % (parque = déficit 2021-2025 entre su peso en el parque, 26,6 M; 133.000/año). Lo que suaviza el pico se rotula como lectura del informe; la reposición real queda pendiente de la edad del parque (Catastro). Referencias de método sin DOI comprobado no se añaden.

## K39 (2026-12-06): capacidad de oferta (orden del autor: «Analiza los 6 puntos»)
- src/v19/k39_oferta.py (make v19, tras mapas): V19-P10-* desde las descargas oficiales de data/raw/v19/k39_20261206 (EPA, ETCL, Censo 2021, ECEPOV 2021). Descriptivo C4, sin estimación.
- La sensibilidad de reposición del 0,15 % del parque se sustituye por la reposición potencial por antigüedad (viviendas que cumplen 80 o 100 años en 2026-2040 según el Censo 2021; reparto uniforme en cada tramo). Lo necesario tras el cierre pasa a leerse como un rango (mínimo con la reposición de v5.1; máximo con la potencial); el mensaje «no como flujo constante» se mantiene y «a la mitad» pasa a «entre un tercio y más de la mitad».
- Coste por vivienda de construir: el mismo coste por contrata de la regla precio-coste (umbral_concentracion.COSTE_EJECUCION) por 90 m² construidos, sin suelo; el plan estatal 2026-2030 se lee como escala (viviendas que pagaría enteras), no como previsión.
- Plazos de licencia: sin estadística oficial; se cita BBVA Research (2024) como fuente sectorial.
- GDELT: la API respondió 429 desde el PC del autor; sin datos, la pág. del debate no cambia de orden.
- 2026-12-06, decisión del autor («Sí, regla general»): «B4 no realizable = prueba débil» se aplica a todos los diseños, no solo a E1 y E6. Hoy no cambia ninguna clase publicada (ningún diseño es IDENTIFICADO y E2-R1, el único SUGESTIVO, no tiene una B4 no realizable que lo rebaje). Se incorporará al código de cada diseño en su próxima reestimación; no se ha reestimado nada ahora.
- 2026-12-07, réplica I8 con la muestra K37 (output/v19/reestimacion_k37/replica_i8/): E2-R1 cumple (1,3 %, 0,09 EE): V19-K37-E2-R1 deja de ser provisional y sigue SUGESTIVO. E1-R4 no cumple el criterio relativo (24,5 %) pero la diferencia es de 0,07 EE con un coeficiente casi nulo; su clase ya es ASOCIACIÓN por K8 bis (confirmada por el autor), que no exige I8, así que nada cambia. E6-R1 sigue sin réplica ciega (provisional, ASOCIACIÓN). Ninguna cifra ni texto del informe cambia.
- 2026-12-07, GDELT: segundo intento desde el PC del autor sin datos (37 respuestas 429 y 3 vacías). La pág. del debate mantiene su orden; repetir con src/v19/gdelt_prensa.py desde otra red o con BigQuery.

## 2026-12-07 · v15 (revisión del v13, cambios de mensaje)
- Borja eligió «Aplicar todos». Una sola cifra de titular (265.000/año desde 2031, 2,7 veces); 226.000 y 289.000 solo como equivalencias rotuladas. Glosario déficit/atraso/brecha. Recomendaciones sobre instrumentos, condicionadas a la banda precio/coste. Tipos «19 % (12-27 %)». Palma (0,36) en el mensaje del suelo; Madrid «justo en 1,00». Plan estatal con su alcance real. Shapley = diferencias entre provincias.
- 2026-12-08 · El autor aprobó los 7 cambios de mensaje de la ronda 5 («Aplicar todos»). «Con tipos altos bajarán los precios» pasa a «exagerada». Detalle en docs/v19/v17_antes_despues.md.
- 2026-12-09 · Decisiones delegadas por el autor sobre lo pendiente de la ronda 5: ver docs/v19/v18_decisiones_delegadas.md (año base euros de 2025 con deflactor del PIB; R4 sin pasar a cotas; R3 y R7 como limitación).
- 2026-12-14: el autor dio el visto bueno al v18 («Aprueba tú y sigue»). Artifact del informe actualizado (versión privada del autor); PDF y documento técnico definitivos en la carpeta del proyecto. Pendiente del autor: compartir el artifact, la etiqueta, la Release y Zenodo (el asistente no puede crearlos).
