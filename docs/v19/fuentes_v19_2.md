# V19.2 · Fuentes descargadas en el PC del autor (suelo y demanda por áreas urbanas)

Fecha de descarga: 2026-12-05. Descarga hecha en el PC del autor porque el proxy del entorno en la nube bloquea
mivau.gob.es, ine.es, ec.europa.eu, miteco.gob.es, datos.gob.es y crossref.org. Solo fuentes oficiales, sin
registro y sin saltarse condiciones de uso ni protecciones frente a accesos automáticos.

- Ficheros: `data/raw/v19/<familia>/`. Manifiesto con URL exacta, edición, fecha, licencia y sha256 de cada
  fichero: `data/raw/v19/_manifest.csv`. Scripts de descarga y cálculo: `data/raw/v19/_scripts/`
  (`_comun.py` registra cada fichero en el manifiesto).
- Originales de más de 50 MB (o capas SIG intermedias): en `data/raw/v19/<familia>/_originales/`, ignorados por git;
  su sha256 está en el manifiesto y en `data/CHECKSUMS.sha256`. Se reconstruyen con los scripts.
- Capa de todo lo de V19.2: dato descargado o derivado mecánicamente, sin estimación (sirve a análisis C1/C4 de V19).

Entorno de ejecución: Python 3.12 en un entorno virtual temporal con pandas 3.1.2, geopandas 1.2.1, pyogrio,
shapely 2, openpyxl, xlrd, requests y truststore (www.ine.es no sirve la cadena de certificados intermedia completa
y se usa el almacén de certificados del sistema). No se ejecutó `make`.

## a. areas_urbanas — HECHO

