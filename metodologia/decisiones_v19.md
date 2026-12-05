<!-- Generado por `make publicacion` desde docs/v19/decisiones.md. No editar a mano: se regenera y un test lo comprueba. -->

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
