# Crítica · sociologo-estratos
El estudio mide bien el agregado (hogares formados frente a viviendas terminadas, provincia media), pero no ve a quien no forma hogar, vive en infravivienda o no tiene vivienda, y sus lecturas de la parte IV bis sobre «cuándo deja de ser construir la solución» no dicen para quién.

## Hallazgos
1. [ALTA] La necesidad latente depende de una norma no declarada en el texto y omite el hacinamiento.
   - Estudio: el «atraso» de la parte IV bis (K4) es déficit + «emancipación retrasada» (A2, v5.1). A2 toma la convivencia con los padres de España en 2008 como referencia, supone de 1,5 a 2 personas por hogar joven y lo reparte por provincias según la población de 20-34 años (src/v4/m1_run.py; output/v4/M1/tablas/M1_latente_escenarios_nacional.csv). A3 (varios núcleos), A4 (hacinamiento e infravivienda) y A5 (pisos y habitaciones compartidas) figuran «sin dato» (output/v5/B1/tablas/B1_atraso_solapamientos.csv).
   - Riesgos: 2008 es un año de auge, y elegirlo como referencia es una norma; el reparto provincial no usa datos provinciales de emancipación. Además, la proyección del INE prolonga las tasas de jefatura recientes: la caída a 463.511 hogares en 2036-2040 incorpora en parte la emancipación que hoy no se produce. Leer esa caída como alivio de la demanda es circular.
   - Lo zanjaría: emancipación provincial (EPA o ECV) y la tabulación censal S7.
   - Propuesta: en la parte IV bis, decir que el atraso es una cota inferior que excluye A3-A5, nombrar la referencia de 2008 y añadir una variante con otra referencia (media de la UE o 2000).

