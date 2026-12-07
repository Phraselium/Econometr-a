# Descargas k39 (2026-12-06): fuentes que no existen o que fallaron

Descargado desde el PC del autor (red doméstica), no desde la nube. Aquí solo figura lo que no se pudo bajar o lo que la fuente oficial no publica. No se han puesto sustitutos inventados. Las tablas oficiales más cercanas que sí existen están en las carpetas y se identifican abajo.

## 2. afiliacion_construccion

- **Afiliados de la sección F por edad.** El catálogo de la Seguridad Social (Ministerio de Inclusión, editor E05072501 en datos.gob.es) no tiene ninguna serie que cruce actividad y edad. Lo revisé en la API `https://datos.gob.es/apidata/catalog/dataset/publisher/E05072501.json?_pageSize=200` (201 conjuntos). La edad solo aparece por sexo y régimen, o por provincia y sexo, sin actividad. Descargué esas dos series (`ss_afiliados-medios-de-la-seguridad-social-por-sexo-edad-y-regimen.csv` y `...-por-provincia-edad-y-sexo.csv`) como contexto, no como sustituto.
- **Afiliados españoles de la sección F.** No se publican directamente. Solo hay afiliados extranjeros por sección (medios y a fin de mes, por provincia, UE/no UE) y el total por sección. Los españoles serían el total menos los extranjeros, pero no he calculado nada.
- **Corte de serie.** Las series CNAE-2009 terminan en diciembre de 2025 y las CNAE-2025 empiezan en enero de 2026, en ficheros separados. Los afiliados extranjeros medios por sección empiezan en 2012-01 y los totales por sección en 2009-01.

## 4. censo_antiguedad (Catastro)

- **Catastro, viviendas por año de antigüedad, 2020-2026.** El patrón `https://www.catastro.hacienda.gob.es/documentos/estadisticas/extenionocupacion/{2020..2026}/aant_*.xlsx` devuelve una página HTML (un 404 «suave» con código 200), no un Excel. En `https://www.catastro.hacienda.gob.es/es-ES/estadisticas_12.html` esta estadística solo aparece en el bloque del año 2019. Bajé ese año (66 ficheros).
- **Catastro 2019, `aant_a16.xlsx` (municipios de La Rioja, CCAA).** La URL `https://www.catastro.hacienda.gob.es/documentos/estadisticas/extenionocupacion/2019/aant_a16.xlsx` devuelve HTML, no un Excel. Los municipios de La Rioja sí están en `catastro_2019_aant_m26.xlsx` (provincia 26).
- El Catastro no cubre el País Vasco ni Navarra (régimen foral), así que esas provincias no figuran.

## 5. censo_desplazamientos

- **Flujos origen-destino municipio de residencia → municipio de trabajo (Censo 2021).** El INE no los publica como tabla estática descargable. Revisé:
  - la lista de tablas de las operaciones CENSOPV y CENSOP en `https://servicios.ine.es/wstempus/js/ES/TABLAS_OPERACION/CENSOP` (988 tablas);
  - la página de resultados `https://www.ine.es/dyngs/INEbase/es/operacion.htm?c=Estadistica_C&cid=1254736177108&menu=resultados&idp=1254735572981`.

  El lugar de trabajo a escala municipal solo se puede consultar en el sistema interactivo de tablas a medida del Censo 2021 (colectivo «Ocupados de 16 y más años»), que no ofrece un fichero estable con URL.
- **Ocupados que trabajan en otro municipio, por municipio de residencia (alternativa del encargo).** El INE lo publica con cuatro grados de detalle:
  - nacional, CCAA y provincias: t=69968, 69967 y 69978;
  - capitales de provincia y principales ciudades (150 municipios): t=69986 y 69987, con las categorías «mismo municipio», «distinto municipio de la misma provincia», «distinta provincia de la misma CCAA» y «otra CCAA»;
  - ECEPOV 2021 provincial: tpx=55369 a 55373;
  - ECEPOV 2021, municipios de más de 50.000 habitantes y capitales: tpx=55375 a 55379.

  No hay tabla para todos los municipios.
- **Indicadores censales por sección.** La URL `https://www.ine.es/censos2021/indicadores_seccen_c2021.xlsx` (relación de indicadores, enlazada desde la página de resultados) devuelve un 404. Solo la consulté para ver si había variables de desplazamiento. No es un dato del encargo.

## 6. segunda_residencia

- **Hogares con segunda residencia por provincia de residencia y provincia de ubicación de la vivienda (matriz provincia × provincia).** La ECEPOV 2021 no la publica. Solo da el «lugar de la segunda residencia» en categorías: mismo municipio, otro municipio de la misma provincia, otra provincia de la misma CCAA, otra CCAA y extranjero. Esas categorías están por provincia de residencia del hogar (tpx=56620 y 56626) y en los niveles nacional, CCAA y municipal (tpx 56590-56633, descargadas todas). En las tablas estáticas del Censo 2021 no encontré ninguna sobre la disponibilidad de otra vivienda.

