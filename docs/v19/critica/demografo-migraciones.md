# Crítica · demógrafo (proyecciones de población y hogares, migraciones)

Veredicto: la cuenta de la parte IV bis es correcta como aritmética, pero su resultado central (fecha en que construir deja de ser la respuesta y persistencia de la concentración) depende casi por completo de un supuesto migratorio y de un reparto provincial fijo del INE, y el texto lo trata como un dato.

## Hallazgos

1. [ALTA] La caída de 1,02 a 0,46 millones de hogares nuevos es, sobre todo, el supuesto migratorio del INE.
   - Qué dice el estudio: parte IV bis, punto 1, y output/v19/informe.md: «la formación de hogares se reduce a menos de la mitad en diez años»; de ahí el calendario de cierre (triple de producción: 2038).
   - Por qué puede engañar: en data/raw/v5 la población proyectada (tabla 36726) crece 2.192.347 personas entre el 1-1-2026 y el 1-1-2031 y solo 757.308 entre 2036 y 2041. Con el tamaño medio de la tabla 54562 (2,49 a 2,43), el efecto del tamaño del hogar es casi constante (unos 144.000 y 154.000 hogares por quinquenio, cuenta propia aproximada: ΔH − ΔP/tamaño), de modo que la caída de unos 560.000 hogares nuevos se explica casi entera por el menor crecimiento de la población. La nota del INE sobre la Proyección de Población 2026-2076 (17-06-2026; https://www.ine.es/dyngs/Prensa/en/PROP20262076.htm) atribuye ese crecimiento «exclusivamente» a la migración exterior: saldo acumulado de unos 2,7 millones en los cinco primeros años y 6,3 millones hasta 2040, con saldo vegetativo negativo todo el periodo. Repartiendo los 3,6 millones de 2031-2040 de forma decreciente, en torno a dos tercios del frenazo de la población entre 2026-2030 y 2036-2040 corresponde al menor saldo migratorio supuesto y un tercio al saldo vegetativo, que empeora (cuenta propia, orden de magnitud, no cifra del INE). Según la metodología (https://ine.es/metodologia/t20/meto_propob_2026_2076.pdf; leída en parte), la inmigración converge linealmente hasta la media de una encuesta a expertos para 2040.
   - Qué lo zanjaría: los flujos anuales del escenario central y los escenarios del INE para la población (la nota da de 42,7 a 64,0 millones a 50 años y 31,7 sin migración).
   - Propuesta: decir en la parte IV bis que la fecha de cierre es condicional al saldo migratorio supuesto, y añadir una tabla de sensibilidad: hogares 2026-2041 con saldo constante al nivel de 2026, con el central del INE y con saldo bajo (variantes de población del INE o de Eurostat), convertidos a hogares con el tamaño medio de la tabla 54562. Con saldo sostenido la fecha de cierre se aleja; con saldo nulo, la formación de hogares se acerca a cero a finales de los treinta.

2. [ALTA] La persistencia de la concentración proyectada es en buena parte un supuesto del método, no un hallazgo.
   - Qué dice el estudio: parte IV bis, punto 4: el INE «proyecta que seguirán concentrando el 52,1 % en 2026-2030 y el 50,3 % en 2036-2040»; «la concentración de la demanda no se corrige en la proyección».
   - Por qué falla: según la metodología citada, los flujos de inmigración se reparten por provincia con las medias de 2021-2024 (Estadística de Migraciones y Cambios de Residencia) y ese reparto se mantiene constante. Si el reparto de llegadas es fijo, la cuota de las provincias receptoras no puede corregirse salvo por su saldo vegetativo. La proyección no contiene información independiente sobre si la concentración termina.
   - Qué lo zanjaría: leer el capítulo de migración interior y la sección de escenarios de la metodología (no accesibles desde el entorno) y comprobar cómo se proyectan las migraciones entre provincias.
   - Propuesta: sustituir «el INE proyecta que la demanda seguirá igual de concentrada» por «la proyección del INE mantiene por construcción el reparto provincial de las llegadas de 2021-2024; no informa sobre si la concentración remite». «No termina por sí solo» puede apoyarse en la EPA, no en la proyección.

3. [ALTA] La proyección es endógena al precio en su base, en dos direcciones, y el texto solo dice que «no reacciona a los precios».
   - Qué dice el estudio: parte IV bis, punto 1 y límites.
   - Por qué falla o falta: (a) las tasas de jefatura y el tamaño de partida salen de la Encuesta Continua de Población reciente, que ya refleja emancipación tardía (30,2 años, CA-EU-emancipacion-nivel) y hogares compartidos; la descomposición de la parte II da −11.510 hogares por jefatura en 2021-2026 pese al envejecimiento. Prolongar esas tasas proyecta la formación restringida, no la latente. (b) La migración responde al empleo y al coste de la vivienda en destino (Hsieh y Moretti, Ganong y Shoag, citados en el estudio): más producción en los polos atraería más hogares que los proyectados. Ambas cosas empujan la necesidad al alza.
   - Propuesta: el «atraso por emancipación retrasada» de v5.1 cubre (a) solo para la cohorte actual; declarar que la senda futura también está restringida y añadir una variante con tasas de jefatura por edad de un año sin tensión de precios (Censo 2011, por ejemplo) aplicadas a la población del INE.

4. [MEDIA] Los hogares nuevos serán unipersonales y de mayores; la unidad «hogar» oculta el tipo de vivienda que hace falta.
   - Qué dice el estudio: trata los hogares nuevos como homogéneos.
   - Por qué importa: en la tabla 54562 (Total Nacional), los hogares de una persona son el 43,7 % del aumento de 2026-2030 (448.033 de 1.024.156) y el 63,1 % del de 2036-2040 (292.630 de 463.511); los de una y dos personas suman más del 100 % del aumento en 2036-2040, porque los de cuatro y más disminuyen en ese periodo. Muchos son mayores que siguen en su vivienda tras enviudar: más hogares sin entrada al mercado.
   - Propuesta: separar el aumento por tamaño y por edad de la persona de referencia y estimar qué parte requiere entrada al mercado (menores de 40 y llegadas) y qué parte es el mismo parque con menos ocupantes. Lo segundo es infrautilización y no se resuelve construyendo.

5. [MEDIA] Las viviendas liberadas por envejecimiento: la regla es correcta en el total, pero oculta un desajuste de lugar.
   - Qué dice el estudio: regla v5.1 (no restarlas) y B1-H8 (1,42 millones liberadas en diez años, rango 0,80 a 2,17).
   - Por qué puede engañar: el saldo neto ya descuenta las disoluciones, y la regla es correcta. Pero una disolución en un municipio que pierde población no cubre una formación en una corona metropolitana: el neto nacional y el provincial dan por compensadas viviendas de mercados distintos.
   - Propuesta: calcular formaciones brutas y disoluciones brutas por tamaño de municipio o área funcional (al menos rural, intermedio y urbano) y presentar la necesidad como formaciones brutas en zonas tensionadas menos las disoluciones en esas mismas zonas.

6. [MEDIA] La regularización extraordinaria de 2026 no cambia la población proyectada, pero sí puede cambiar la formación de hogares.
   - Qué dice el estudio: nada.
   - Por qué importa: según Euronews (29-06-2026; https://es.euronews.com/2026/06/29/la-regularizacion-de-migrantes-supera-el-millon-de-solicitudes-segun-fuentes-del-gobierno; resumen, no leído en el original de El País), las solicitudes superaron 1,2 millones frente a una previsión de 500.000 a 700.000; se exigía residencia previa en España. Ya residían, y muchas figuraban en el padrón: están en la base de la ECP de 2026. Pero un permiso de trabajo y residencia facilita firmar un alquiler y separar hogares compartidos o subarriendos de habitaciones: más jefatura entre los que ya están. La proyección del INE, con tasas fijas de 2021-2024, no lo recoge.
   - Propuesta: mencionar la regularización como riesgo al alza para los hogares de 2026-2030 (C4). Seguir en la ECP de 2027-2028 la tasa de jefatura de los nacidos en el extranjero de 25 a 44 años.

7. [MEDIA] Un solo escenario institucional; faltan contrastes de otros organismos.
   - Qué dice el estudio: anexo F, solo con la proyección del INE como fuente demográfica.
   - Por qué falla: Eurostat publica proyecciones con variantes de migración alta y baja (EUROPOP; metodología en https://ec.europa.eu/eurostat/statistics-explained/index.php/Population_projections_in_the_EU_-_methodology, no leído en el original). La AIReF usa escenarios demográficos propios en sus opiniones de sostenibilidad, comparados con los del INE en un documento del MITECO (https://www.miteco.gob.es/es/reto-demografico/temas/documentos-interes/proyeccionesdemograficas_ine_airef_tcm30-517794.pdf, no leído). La Oficina de Prospectiva publicó «España ante el reto migratorio: dos futuros posibles» (2026; https://futuros.gob.es/sites/default/files/2026-03/España_ante_el_reto_migratorio_dos_futuros_posibles.pdf, no leído).
   - Propuesta: incorporar al anexo F, en el nivel A y B, al menos EUROPOP con sus variantes migratorias y el escenario de la AIReF, y mostrar en la tabla del punto 1 el rango que resulta de ellos.

## Lo que el estudio no ve desde mi función
- El ciclo migratorio: el supuesto lineal hasta 2040 no tiene ciclo, y en las crisis de 2009-2013 el saldo exterior se volvió negativo.
- La demanda que no forma hogar residente (segundas residencias, no empadronados, temporeros) compite por el mismo parque sin figurar en la tabla 54562.
- Los establecimientos colectivos (residencias, alojamiento de estudiantes), fuera de la proyección de hogares, y la jefatura baja de los recién llegados, que forman hogar después: convertir personas en hogares con el tamaño medio simplifica.
- ¿Se agota el suelo? En el total nacional, la demografía no lo sugiere: pasado 2041 ganan peso las disoluciones. El límite es local, donde la proyección concentra las llegadas.

## Qué está bien
- La regla de no restar las viviendas liberadas es demográficamente correcta para el saldo neto, y el estudio la aplica y la comprueba.
- La descomposición de 2021-2026 por población, edad y jefatura es adecuada y no atribuye más presión a un origen que a otro.
- El texto ya advierte de que la proyección no reacciona a precios y de que la parte IV bis es C4 y no una predicción.
- Las cifras del INE citadas (1.024.156 y 463.511) cuadran con data/raw/v5.