2. [ALTA] «Precio por debajo del coste» no permite concluir que no haya escasez.
   - Estudio: parte IV bis, punto 2. Donde el valor tasado no llega al coste, «la dificultad de acceso no procede de la escasez de viviendas». Almería y Huelva figuran «por debajo del coste con cualquier supuesto» (output/v19/informe.md).
   - Riesgos: el valor tasado mide la compraventa, no el alquiler, y es una media provincial. En esas dos provincias hay asentamientos de infravivienda de trabajadores agrícolas. Andalucía Acoge atendió a más de 4.500 personas migrantes en asentamientos de Huelva y Almería («Informe Asentamientos 2023-2024», noticia de agencia del 10-11-2024: https://www.infobae.com/espana/agencias/2024/11/10/andalucia-acoge-atiende-a-mas-de-4500-migrantes-en-asentamientos-de-huelva-y-almeria/; no leído en el original; informe: https://acoge.org/wp-content/uploads/2025/01/Informe-Asentamientos-2023-2024-WEB_3Mb.pdf).
   - Lo zanjaría: SERPAVI municipal frente al coste, contratos por 1.000 hogares y censos de asentamientos.
   - Propuesta: escribir «el precio medio de compra no señala escasez» en lugar de «no procede de la escasez»,, con nota sobre mercados finos y asentamientos.

3. [ALTA] El texto no dice quién ocupa la vivienda nueva.
   - Estudio: el criterio de cantidad (brecha cerrada) y la elasticidad de Mense (−0,50 % del alquiler medio) tratan la vivienda como un bien homogéneo. La única cifra distributiva es la sobrecarga del 27 % entre los inquilinos a precio de mercado (parte I).
   - Riesgos: según el propio estudio, la obra a precio de mercado solo es rentable en Barcelona, Málaga, el País Vasco y 100 municipios caros. A los hogares de renta baja llegaría de forma indirecta (filtrado), con años de retraso y en una magnitud que el estudio no mide. FOESSA cifra en un 43,1 % de la renta el esfuerzo en alquiler del quintil más bajo (Fundación FOESSA y Cáritas, «IX Informe sobre exclusión y desarrollo social en España. Resumen», 2025, https://www.caritas.es/main-files/uploads/2025/10/IX-Informe-FOESSA-resumen.pdf; leído el resumen).
   - Lo zanjaría: los microdatos de la ECV con la sobrecarga por quintil, régimen de tenencia, edad y país de nacimiento, y las magnitudes de la literatura sobre filtrado (p. ej., Mast, 2023, JUE Insight; NO VERIFICADA).
   - Propuesta: añadir a la parte IV bis un tercer criterio, el de acceso por quintil, y declarar que el «cierre» de la brecha no es un cierre para cada estrato.

4. [MEDIA] El sinhogarismo y la infravivienda quedan fuera del recuento.
   - Estudio: los hogares se cuentan en viviendas familiares (Encuesta Continua de Población, ECP), y el documento final no menciona a las personas sin hogar.
   - Lo omitido: 28.552 personas sin hogar fueron atendidas en centros en 2022, un 49,9 % extranjeras y un 24,5 % más que en 2012 (INE, «Encuesta a las personas sin hogar. Año 2022», 19-10-2022, https://www.ine.es/prensa/epsh_2022.pdf). Es un mínimo.
   - Propuesta: incluirlo en la parte IX como población que el estudio no mide, sin sumarlo a la necesidad (se solaparía con A2-A5).

5. [MEDIA] La reposición de 6.941 viviendas al año supone una vida útil irrealista.
   - Estudio: K4, «reposición central de v5.1».
   - Riesgo: sobre un parque del orden de 26 millones de viviendas (Censo 2021), equivale a reponer un 0,03 % al año. Recoge bajas observadas, no la sustitución de la infravivienda. Una reposición mayor retrasaría todos los años de cierre de la tabla.
   - Propuesta: añadir una sensibilidad con una tasa de reposición del 0,1-0,2 % y decirlo en la lectura.

6. [MEDIA] El desplazamiento al trabajo no entra en el modelo.
   - Estudio: K4 no traslada viviendas entre provincias. La parte III da un saldo de −199.029 personas de las capitales hacia el resto de su provincia. La parte IV bis confía la corrección a «coronas metropolitanas y transporte».
   - Riesgos: el coste trasladado a la corona (tiempo, dinero) no aparece en ninguna cifra. Madrid, la mayor área de desplazamientos, está sellada (K2).
   - Lo zanjaría: los flujos de residencia a trabajo del Censo 2021 por municipio y la movilidad del MITMA con datos de telefonía.
   - Propuesta: describir el tiempo de desplazamiento por municipio, o al menos declarar el traslado a la corona como coste no medido.

7. [MEDIA] El supuesto de que los hogares inmigrantes se forman «como el resto» oculta el hacinamiento.
   - Estudio: en la parte II, la cota de 724.785 a 858.274 hogares supone una jefatura igual a la del resto. La tenencia en alquiler es del 36,8 % entre los nacidos fuera y del 11,5 % entre los nacidos en España (Censo 2021).
   - Riesgo: si quien llega comparte vivienda o habitación (A5, sin dato), se forman menos hogares por persona. La cota sobrestima los hogares e infravalora el hacinamiento de este grupo.
   - Propuesta: usar la tasa de hacinamiento de Eurostat por nacionalidad (ilc_lvho05c, no consultada) como sensibilidad de la jefatura.

8. [MEDIA] Los efectos patrimoniales de la subida y de una bajada no se consideran.
   - Estudio: el 75 % de los hogares viven en propiedad (parte I), pero el estudio trata la subida solo como un problema de acceso.
   - Riesgo: la subida transfiere riqueza a propietarios mayores y pequeños arrendadores, y una bajada la reduciría; no hay reparto por edad ni tenencia.
   - Propuesta: describir la riqueza inmobiliaria por edad y por renta con la Encuesta Financiera de las Familias (Banco de España), como C1 o C4.

9. [BAJA] Que se agote el suelo tiene un reparto.
   - Si el suelo previsto en los polos se acaba (Barcelona: 0,39 de la necesidad a diez años, parte IV), el precio raciona por renta. El resultado es expulsión a la corona y segregación. El estudio no tiene indicador de segregación por sección censal.
   - Propuesta: un índice de disimilitud por renta entre secciones censales (Atlas de Distribución de Renta del INE), de capa C4.

## Preguntas de cada estrato al estudio
- **Joven que no puede emanciparse.** «Si el INE proyecta que sigo en casa, ¿salgo de la demanda futura?» La tasa de emancipación de 16-29 años fue del 14,5 % en 2025 (Consejo de la Juventud de España, Observatorio de Emancipación; cifra vista en Euronews, 22-05-2026, https://es.euronews.com/2026/05/22/el-alquiler-consume-el-987-del-salario-juvenil-en-pisos-individuales-y-mas-del-33-en-compa; no leído en el original).
- **Inquilino de renta baja en una gran ciudad.** «Si la brecha se cierra en 2038, ¿cuándo baja mi esfuerzo?»
- **Pequeño propietario que alquila un piso.** «¿Qué parte de mi renta depende del alquiler?»
- **Familia inmigrante recién llegada.** «Si comparto piso con otra familia, ¿cuento como hogar?»
- **Persona mayor propietaria.** «Mi piso vale más pero no tiene ascensor: ¿cuenta su adaptación?»
- **Residente de la España rural despoblada.** «Según el precio sobran viviendas, pero no hay alquiler: ¿no tengo problema?»
- **Trabajador que se desplaza desde la corona.** «¿Dónde están mis horas de viaje?»

## Lo que el estudio no ve desde mi función
Quien vive fuera de una vivienda familiar, los hogares no formados, el hacinamiento, la calidad y la accesibilidad de la vivienda, las diferencias por quintil, edad, sexo y origen, los barrios y el tiempo de desplazamiento. El informe monográfico del Defensor del Pueblo «La efectividad del derecho a una vivienda digna y adecuada. Un problema social crítico» (3-11-2026, https://www.defensordelpueblo.es/noticias/informe-vivienda/; leída solo la nota) prioriza a grupos (monoparentales, víctimas de violencia de género, jóvenes, discapacidad, mayores) que el estudio no desagrega.

## Qué está bien
- Declara que todo es C4 y que el calendario es una cuenta y no una predicción. Además, no resta las viviendas liberadas por envejecimiento.
- Separa la cantidad del precio y reconoce que construir a precio de mercado no resuelve el acceso en todas partes.
- Declara que la exclusión de Madrid infravalora la concentración.
- Separa el recuento de población del efecto de la inmigración sobre el precio.
