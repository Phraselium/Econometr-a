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
