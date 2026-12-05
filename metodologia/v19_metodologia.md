<!-- Generado por `make publicacion` desde docs/v19/metodologia.md. No editar a mano: se regenera y un test lo comprueba. -->

# V19 · Metodología de la parte IV bis (revisiones V19.1 y V19.2, 2026-12-05)

Ampliación a posteriori, capa C4: contable y descriptiva, sin estimación de efectos ni pre-registro. Código: src/v19/umbral_concentracion.py (`make v19`). Salidas: output/v19/. Decisiones: docs/v19/decisiones.md (K1-K14). Crítica y síntesis: docs/v19/critica/.

## 1. Datos y sellado

| Serie | Fichero | Último año leído | Regla |
|---|---|---|---|
| Atraso, reposición y vacías movilizables | output/v5_1/T3/tablas/necesidad_*.csv | — | Publicado en v5.1 |
| Producción 2021-2025 y 2024-2025 | output/v17/d3/ | — | Publicado en V17 |
| Hogares por provincia, 2026-2041 | data/raw/v5/ine_b1_t54562_proy_hogares.csv | 2041 | Proyección oficial |
| Ocupados por provincia (EPA) | data/raw/ine_v2_epa_prov.csv | 2024 | sellado.tope("ocupados_epa", "provincia", "A") |
| Valor tasado, provincias y nación | data/raw/mivau_valor_tasado_nacional_ccaa_prov.csv | 2024 | sellado.tope("valor_tasado", "provincia", "A") |
| Valor tasado, municipios de más de 25.000 habitantes | data/raw/mivau_valor_tasado_municipios.csv | 2024 | El mismo año que las provincias; tope municipal 2025 |
| Precio del suelo urbano | data/raw/mivau_v2_suelo.csv | 2024 | Tope 2025; se usa 2024 por coherencia con el valor tasado |
| Solares por municipio | data/raw/v4/catastro_solares_municipios.csv.gz | 2026 | sellado.filtrar(..., "catastro_solares", "A") |
| Códigos de municipio | data/raw/ine_diccionario_municipios_2026.xlsx | — | Cruce del fichero municipal por código INE (regla V7) |

- Provincias selladas v6 (07, 22, 26, 30, 31, 33, 35, 38, 44 y 50): fuera de toda tabla provincial, municipal y de áreas. Madrid (28) se abrió por orden del autor (V19.2, K15): se lee con holdout.excluir_sellados_v6_salvo_abiertas y la apertura consta en docs/v19/aperturas_v6.json y docs/v2/holdout_accesos.md. Los totales nacionales incluyen todas.
- Municipios de bloques sellados de V15 y V16: fuera (sellado.mascara_v15_v16). 43 municipios de más de 25.000 habitantes salen por esta regla y 21 quedan sin código INE (nombre no casado).
- Los solares del Catastro no cubren el País Vasco ni Navarra (territorio foral).

## 2. Calendario de la brecha (P1, criterio de cantidad)

G_t = G_{t-1} + ΔH_t + R − Q_t, con t = 2026, …, 2040 y G_2026 = A.

- **A:** atraso de v5.1 (mínimo, central y máximo; incluye el déficit de 2021-2025 y la emancipación retrasada). Variante A − M (vacías movilizables en zonas con presión, central).
- **ΔH_t:** hogares a 1-1-(t+1) menos hogares a 1-1-t, de la tabla 54562 del INE. No se restan las viviendas liberadas por envejecimiento (regla v5.1).
- **R:** reposición central de v5.1 entre diez años.
- **Q_t:** producción. Constante desde 2026 (1; 1,5; 2; 2,5 y 3 veces 83.700) o en rampa: 83.700 hasta 2027 y subida lineal hasta el objetivo en 2031 (K9). Niveles absolutos de 150.000 a 300.000 al año (K10).
- **Año de cierre:** primer t con G_t ≤ 0. «Después de 2041» si no se alcanza.
- **Rejilla (K11):** ΔH × {0,8; 1; 1,2}; R × {1; 3; 5}; A ∈ {mínimo, central, máximo}; 27 combinaciones para el triple constante y en rampa. Se publica la parte de combinaciones que no cierran antes de 2041.
- **Producción necesaria:** (A + Σ ΔH + n·R) / n para cerrar a 1-1-2031, 2036 y 2041.
- **Redondeo:** las brechas a 2041 se publican en decenas de millar.

Es una identidad contable: no incluye respuesta de precios, ni de la formación de hogares, ni de la migración. Es condición necesaria, no regla de parada.

## 3. Precio frente a coste mínimo (P1, criterio de precio)

q = valor tasado / (C × 1,25 × 1,17), donde C es el coste de construcción por contrata del edificio plurifamiliar, en €/m² construido: 1.100 (bajo), 1.375 (central) o 1.645 (alto). El factor 1,25 pone el suelo en el 20 % de la suma de suelo y construcción, y 1,17 es el margen. Así definen Glaeser y Gyourko (2017, NBER 23833) el coste mínimo de producción (K8).

Bandas del original: q < 0,75, claramente por debajo; 0,75 ≤ q ≤ 1,25, no distinto del coste; q > 1,25, por encima; q > 2, muy por encima.

Supuestos y límites:

- Costes blandos (proyecto, licencias, tributos, financiación): sensibilidad de +15 % en la nota de la cifra.
- Cargas de urbanización y cesiones: no se suman. El coste mínimo es el de un solar ya urbanizado, y la urbanización y las cesiones entran en el precio del suelo. Para suelo por urbanizar habría que calcular un segundo cociente, que queda como tarea.
- El valor tasado es de vivienda libre, nueva y usada, y mezcla municipios. No es el precio de la obra nueva en el lugar donde se promueve.
- Superficie: el coste se expresa por m² construido. El valor tasado del MIVAU también se expresa por m², pero la fuente no aclara si es útil o construido, y la diferencia puede llegar al 30 %.
- La comparación es de 2024 con costes de 2025, de modo que el cociente queda algo por debajo de su valor contemporáneo.

## 4. Concentración (P2 y P3)

- Cuotas del aumento del empleo para las 3, 5 y 10 provincias no selladas con más empleo en 2014. Periodos: 2002-2007, 2014-2019 y 2019-2024.
- Disimilitud de Duncan: D = ½ Σ |a_i/A − b_i/B| entre el empleo nuevo de 2021-2024 y las altas de vivienda de 2021-2025, en 41 provincias. Sin referencia de ruido muestral.
- Contraste de Gibrat (K12): crecimiento anual del empleo, en %, sobre el log del empleo inicial. Se estima por MCO y por MCP ponderados por el empleo inicial, con errores HC3, en cinco ventanas. El error de muestreo de la EPA en el empleo inicial sesga la pendiente hacia valores negativos. No es convergencia beta, que se define sobre niveles por habitante.
- Cuota de las cinco provincias con más déficit en los hogares nuevos proyectados. El INE reparte la inmigración con cuotas fijas de 2021-2024, así que la persistencia es en parte un supuesto del método.

## 5. Suelo (P4, K13)

- **Límite físico:** solares del Catastro (unidades urbanas de tipo solar) en 2012 y 2026, en las provincias no selladas de territorio común. Un solar es una parcela, no una capacidad en viviendas.
- **Límite planificado:** cifras de documento, no recalculadas: Banco de España, Informe Anual 2025, cap. 2; Funcas (Ezquiaga, 2025). Se comparan con la necesidad acumulada a 2041 de la sección 2.
- **Límite económico:** variación del precio medio del suelo urbano (MIVAU) frente a la del valor tasado, entre las medias de 2014-2016 y 2022-2024. Si el suelo sube más, crece la parte del suelo en el precio, que es la señal de escasez económica. La estadística de suelo descansa en pocas transacciones.
- **Límites de gestión, plazo, agua e inundabilidad:** documentales (CNMC 2026; Ley de Aguas, art. 25.4; SNCZI). No se miden.

## 6. Áreas urbanas (P5, K16-K18)

- **Áreas:** grandes áreas urbanas del Atlas Digital de las Áreas Urbanas 2026 del MIVAU (data/raw/v19/areas_urbanas/; K20). Si falta el fichero, aproximación propia: núcleos = municipios con 100.000 habitantes o más en 2025; los núcleos a menos de 25 km entre sí (distancia entre centroides, fórmula del haversine) forman una sola área por enlace simple, con el nombre del núcleo más poblado; cada municipio va al área de su núcleo más cercano si está a menos de 25 km.
- **Demanda:** población a 1-1-2015 y 1-1-2025 (padrón, cifras oficiales); afiliados a la Seguridad Social en diciembre de 2015 y de 2024 por municipio de la cuenta de cotización (cota inferior, celdas de menos de cinco sin dato); hogares nuevos 2026-2040 = hogares nuevos de la provincia (INE 54562) × peso del municipio en la población provincial de 2025 (juicio experto).
- **Oferta y suelo:** unidades urbanas de uso residencial y solares del Catastro (territorio común; las áreas mayoritariamente forales quedan sin dato).
- **Capacidad neta (K21):** viviendas previstas pendientes en el suelo en desarrollo del SIU (MIVAU, datos de 26-11-2026) por hogar nuevo 2026-2040; solo áreas con el 80 % o más de su población en municipios del SIU; escenarios ×0,75 (ejecución parcial) y ×1,5 (densidad). Red Natura 2000 (MITECO, diciembre de 2024) en porcentaje de superficie municipal, media de áreas ponderada por superficie. Zonas inundables (SNCZI): porcentaje de superficie a 100 años y de flujo preferente, misma ponderación; cota inferior; no se restan del SIU.
- **Precio:** valor tasado de 2024 de los municipios de más de 25.000 habitantes, medio ponderado por población. Solo se da si esos municipios suman el 40 % o más de la población del área.
- **Respuesta de la oferta (descriptiva):** Δlog viviendas 2015-2025 / Δlog valor tasado 2015-2024. No es una elasticidad.
- **Cuotas:** sobre el territorio analizado (sin municipios excluidos). Seis mayores áreas = las seis de más población en 2025, sin contar «Fuera de las áreas urbanas».

## 7. Robustez (P6, K22-K23)

- **Escenarios migratorios:** H_s(t) = H_c(t) · P_s(t) / P_c(t), con P de los escenarios del INE 2026-2075 y, como contraste, de EUROPOP2023 (relativo a su base). Se recalculan el calendario (triple, constante y en rampa), la brecha a 2041 al ritmo actual y la producción constante que cierra en 2041. El rango publicado excluye el saldo nulo (el escalado exagera ahí la caída de hogares).
- **Precio de la vivienda reciente:** valor tasado de la vivienda libre de hasta 5 años (MIVAU, 2024) sobre el mismo coste mínimo.

## 8. Lo que no hace

No estima efectos, no evalúa nada sellado, no promueve capas y no usa lenguaje causal. Las cifras van a cifras_clave con la clase «juicio experto (calibración)» cuando dependen de supuestos, «hecho» cuando son cuentas directas de datos oficiales y «OF» cuando son cifras oficiales.