## 7. gdelt_prensa — FALLIDA (no hay ficheros)

- **API GDELT DOC 2.0** (`https://api.gdeltproject.org/api/v2/doc/doc`). Hice las consultas desde el PC del autor el 2026-12-06, entre las 21:20 y las 21:58 hora peninsular. Respuestas:
  - HTTP 429 «Too Many Requests», incluso con 65-155 s entre peticiones;
  - el aviso de texto «Please limit requests to one every 5 seconds»;
  - en las pocas peticiones que contestaron con un 200, un JSON vacío `{}`. Una de ellas fue la de prueba, `query=vivienda sourcecountry:SP`, `mode=timelinevolraw`, `timespan=1w`. Con `sourcecountry:spain` tampoco hubo resultado.

  No guardé ningún fichero porque `{}` no es un recuento válido.
- **Lista de términos.** En docs/v19 no hay una lista para GDELT. Tomé las nueve afirmaciones del debate de la pág. 14 (lista `DEBATE` de src/v19/informe_ejecutivo.py) y añadí «vivienda» como referencia.
- **Consultas exactas.** A todas les añadí ` sourcecountry:spain sourcelang:spanish`. Parámetros: `mode=timelinevolraw`, `format=json`, `startdatetime=20260908000000`, `enddatetime=20261206000000`.
  - 00 referencia: `vivienda`
  - 01 burbuja: `vivienda burbuja`
  - 02 inmigración: `vivienda (inmigración OR inmigrantes)`
  - 03 pisos turísticos: `("pisos turísticos" OR "viviendas turísticas" OR "alquiler turístico" OR "vivienda turística")`
  - 04 fondos: `vivienda ("fondos buitre" OR "fondos de inversión" OR "grandes tenedores")`
  - 05 vacías: `("viviendas vacías" OR "pisos vacíos" OR "vivienda vacía")`
  - 06 suelo: `vivienda ("falta de suelo" OR "suelo urbanizable" OR "suelo residencial" OR "suelo finalista")`
  - 07 construir más: `vivienda ("construir más" OR "obra nueva" OR "construcción de viviendas")`
  - 08 tipos: `vivienda ("tipos de interés" OR euríbor OR hipotecas)`
  - 09 precio: `("precio de la vivienda" OR "precios de la vivienda" OR "precio del alquiler")`
- **Para reintentarlo.** Hay que usar otra IP o esperar horas sin peticiones, y lanzar una consulta cada ≥ 60 s. Otra opción es el conjunto «Web NGrams» de GDELT, que el propio aviso de la API recomienda para usos intensivos. No probé fuentes alternativas.

### 7 bis. Reintento del 2026-12-07 — FALLIDO (no hay ficheros)

- **Script:** `src/v19/gdelt_prensa.py`, con las diez consultas y los parámetros de arriba sin cambios (`sourcecountry:spain sourcelang:spanish`, `mode=timelinevolraw`, `format=json`, `startdatetime=20260908000000`, `enddatetime=20261206000000`). Lo lancé desde el PC del autor entre las 06:55 y las 09:42 UTC, con un mínimo de 65 s entre peticiones. Cuando la respuesta era un 429 o venía vacía, esperaba 5 minutos y lo intentaba otra vez, hasta 3 reintentos por consulta.
- **Resultado:** 40 peticiones (4 por consulta). 37 dieron HTTP 429: un cuerpo de 444 bytes con el aviso «Please limit requests to one every 5 seconds…». Las otras 3 dieron HTTP 200 con `{}` vacío (consultas 00, 04 y 09). Ninguna consulta devolvió una serie, así que no hay ficheros, `_manifest.csv` ni `_resumen.csv`; no se creó `data/raw/v19/gdelt_20261207/`.
- **Alternativas probadas una vez:**
  - *Web NGrams 3.0*: `https://data.gdeltproject.org/gdeltv3/webng/20261206120000.webngrams.json.gz` da 404.
  - *GKG 2.0*: es una descarga pública directa (`https://data.gdeltproject.org/gdeltv2/lastupdate.txt` → `<AAAAMMDDhhmmss>.gkg.csv.zip`, unos 2,8 MB cada 15 minutos; para los 89 días, unos 8.500 ficheros y unos 24 GB). No trae el texto de los artículos, solo temas, lugares y URL, así que las diez consultas no se pueden reproducir con él. No lo descargué.
- **Conclusión:** desde esta IP la API DOC responde con un 429 casi siempre, aunque haya más de 5 minutos entre peticiones, y no devuelve datos. No lo reintento más. Para tener el recuento haría falta otra red, o una consulta de mayor volumen autorizada por GDELT (el aviso remite a su contacto), o BigQuery (`gdelt-bq`), que exige cuenta.
