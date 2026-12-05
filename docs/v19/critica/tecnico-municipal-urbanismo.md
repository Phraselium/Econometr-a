# Crítica · tecnico-municipal-urbanismo
La parte IV bis trata la vivienda como un flujo que se puede multiplicar por tres de un año para otro. Desde el plan no es así: el ritmo de producción lo fijan el suelo con gestión terminada, las licencias y las dotaciones, y nada de eso aparece en el calendario.

## Hallazgos
1. [ALTA] El calendario de cierre no tiene en cuenta el tiempo que tarda el suelo en estar listo.
   - Qué dice el estudio: con producción constante y 3 veces la actual, la brecha se cierra en 2038 (parte IV bis, punto 1; output/v19/informe.md, P1; K4). Cada escenario arranca en 2026.
   - Por qué falla: solo se puede construir en el suelo finalista (urbanizado y con licencia). Según la CNMC, el proceso urbanizador y edificatorio «puede llegar a durar entre 10 o 15 años» (E/CNMC/001/25, https://www.cnmc.es/sites/default/files/6658260.pdf; nota de prensa del 29-06-2026, https://cnmc.es/prensa/estudio-suelo-vivienda-20260629). APCE y Colliers dan 14 años de media desde la clasificación (prensa, https://www.vozpopuli.com/economia/inmobiliario/los-promotores-alertan-de-un-cuello-de-botella-de-14-anos-para-el-desarrollo-del-suelo-en-espana.html; no leído en el original). Mientras tanto, la producción de los primeros años solo puede salir de los solares finalistas y de los sectores que ya están en ejecución.
   - Qué lo zanjaría: el SIU por fase de gestión (clasificado, con plan parcial, con reparcelación, urbanizado) y las licencias de obra nueva concedidas y todavía sin iniciar.
   - Propuesta: añadir escenarios con rampa (por ejemplo, la producción actual durante 3-5 años y el multiplicador después) y decir en el texto que «3 veces desde 2026» es una cota física inalcanzable, no un escenario.

2. [ALTA] El coste de reposición omite las cargas de urbanización y de cesión, que son justo las que deciden si se construye en ensanche.
   - Qué dice el estudio: coste sin suelo de 1.100-1.645 €/m², más 15 % de honorarios, licencias y tributos y 15 % de margen (K3; parte IV bis, punto 2).
   - Por qué falla: el coste de un sector nuevo incluye la urbanización interior, la parte de sistemas generales, la cesión obligatoria y gratuita del 5-15 % del aprovechamiento (hasta el 20 %) y la reserva de vivienda protegida. Tras la Ley 12/2023, esa reserva es del 40 % en suelo urbanizable y del 20 % en suelo urbano no consolidado (TRLSRU, art. 20.1.b, https://www.iberley.es/legislacion/articulo-20-tr-ley-suelo-rehabilitacion-urbana; Ley 12/2023, https://www.boe.es/eli/es/l/2023/05/24/12; cifras de mi lectura de la norma, que conviene contrastar en el texto consolidado). Todo eso recae sobre el 60 % libre. El cociente precio/coste sirve para el solar finalista y sobrevalora la viabilidad del ensanche. La CNMC estima que el suelo llega a ser hasta el 45 % del precio (nota citada).
   - Qué lo zanjaría: los estudios económico-financieros y los informes de sostenibilidad económica (TRLSRU, art. 22.4) de los planes parciales de las capitales.
   - Propuesta: separar dos cocientes, «solar finalista» y «sector por urbanizar con cargas y reserva», y comparar la vivienda protegida con su módulo, no con el valor tasado libre.

3. [ALTA] La pregunta «¿se agota el suelo?» queda sin respuesta, y la cifra de ejecución corre el riesgo de leerse al revés.
   - Qué dice el estudio: sin SIU por provincia; solo cita el potencial del Banco de España de 1.100.000 viviendas en seis áreas y el 0,39 de Barcelona (parte IV, «Suelo»).
   - Por qué falla: en el agregado, el suelo clasificado no se agota. Los suelos en desarrollo admitirían unos 6,8 millones de viviendas, un 25 % del parque (Ezquiaga, Funcas, junio de 2025, https://www.funcas.es/wp-content/uploads/2025/06/Los-suelos-vacantes-y-la-sombra-del-legado-de-la-crisis-bancaria.pdf). Pero ese suelo está mal situado: en siete grandes ciudades quedan unas 735.600 viviendas potenciales, sobre todo en Málaga y Murcia, mientras que Barcelona «apenas tiene margen» (paráfrasis del mismo documento). La cifra del 28-46 % mide lo **ejecutado** de lo previsto (Sevilla 28 %, Madrid y Málaga 35 %, Zaragoza 46,4 %), no lo que falta por ejecutar. Lo que falta es del 54 al 72 %. Procede de un informe del Banco de España citado por la prensa (El Español, 21-06-2026, https://www.elespanol.com/invertia/observatorios/vivienda/20260621/bronca-gobierno-ccaa-ayuntamientos-bloquea-construccion-millones-pisos/1003744292963_0.html; no leído en el original). El límite que de verdad aprieta en las áreas tensionadas es la gestión: sectores con varios propietarios, planes anulados, informes sectoriales de agua, costas, inundabilidad o carreteras. En algunos términos municipales, como Barcelona ciudad o los valles de Gipuzkoa, el límite sí es físico.
   - Qué lo zanjaría: la tabla municipal del SIU cruzada por código INE con la tabla P1.
   - Propuesta: un párrafo que responda en tres niveles (nacional, metropolitano y municipal) y la corrección explícita «28-46 % ejecutado».

4. [MEDIA] La cuenta solo incluye obra nueva y deja fuera la densificación, el cambio de uso y la rehabilitación.
   - Qué dice el estudio: Q son las altas libres y protegidas (K4). La afirmación «producir más solo añade viviendas vacías» supone que todo es ensanche.
   - Por qué falla: el cambio de local u oficina a vivienda, la división horizontal, el remonte y la recuperación de infravivienda no consumen suelo nuevo, solo necesitan licencia y no planeamiento, y se resuelven en meses, no en una década. El Banco de España estima que densificar los sectores en transformación hasta la densidad media consolidada daría unas 500.000 viviendas más, y hasta 1,2 millones con la de los centros (Alimarket, https://www.alimarket.es/construccion/noticia/427996/el-banco-de-espana-pide-cambiar-los-planes-urbanisticos-y-densificar-el-suelo-para-sumar-1-2-m-de-viviendas; no leído en el original).
   - Propuesta: añadir a Q un término de «otras altas», tomado de las licencias municipales de obra del MIVAU (rehabilitación y cambio de uso) y de las altas del Catastro, y un escenario de densificación.

5. [MEDIA] Las dotaciones y los servicios no tienen coste ni plazo.
   - Qué dice el estudio: el desequilibrio territorial se corregiría si «las coronas metropolitanas y el transporte» ampliaran el mercado (punto 4).
   - Por qué falla: cada sector nuevo necesita plazas escolares, atención primaria y transporte, que construye la comunidad autónoma y que el ayuntamiento mantiene a partir de la recepción de la urbanización. Una vivienda sin colegio ni conexión de transporte se queda vacía o hace que la gente se desplace, y no cubre la necesidad. Por eso el punto en que construir deja de ser la solución también depende del coste público de cada vivienda adicional en la periferia, no solo de la brecha de stock.
   - Propuesta: decir en el texto que el calendario supone dotaciones al mismo ritmo, y tomar como fuente las memorias de sostenibilidad económica de los planes.

6. [MEDIA] La capacidad de la administración local se da por inexistente cuando hay fuentes parciales.
   - Qué dice el estudio: los plazos de licencia «no tienen datos oficiales locales» (parte IV).
   - Por qué falla: hay datos parciales en los portales de transparencia municipales (por ejemplo, 82 días para las licencias de obra mayor en Vitoria según el Ayuntamiento, recogido por la prensa: https://www.gasteizhoy.com/licencias-obra-mayor-vitoria-82-dias-segun-ayuntamiento/; no leído en el original) y estimaciones privadas del sobrecoste de los retrasos (EY, 2020, https://www.ey.com/es_es/newsroom/2020/05/el-retraso-en-la-concesion-de-licencias-de-obra-nueva-tiene-un-sobrecoste-medio-para-el-comprador-de-casi-13-000-euros-por-vivienda; no leído en el original). Además, la declaración responsable no sirve para la obra nueva con carácter general: el TRLSRU (art. 11.4) exige un acto expreso para las obras de nueva planta (mi lectura, a contrastar), y el margen autonómico varía. Triplicar la producción supone triplicar los expedientes con plantillas técnicas que no se han renovado; las entidades colaboradoras urbanísticas solo resuelven en parte ese cuello de botella.
   - Propuesta: una tabla de plazos de las capitales sacada de sus portales de transparencia, rotulada C4, y una nota sobre qué permite y qué no la declaración responsable.

7. [MEDIA] El patrimonio público de suelo no aparece.
   - Qué dice el estudio: E12 sin promociones públicas por municipio (resumen ejecutivo).
   - Por qué falla: el PMS es obligatorio, se nutre de la cesión de aprovechamiento y está afectado a vivienda protegida (TRLSRU, arts. 51-52). En 2011, según la CNC, las administraciones tenían en torno al 44 % del suelo urbano sin edificar en Madrid y el 42 % en Barcelona (citado por Funcas, documento anterior; no leído en el original). Por su parte, el Banco de España señala la capacidad patrimonial de las corporaciones locales (Informe Anual 2025, resumen).
   - Propuesta: inventariar el PMS de las capitales a partir del inventario de bienes y de las cuentas generales, y a corto plazo contar el suelo público finalista como la parte de Q que no depende del promotor privado.

8. [MEDIA] La lectura «por debajo del coste, no hay escasez física» contradice la tabla del propio estudio.
   - Qué dice el estudio: en 32 de 41 provincias el valor tasado está por debajo del coste, y «la dificultad de acceso no procede de la escasez de viviendas» (punto 2).
   - Por qué falla: Almería, Toledo o Castellón tienen a la vez atraso central positivo y un precio por debajo del coste (tabla P1). Lo que se deduce es que el mercado libre no lo va a construir, no que no falten viviendas. Además, la media provincial mezcla la capital con municipios rurales llenos de vivienda vacía.
   - Propuesta: escribir «no se resolverá construyendo a precio de mercado», y pasar a la escala municipal o de área urbana funcional.

9. [BAJA] La reposición (unas 7.000-9.000 al año, a partir de las licencias de demolición: 0,02-0,04 % del parque, cifras_clave E-T7-demol-2024) implica una vida útil del parque de milenios: refleja las demoliciones, no la obsolescencia (infravivienda, edificios sin accesibilidad). Propuesta: una sensibilidad con una tasa de obsolescencia, y la rehabilitación en la parte IV.

## Lo que el estudio no ve desde mi función
- La antigüedad de los planes generales: entre el 69 y el 71 % de los municipios no lo ha revisado desde 2008 según el SIU y el MIVAU (prensa ya citada; no leído en el original). Y la nulidad judicial de planes, que según APCE afecta a unos cien municipios (cifra sectorial).
- Los informes sectoriales vinculantes (suficiencia de recursos hídricos, costas, inundabilidad, carreteras), que en muchos sectores fijan el plazo más que el ayuntamiento.
- La conservación de la urbanización ya recibida y la regla de gasto, que limitan cuántos sectores puede recibir un ayuntamiento.
- El suelo de la Sareb (vida legal hasta 2027; Funcas, citado).
- Comprobar que las altas usadas coinciden con las licencias o declaraciones de primera ocupación municipales.

## Qué está bien (máximo 5 líneas)
- Separar el criterio de cantidad del de precio, y avisar de que el valor tasado mezcla obra nueva y usada.
- No restar las viviendas liberadas por envejecimiento, declarar la proyección del INE como no reactiva a precios y rotular todo como C4.
- Reconocer que Madrid queda fuera y que eso infravalora la concentración.
- Decir explícitamente que no hay SIU en los datos, en lugar de rellenar el hueco.