| Fichero | Fuente y edición | Contenido |
|---|---|---|
| `listado_municipios_categoria_urbana_2026.xlsx` | MIVAU, Atlas Digital de las Áreas Urbanas de España, edición 2026 (padrón 1-1-2025). https://atlasau.mitma.gob.es/documentos/listado_municipios_categoria_urbana_2026.xlsx (enlazado desde https://atlasau.mivau.gob.es) | 8.132 municipios: código INE, código urbano (0 no urbano; 1 Gran Área Urbana; 2 urbano de 20.000-50.000 hab. fuera de GAU; 3 urbano de 5.000-20.000 hab. fuera de GAU), código de GAU e interacción funcional (AUF) |
| `listado_2026.xlsx` | ídem, `listado_2026.xlsx` | Municipios de las Grandes Áreas Urbanas con superficie y población 2025 |
| `Metodologia_delimitacion_AU_2026.pdf`, `variables_estadisticas_AU_2026.xlsx` | ídem | Metodología (7 p.) y contenidos estadísticos del Atlas |
| `EU-27-LAU-2025-NUTS-2024.xlsx` | Eurostat, tabla LAU 2025 - NUTS 2024 (https://ec.europa.eu/eurostat/web/nuts/local-administrative-units) | Todas las LAU de la UE con DEGURBA, CITY ID y FUA ID (hoja ES: 8.132 LAU, periodo 2024) |
| `FUA-LAU-2021.xlsx` | Eurostat, FUA - LAU 2021 validada | Composición de las FUA EU-OCDE |
| `areas_urbanas_municipio_2026.csv` (derivado) | de los dos listados del MIVAU | codigo_ine, municipio, codigo_provincia, codigo_urbano, tipo, codigo_gau, nombre_gau, interaccion_funcional. 87 GAU con 759 municipios; 131 municipios de categoría 2 y 247 de categoría 3; 6.995 no urbanos. Todos los municipios de GAU reciben nombre de su área |
| `lau_fua_ES.csv` (derivado) | de las dos tablas de Eurostat | codigo_ine → nuts3, población, superficie, DEGURBA, ciudad y FUA de la tabla LAU 2025 (68 FUA, 1.996 LAU) y FUA de la tabla FUA-LAU 2021 (81 FUA, 1.262 LAU) |

Advertencias:
- «AUDES» es el nombre de un proyecto académico de la UCLM (Áreas Urbanas de España); la delimitación oficial es la
  del Atlas del MIVAU, que es la que se descarga.
- La edición 2026 del Atlas ya no delimita «pequeñas áreas urbanas» como conjuntos de municipios: clasifica los
  municipios urbanos que no están en una GAU en las categorías 2 y 3. El campo `tipo` recoge esa clasificación.
- Las FUA de la tabla LAU 2025 y las de la tabla FUA-LAU 2021 no coinciden (68 frente a 81 FUA; 776 LAU solo en
  2025 y 42 solo en 2021). Se guardan ambas; cualquier uso debe declarar cuál emplea.

## b. siu — HECHO

| Fichero | Fuente y edición | Contenido |
|---|---|---|
| `SIU_datos_alfanumericos_excel_20261126.zip` | MIVAU, Sistema de Información Urbana, datos alfanuméricos en Excel (fichero fechado 26-11-2026), https://www.mivau.gob.es/urbanismo-y-suelo/sistema-de-informacion-urbana | 25 tablas: áreas de desarrollo, clases de suelo, planeamiento y sectores, por municipio, provincia, CCAA, área urbana y total nacional, con sus metadatos |
| `_originales/SECTORES_20261019.zip`, `RECINTOS_20261019.zip`, `CLASES_SUELO_20261019.zip` (no versionados) | MIVAU, SIU, datos gráficos (19-10-2026) | Shapefiles (45, 48 y 303 MB). No hacen falta para los agregados municipales |
| `siu_municipio.csv` (derivado) | `areas_desarrollo_mun.xlsx` + `clases_suelo_mun.xlsx` | Por municipio (código INE): superficie de las áreas de suelo de desarrollo (m2s), % que no ha iniciado la urbanización y % urbanizado o en edificación (fase), viviendas previstas y pendientes de materializar, densidad, edificabilidad residencial, de actividades e industrial (total y pendiente) y % del término en cada clase de suelo. Nombres de columna del SIU; significado en `siu_diccionario.csv` |
| `siu_sectores_clase_municipio.csv` (derivado) | `tabla_sectores.xlsx` (68.670 sectores) | Por municipio, clase de suelo (urbanizable delimitado; urbano no consolidado) y uso predominante: número de sectores, superficie (m2s) y edificabilidad (m2t) |
| `siu_diccionario.csv` | hojas de metadatos del SIU | Significado de cada columna |

Advertencias:
- Cobertura parcial: 5.951 municipios en `siu_municipio.csv` (4.374 con áreas de desarrollo); faltan sobre todo
  municipios pequeños de algunas provincias. Total de viviendas previstas en las áreas de desarrollo: 9.637.845;
  pendientes de materializar: 7.152.405 (suma simple de la tabla municipal; fechas de planeamiento y de imagen
  distintas por municipio: columnas `Planeamiento`, `fechaimafo`, `FechaAct`).
- El enlace del catálogo de datos.gob.es (e05233601-siu-datos-graficos) apunta a una URL antigua de
  mitma.gob.es que hoy da 404; los ficheros están en la página del SIU del MIVAU citada arriba.

## c. restricciones — HECHO (Red Natura 2000 y, desde la descarga manual del autor, SNCZI)

| Fichero | Fuente y edición | Contenido |
|---|---|---|
| `_originales/rn2000-shp.zip` (no versionado, 118 MB) | MITECO, Banco de Datos de la Naturaleza, Red Natura 2000 (capas `Es_Lic_SCI_Zepa_SPA_*_202412`, diciembre de 2024), https://www.miteco.gob.es/content/dam/miteco/es/biodiversidad/servicios/banco-datos-naturaleza/3-rn2000/rn2000-shp.zip | LIC/ZEC y ZEPA, regiones mediterránea-alpina-atlántica y macaronésica |
| `_originales/ign_au/au_*.gml` (no versionados, 17 páginas, 217 MB) | IGN, servicio WFS INSPIRE de Unidades Administrativas (https://www.ign.es/wfs-inspire/unidades-administrativas), estado del 05-12-2026 | Recintos municipales oficiales (ETRS89) |
| `_originales/snczi/laminasPB-q100.zip` (no versionado, 1.046 MB) | MITECO, SNCZI, https://gis.miteco.gob.es/descargas/app/DescargaFichero?f=laminasPB-q100.zip; capa `Q100_3Ciclo_PB_20260727` | Zonas inundables T=100 años (probabilidad media u ocasional), Península y Baleares, 3.er ciclo |
| `_originales/snczi/laminasCanarias-q100.zip` (no versionado, 3 MB) | ídem, `f=laminasCanarias-q100.zip`; capa `Q100_2Ciclo_Canarias_20231218_ETRS89` | T=100 años, Canarias, 2.º ciclo |
| `_originales/snczi/laminas-zfp-PB.zip` (no versionado, 553 MB) | ídem, `f=laminas-zfp-PB.zip`; capa `ZFP_PenBal_sinHipotesis_20260727` | Zona de flujo preferente, Península y Baleares |
| `_originales/snczi/laminas-zfp-can.zip` (no versionado, 0,4 MB) | ídem, `f=laminas-zfp-can.zip`; capa `ZFP_Can_sinHipotesis_20241204` | Zona de flujo preferente, Canarias |
| `restricciones_municipio.csv` (derivado) | `_scripts/c2_restricciones_calculo.py` | codigo_ine, municipio_ign, sup_km2, pct_natura2000, pct_inundable_t100, pct_flujo_preferente (8.132 municipios) |

Método: áreas en ETRS89-LAEA (EPSG:3035, proyección equivalente). Cada capa se descompone en polígonos simples
(solo se reparan los no válidos: 13 en Red Natura, 573 en T100 y 2.583 en flujo preferente); para cada municipio se
recorta cada polígono al término y se unen los recortes antes de medir (los LIC y las ZEPA se solapan y no se cuentan
dos veces). La parte marina de la Red Natura queda fuera porque solo se mide dentro del término. Se excluyen los
códigos 54xxx del IGN (territorios que no son municipios del INE). Los límites se tomaron del WFS del IGN porque el
Centro de Descargas del CNIG pide superar un captcha. El recálculo deja `pct_natura2000` idéntico al de la primera
versión (diferencia máxima 0).

SNCZI: el servicio de descarga de MITECO exige superar un desafío ALTCHA (prueba frente a accesos automáticos), que
no se eludió: el autor descargó los cuatro zip a mano desde el navegador el 05-12-2026 y
`_scripts/c0_snczi_registro.py` los copia, comprueba que son zip válidos con un .shp dentro y los registra con su
sha256. Resultado: dato en los 8.132 municipios; T100 > 0 en 4.096 (media 2,68 %, mediana 0,007 %, máximo 100 % en
Fresno de la Polvorosa, Zamora; siguen Sant Jaume d'Enveja 98,1 % y Deltebre 91,0 %, en el delta del Ebro); flujo
preferente > 0 en 3.936 (media 1,63 %, máximo 100 %). Advertencias:
- Un 0 significa «sin zona cartografiada en el SNCZI», no «sin riesgo»: la cartografía cubre solo los tramos
  estudiados (áreas de riesgo potencial significativo), no toda la red fluvial.
- Las capas no son del mismo ciclo: T100 de la Península y Baleares es del 3.er ciclo (julio de 2026) y la de
  Canarias del 2.º (diciembre de 2023); por eso, y por las distintas fechas de edición, la zona de flujo preferente
  supera en más de 0,5 puntos a la T100 en 16 municipios, aunque por definición debería estar contenida en ella.

## d. obra_nueva — HECHO (con corte de antigüedad de cinco años, no de dos)

| Fichero | Fuente y edición | Contenido |
|---|---|---|
| `35101000.xls` | MIVAU, Boletín Estadístico, https://cdn.transportes.gob.es/estadistica/BoletinOnline2/35101000.xls (fichero guardado el 15-09-2026; hasta 2026T2) | Tabla 1. Valor tasado medio de vivienda libre, CCAA y provincias, 1995T1-2026T2 |
| `35101500.xls` | ídem | Tabla 1.1. Vivienda libre hasta cinco años de antigüedad, 2010T1-2026T2 |
| `35102000.xls` | ídem | Tabla 1.2. Vivienda libre con más de cinco años, 2010T1-2026T2 |
| `35102500.xls`, `35103000.xls` | ídem | Tabla 2 (vivienda protegida) y tabla 3 (número de tasaciones), 2005T1-2026T2 |
| `35103500.xls` | ídem | Tabla 4. Vivienda libre, municipios de más de 25.000 hab.: total desde 2005T1; hasta cinco años y más de cinco desde 2010T1 (2005-2009: total y número de tasaciones) |
| `VDP006_01.csv` | MIVAU, datos abiertos (datos.gob.es e05233601-valor-tasado-de-la-vivienda, modificado 17-09-2026), https://cdn.mivau.gob.es/portal-web-mivau/Datos_MIVAU/CSV/VDP006_01.csv | Valor tasado por provincia y régimen (libre, protegida), sin corte por antigüedad |
| `valor_tasado_largo.csv` (derivado) | de los seis XLS | periodo, territorio, nivel (nacional, ccaa, ccaa_uniprovincial, provincia, municipio), codigo_ine, serie, valor. 82.458 filas; todas las provincias y todos los municipios con código INE (34 nombres del boletín casados a mano y comprobados contra el diccionario de municipios del INE 2026; las CCAA pluriprovinciales quedan sin código) |

Advertencias:
- El Boletín Online antiguo (`apps.fomento.gob.es/BoletinOnline2/sedal`) responde 503; los mismos ficheros se
  sirven hoy desde `cdn.transportes.gob.es/estadistica/BoletinOnline2/`, enlazados desde
  https://boletinestadistico.transportes.gob.es/2?nivel=2&orden=35000000 y desde la página de valor tasado del MIVAU.
- **La fuente vigente no publica el corte «hasta dos años / más de dos años»**: publica «hasta cinco años / más de
  cinco años» desde 2010. Las series se guardan tal cual con su nombre (`vt_libre_hasta_5_anios`,
  `vt_libre_mas_5_anios`); no son comparables con un corte de dos años.
- `n.r` (no representativo) en el original queda como celda vacía y la fila se omite del CSV largo.
- El repositorio ya tenía `data/raw/mivau_valor_tasado_municipios.csv` (total municipal, 24.861 filas); el total
  municipal del nuevo CSV tiene las mismas 24.861 observaciones.

## e. escenarios_poblacion — HECHO

| Fichero | Fuente y edición | Contenido |
|---|---|---|
| `eurostat_proj_23np_ES_total.csv` | Eurostat EUROPOP2023, proj_23np, SDMX-CSV, https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/proj_23np/A..T.TOTAL..ES?format=SDMX-CSV | Población total a 1 de enero, 2022-2100, seis variantes: BSL (base), LMIGR y HMIGR (migración baja y alta), NMIGR (sin migración), LFRT (fecundidad baja) y LMRT (mortalidad baja) |
| `eurostat_proj_23np_ES_sexo_edad.csv` | ídem, `A.....ES` | Las seis variantes por sexo y edad simple |
| `europop2023_ES_total_variantes_2022_2050.csv` (derivado) | ídem | variante, anio, poblacion, hasta 2050 |
| `ine_36652_escenarios_sensibilidad.csv` | INE, Proyecciones de Población 2026-2075, tabla 36652 «Análisis de sensibilidad», https://www.ine.es/jaxiT3/files/t/es/csv_bdsc/36652.csv | Ocho escenarios (central; fecundidad alta y baja; saldo migratorio alto, bajo y nulo; fecundidad y saldo altos; fecundidad y saldo bajos) por sexo, edad y año, solo nacional |
| `ine_36642_poblacion_lugar_nacimiento.csv` | INE, tabla 36642 | Escenario central por lugar de nacimiento |
| `ine_54562_hogares_tamano.csv` | INE, Proyección de Hogares, tabla 54562 | Hogares a 1 de enero por tamaño: España, CCAA y provincias |
| `ine_prop_2026_2075_total_escenarios_hasta_2050.csv` (derivado) | de la tabla 36652 | escenario, anio, poblacion total, hasta 2050 |

Advertencia: la edición vigente del INE es la de 2026-2075 (la nota de prensa y el anexo de 2024-2074 siguen en la
web, pero sus hojas de escenarios son gráficos sin datos). Población en 2050: EUROPOP2023 entre 42,5 M (NMIGR) y
54,0 M (HMIGR); INE 2026 entre 44,0 M (saldo migratorio nulo) y 58,6 M (fecundidad y saldo altos), central 54,6 M.

## f. referencias — HECHO (cuartil no verificado)

`docs/v19/verificacion_referencias.csv`: doi, existe, titulo_crossref, revista, anio, issn, cuartil_sjr, documentos,
notas. Se leen los DOI de `docs/v19/bibliografia_autoridad.md`, `docs/literatura.md` y
`docs/documento_final/plantilla/95_anexo_f_bibliografia.md` (164 DOI distintos) y se consulta
`https://api.crossref.org/works/<DOI>`; las respuestas JSON quedan en `data/raw/v19/referencias/crossref/`
(metadatos de Crossref, CC0).

- 162 DOI existen en Crossref. No existen: `10.2307/4615733` (Holm 1979, número JSTOR, sin DOI registrado en
  Crossref; ya anotado así en `docs/literatura.md`) y `10.12842/mesval_dt2022_05` (Crossref 404).
- Cuartil de Scimago: **cuartil no verificado** en todas las filas. scimagojr.com responde 403 a las consultas
  automáticas (protección del sitio), que no se eluden. Puede completarse a mano desde el navegador.
- Tabla de Scimago (añadida el 05-12-2026): `data/raw/v19/referencias/scimagojr_2025.csv`, descargada a mano por
  el autor con el botón «Download data» de https://www.scimagojr.com/journalrank.php y registrada por
  `_scripts/f2_scimago_registro.py` (CSV original sin modificar, ';', 32.193 revistas, 11 MB). **Es el ranking de
  2025, no el de 2024**: el botón sirve el año por defecto. Se guarda con su año real. Por ISSN casan 144 de los 151
  DOI con ISSN de `verificacion_referencias.csv`. El cuartil «en el año de publicación» exige la tabla de cada año;
  con esta solo se puede anotar el cuartil SJR de 2025, que no es el mismo dato. `cuartil_sjr` sigue como
  «cuartil no verificado» hasta que se decida qué año usar.
- Tablas de Scimago por año (añadidas el 05-12-2026, tras decidir el autor usar el cuartil del año de
  publicación): `_scripts/f3_scimago_anios.py` toma las tablas «scimagojr AAAA.csv» descargadas a mano, fija el
  año por la cabecera («Total Docs. (AAAA)»), descarta duplicados idénticos y las copia sin modificar a
  `data/raw/v19/referencias/_originales/scimago/` (ignorado por git; sha256 en el manifiesto y en
  `data/CHECKSUMS.sha256`). Años disponibles: 2021, 2022, 2023, 2024 y 2025. **Faltan 1999, 2001, 2002, 2003 y
  2005-2020.** Scimago empieza en 1999: para las 32 referencias anteriores y las 5 de 2026 no habrá cuartil del
  año de publicación. Extracto versionado: `data/raw/v19/referencias/scimago_cuartiles_referencias.csv`
  (anio_sjr, issn, titulo_sjr, sjr, sjr_best_quartile, categorias; 425 filas, 85 de las 91 ISSN de las
  referencias). Con los años disponibles, 32 de las 162 referencias en Crossref tienen ya el cuartil de su año.
- No se ha cambiado ningún otro documento.
