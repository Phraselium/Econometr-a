# Crítica · geógrafo urbano y demógrafo (suelo, áreas metropolitanas y movilidad residencial)

Veredicto: el suelo no se agota a escala nacional ni en el horizonte del estudio. En algunos núcleos centrales sí se agota, pero que se vea o no depende del ámbito con que se mida. El límite que aprieta es el de los plazos y la ejecución del planeamiento, junto con el económico. Las partes IV y IV bis no lo separan, aunque el repositorio tiene datos para hacerlo.

## Hallazgos

1. [ALTA] La pregunta «¿se agota el suelo?» queda sin respuesta, y la parte IV deja entender que sí.
   - Qué dice el estudio. Parte IV, «Suelo»: en Barcelona el potencial equivale a 0,39 de la necesidad a diez años, y «el suelo previsto equivale a menos de la necesidad». Del resto dice que «no se puede saber».
   - Por qué falla. Mezcla tres límites distintos:
     - Físico. Las parcelas urbanas ocupan en torno al 2 % del territorio (Catastro 2017, sin País Vasco ni Navarra; MITECO, *Perfil Ambiental de España 2017*, https://www.miteco.gob.es/es/calidad-y-evaluacion-ambiental/publicaciones/02_05_suelo_pae2017_tcm30-498085.pdf).
     - Jurídico y planificado. El suelo en transformación del SIU 2023 admite unos 6,8 millones de viviendas, un 25 % del parque (Ezquiaga, I., *Investigaciones de Funcas*, junio de 2025, https://www.funcas.es/wp-content/uploads/2025/06/Los-suelos-vacantes-y-la-sombra-del-legado-de-la-crisis-bancaria.pdf). El Banco de España cita unos 7 millones (Informe Anual 2025, cap. 2; no leído en el original; https://www.elespanol.com/invertia/observatorios/vivienda/20260621/bronca-gobierno-ccaa-ayuntamientos-bloquea-construccion-millones-pisos/1003744292963_0.html).
     - Económico. Es el precio del suelo frente al coste de construir.
   - Lo que dicen los números del propio estudio. Para cerrar la brecha en 2041 hacen falta 224.477 viviendas al año durante 15 años, unos 3,4 millones (cálculo propio). El suelo planificado es el doble. A escala nacional no hay agotamiento en el horizonte.
   - Propuesta. Añadir a la parte IV bis un párrafo «¿Se agota el suelo?» con los tres límites:
     - Físico: no.
     - Jurídico: sí en algunos núcleos centrales, y depende de la densidad del plan.
     - Económico: es el que aprieta en la mayoría de las provincias, según el criterio de precio del propio estudio.

2. [ALTA] El cociente de Barcelona (0,39) compara ámbitos distintos y omite el suelo consolidado.
   - Qué dice el estudio. src/v17/d3_cuantitativo.py divide el potencial del «área» (120.000) por la necesidad de toda la provincia, unas 308.000 deducidas del cociente.
   - Por qué puede engañar.
     - El SIU solo cuenta el suelo en transformación y excluye el urbano consolidado (Ezquiaga, 2025). Para la ciudad de Barcelona da 81 viviendas.
     - El Pla Director Urbanístic Metropolità, aprobado inicialmente el 10-02-2026, prevé unas 220.000 viviendas principales hasta 2050 (de 167.000 a 262.000) en 36 municipios. El 73 % sale de regenerar y densificar, sin crecer en extensión (Ara, https://es.ara.cat/economia/inmobiliario/luz-verde-metropolis-futuro-220-000-pisos-espacios-mixtos-equilibrar-territorio_1_5644044.html; prensa, no leído en el original).
   - Qué lo zanjaría. Necesidad y capacidad medidas en el mismo ámbito (el área urbana), sumando el suelo consolidado.
   - Propuesta.
     - Retirar la frase «el suelo previsto equivale a menos de la necesidad», o rotularla «solo suelo en transformación; ámbitos no comparables».
     - Citar el PDUM como segunda fuente.

3. [ALTA] La densidad es una decisión del planeamiento, no una constante.
   - Qué dice el estudio. Parte IV: «1.100.000 viviendas» en seis áreas, como cifra fija.
   - Por qué falla. Según la prensa que resume el mismo capítulo del Banco de España:
     - Con la densidad media de las áreas consolidadas se añadirían unas 500.000 viviendas.
     - Con la de los centros, hasta 1,2 millones (Alimarket, https://www.alimarket.es/construccion/noticia/427996/el-banco-de-espana-pide-cambiar-los-planes-urbanisticos-y-densificar-el-suelo-para-sumar-1-2-m-de-viviendas; no leído en el original).
     - Así, el «límite» va de 1,1 a unos 2,3 millones.
   - Propuesta. Dar el potencial como rango por densidad y rotularlo como límite jurídico, modificable.

4. [ALTA] El suelo llega tarde: el calendario supone que la producción sube al instante.
   - Qué dice el estudio. Parte IV bis: producir 2,5 o 3 veces lo actual de forma constante desde 2026.
   - Por qué falla.
     - Transformar suelo lleva entre 10 y 15 años, a veces más de 20, con «frecuentes nulidades» de planes (CNMC, E/CNMC/001/25, 29-06-2026, https://cnmc.es/prensa/estudio-suelo-vivienda-20260629 y https://www.cnmc.es/sites/default/files/6658260.pdf).
     - La ejecución del planeamiento es baja: 28 % en Sevilla, 35 % en Madrid y Málaga, 46,4 % en Zaragoza.
     - El 71 % de los municipios no ha modificado su plan general desde 2008. Estas dos cifras proceden de la prensa que resume al Banco de España (El Español, enlace del hallazgo 1).
   - Qué lo zanjaría. La capacidad del SIU por fase de gestión, más los solares.
   - Propuesta. Usar una rampa de producción que respete esos plazos, y decir que los cierres de 2032-2036 exigen suelo ya urbanizado.

5. [ALTA] El repositorio ya tiene datos de suelo que la parte IV da por inexistentes.
   - Qué dice el estudio. Parte IV: «No hay Sistema de Información Urbana por provincia en los datos locales».
   - Lo que hay en el repositorio (docs/v16/fuentes/oferta_suelo.md):
     - data/raw/v4/catastro_solares_municipios.csv.gz: solares por municipio desde 2012, es decir, suelo finalista vacante.
     - data/raw/mivau_v2_suelo.csv: precio del suelo urbano por provincia y en municipios de más de 50.000 habitantes, de 2004 a 2026T2.
   - Con ellos se mide el límite económico directamente: el valor residual (precio de la vivienda menos coste) frente al precio del suelo. La CNMC sitúa el suelo en hasta el 45 % del precio.
   - Propuesta.
     - Añadir, como C4, solares por cada mil hogares proyectados y la comparación entre valor residual y precio del suelo en las provincias no selladas.
     - Pedir al autor una descarga manual del SIU (catálogo e05233601 de datos.gob.es, hoy en 403).

6. [MEDIA] La provincia no es el ámbito de las coronas metropolitanas.
   - Qué dice el estudio. Parte IV bis: Toledo (0,60) y Guadalajara (0,84) quedan bajo el coste o en la franja, y la lectura es que allí el precio no señala escasez física.
   - Por qué puede engañar.
     - Gran parte de su demanda viene de Madrid, que está sellada. Lo mismo ocurre en Tarragona y Girona respecto a Barcelona.
     - En la ECEPOV 2021, el 34,5 % de quienes trabajan o estudian lo hace en otro municipio de su provincia, frente al 29,9 % en 2011 (INE, https://www.ine.es/prensa/ecepov_2021.pdf).
     - El 60 % del crecimiento de población de 2014-2022 se concentró en las periferias (Banco de España, DO 2432, anexo F).
   - Propuesta.
     - Agregar por áreas funcionales (INE Urban Audit; Atlas de Áreas Urbanas del MIVAU).
     - Corregir «el transporte a coronas no tiene datos oficiales locales»: existen datos de movilidad por telefonía del Ministerio de Transportes y la estadística experimental del INE (https://ine.es/experimental/movilidad/exp_em1_proyecto.pdf).
     - Marcar como «lectura no fiable» las provincias de corona de un polo sellado.

7. [MEDIA] La caída de la formación de hogares es un supuesto migratorio.
   - Qué dice el estudio. Parte IV bis: 1.024.156 hogares nuevos en 2026-2030 y 463.511 en 2036-2040.
   - Por qué puede engañar.
     - La proyección del INE tiene un solo escenario: saldo migratorio de unas 615.400 personas en 2026 que baja a unas 282.700 en 2041 (docs/v17/referencias/ine_demografia.md; https://www.ine.es/dyngs/Prensa/PROP20262076.htm).
     - El reparto provincial prolonga los flujos internos recientes, que dependieron de dónde había vivienda. La proyección hereda así la escasez pasada: menos hogares en los núcleos y más en las coronas.
   - Propuesta.
     - Repetir el calendario con el saldo de 2024 (626.268) constante.
     - Escribir «según el supuesto migratorio del INE» junto a cada fecha de cierre.

8. [MEDIA] Las vacías: no basta con la cifra, importa dónde están.
   - Datos. El Censo de 2021 cuenta 3,8 millones de vacías (14 % del parque). El 45 % está en municipios de menos de 10.000 habitantes, donde vive el 20 % de la población (INE, https://ine.es/prensa/censo_2021_jun.pdf; desglose citado por Vozpópuli, https://www.vozpopuli.com/economia/macroeconomia/espana-tiene-3-8-millones-viviendas-vacias-solo-10-grandes-ciudades.html).
   - Además, el Censo mide la vacía por consumo eléctrico bajo, lo que no equivale a disponibilidad.
   - Propuesta. Una línea con ese reparto en la variante de vacías de la parte IV bis.

9. [BAJA] Faltan límites que no son urbanísticos.
   - Agua, inundabilidad (después de la DANA de 2024) y costas restringen el suelo en las provincias con más hogares proyectados (Valencia, Alicante, Murcia y Málaga).
   - Propuesta. Mencionarlos en «Límites», sin cifra.

## Lo que el estudio no ve desde mi función

- El mercado de vivienda es el área de desplazamiento diario, no la provincia.
- «¿Cuándo se agota el suelo?» se responde por gran área urbana, en años de suelo: capacidad planeada y consolidada dividida por los hogares proyectados de esa área.
- En los polos maduros, la reserva principal es el suelo consolidado: solares, cambios de uso, regeneración y alturas.
- Desplazarse a las coronas tiene costes: tiempo y coche (63 % en vehículo privado, ECEPOV 2021).
- La tenencia también limita: Sareb tiene suelo y activos para unas 204.000 viviendas (Ezquiaga, 2025).

## Qué está bien (máximo 5 líneas)

- Rotula la cifra del Banco de España como «de documento» y avisa de que área y provincia no son comparables.
- Aplica el criterio de precio por municipio, no solo por provincia.
- No resta las viviendas liberadas por envejecimiento (regla de v5.1).
- Declara que la proyección del INE no reacciona a los precios y que Madrid queda fuera.
