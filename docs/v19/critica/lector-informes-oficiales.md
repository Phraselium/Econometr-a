# Crítica · lector-informes-oficiales
Los informes oficiales coinciden con el estudio en el diagnóstico: faltan viviendas, la oferta es rígida y la escasez se concentra en las áreas urbanas. Pero el estudio no usa varias cifras oficiales que responden directamente a sus preguntas V19. El suelo planificado, la concentración por áreas metropolitanas del JRC y la producción de 2024-2025 entran mal o no entran, y eso cambia el calendario del cierre y la respuesta sobre si se agota el suelo.

Alcance (2026-12-05): leí en el original los documentos que se indican en las fichas. Del capítulo 2 del Informe Anual 2025 solo abrí el resumen, el índice y el recuadro 2.1, porque la herramienta corta el PDF; las pp. 143-150 se citan según la lectura de V17 (docs/v17/referencias/bde_informes.md). No pude leer en el original *Brick by Brick* (2021 y 2023), el Economic Survey 2025 ni el IEF de otoño de 2026.

## Hallazgos

1. [ALTA] La producción actual de referencia está por debajo de las cifras oficiales.
   - El estudio toma como producción actual 83.700 viviendas al año (media de 2024-2025, «MIVAU fin de obra (base)»; parte IV y IV bis; output/v17/d3/hechos.json, V17-D3-PROD-ACTUAL). Con esa base calcula los múltiplos (×2, ×2,5, ×3) y los años de cierre. La nota de esa cifra dice que la de 92.000 del Banco de España viene «solo de prensa».
   - Las cifras oficiales son más altas: unas 92.000 terminadas en 2025 según el Banco de España (IA2025, p. 146, lectura de V17), y 100.980 terminadas y 97.837 certificados en 2024 según el Observatorio de Vivienda y Suelo (pp. 4 y 12). Con esa base, «el triple» serían de 276.000 a 300.000 viviendas, no 251.102. La nota de «solo prensa» contradice la lectura de V17.
   - Hay que conciliar cobertura, definición (terminadas o certificados) y provisionalidad de la serie base.
   - Propuesta: dar como resultado principal las cifras absolutas (224.477 al año para 2041; 286.894 para 2036), los múltiplos con las dos bases y corregir la nota.

2. [ALTA] La pregunta «¿se agota el suelo?» tiene respuesta en documentos oficiales que el estudio no usa.
   - Parte IV: «No hay Sistema de Información Urbana por provincia». El estudio solo usa el cociente de Barcelona (0,39 de la necesidad a diez años). La parte IV bis no trata el límite de suelo.
   - El Banco de España, con el SIU 2025, cifra unos 7 millones de viviendas potenciales en el planeamiento de toda España (IA2025, p. 147; lectura V17). En las seis grandes áreas son 1,1 millones, el 16 % del total, aunque en ellas vive el 36 % de los hogares. En sus capitales son unas 320.000 (4,5 %), con el 16 % de los hogares (nota 41). El suelo ya previsto se ha ejecutado entre un 28 % (Sevilla) y un 46,6 % (Zaragoza). Densificar daría unas 0,5 millones más, con un máximo teórico de 1-1,2 millones (p. 149). Por área: Madrid 550.000 y Sevilla 163.000 (pp. 147-148). La Secretaría de Estado habla de «hasta 2,4 millones» en 1.069 sectores (prensa del 25-03-2026; no leído en el original).
   - Lectura que admiten: el suelo planificado no se agota en el agregado. Escasea en los polos, sobre todo en las capitales, y el cuello de botella es la ejecución.
   - Propuesta: un punto 5 en IV bis, «Límite de suelo», con estas cifras de documento (C4), y el cociente entre potencial y necesidad a diez años en Sevilla, Málaga y Valencia (no selladas). Para Madrid, solo el documento.

3. [ALTA] El criterio de precio es una foto de 2025 y la lectura que se saca de él va más allá de lo que permite.
   - Parte IV bis, punto 2: en 32 de 41 provincias el valor tasado está por debajo del coste, y de ahí se lee que «el precio medio no señala escasez física».
   - Tres documentos debilitan esa lectura:
     - El recuadro 2.1 del Banco de España (pp. 178-180) muestra que el precio medio por m² infravalora la subida en las grandes áreas, entre 1,5 y 2,9 pp al año, por efecto composición. El estudio solo menciona el sesgo de obra nueva frente a usada.
     - El informe del personal del FMI de 2026 dice que la subida es «more broad-based» y que se extiende «beyond core urban and coastal markets».
     - La prensa sobre el IEF de otoño de 2026 atribuye al Banco de España que el precio real sube más del 10 % en el 38 % de los municipios (no leído en el original).
   - La parte III del propio estudio da un componente común dominante desde 2020.
   - Propuesta: fechar el criterio, actualizarlo a 2026T2 con el IPV y rebajar la frase a «en 2025, con el valor tasado medio, el precio no supera el coste calibrado».

4. [MEDIA] Las fuentes oficiales no son independientes entre sí.
   - Anexo F y bibliografía, ref. 15: el déficit de 600.000 de la Comisión aparece como contraste europeo.
   - En el original (SWD(2025) 209, p. 4, nota 3) esa cifra es la del Informe Anual 2023 del Banco de España. Es la misma fuente, no una segunda. Además, el parque social varía dentro de los mismos documentos: 1,5 % frente al 9 % de la UE (p. 5) y 3,3 % frente al 8 % (p. 18) en el informe de 2025; 1,5-1,7 % frente al 6-7 %, sin fuente, en el de 2026 (p. 6); menos del 2 % frente a cerca del 7 % en el considerando 34 del Consejo.
   - Propuesta: contar como una sola fuente a quien reproduce la cifra del Banco de España (regla C1) y dar el parque social como rango.

5. [MEDIA] Falta el comparador europeo de concentración y del criterio territorial.
   - El estudio dice que 5 provincias suman la mitad del déficit (parte III) y que la demanda sigue concentrada (IV bis).
   - El JRC (diciembre de 2025) atribuye a España la mayor brecha de construcción de la UE. Casi el 70 % de la escasez española está en cinco áreas metropolitanas: Madrid, Barcelona, Valencia, Sevilla y Alicante (p. 3). Su método fija en cero las regiones con exceso de oferta (p. 6), que es la versión territorial de «cuándo deja de ser construir la solución». El Banco de España sitúa el 52,5 % del déficit en seis provincias (IA2025, p. 145).
   - Propuesta: citarlos en IV bis y en el anexo F, y señalar la diferencia de escala (área frente a provincia).

6. [MEDIA] El estudio no compara las definiciones de déficit.
   - Las cifras miden cosas distintas. El Banco de España resta los hogares residentes netos a las terminadas, sin demanda latente: 750.000 en 2021-2025. El FMI suma la diferencia entre el parque y los hogares, y dice que la brecha se amplía «at a slower pace». El JRC cuenta el atraso solo en las regiones con escasez. El estudio usa el atraso de v5.1, con emancipación retrasada.
   - Propuesta: una tabla de definiciones en IV bis. Así se ve que un G_0 mayor alarga el calendario por definición, no por los datos.

7. [MEDIA] Hay errores en docs/v19/bibliografia_autoridad.md.
   - *Brick by Brick* volumen 2 es de 2023 (DOI 10.1787/e91cb19d-en), no de 2024.
   - Las refs. 11 y 15 ya se han leído en el original. El anexo F (línea 1011) sigue diciendo «según la prensa».
   - La elasticidad de 0,45 aparece en las pp. 155-157 o en la p. 146 según la edición: hay que indicarla. En la presentación (diap. 31), 0,45 es el valor del indicador de riesgo, no una elasticidad.

8. [BAJA] Hay afirmaciones de organismos que la parte VIII podría auditar.
   - El FMI (2026, párr. 33) afirma que hay «adverse impacts on rental supply» en Cataluña. E2-R1c dice que su diseño no es creíble para la cantidad.
   - Propuesta: auditar ese enunciado y añadir en la parte VI el rango de sobrevaloración del 10-15 % (IEF primavera 2026, p. 100) como cifra de documento.

## Lo que el estudio no ve desde mi función
- El marco cambia la producción: la ley del suelo sigue pendiente (SWD 2026, p. 7), y hay un Plan Estatal 2026-2030 de 7.000 millones, Casa 47, el PERTE de construcción industrializada (15.000 viviendas al año; Plan Europeo, p. 4) y un paquete de simplificación europeo en 2027. Un escenario con estos programas informa más que los múltiplos constantes.
- Ningún organismo da una fecha de fin del déficit: el JRC proyecta hasta 2035 con precios y ocupación constantes. El calendario hasta 2041 no tiene contraste oficial, y debería decirlo.
- El BCE (recuadro 1/2026) ve la inversión residencial española un 10 % por encima de 2022T1: la oferta ya responde algo.

## Qué está bien
- La cifra de 1,1 millones y la concentración en Madrid y Barcelona coinciden con el original del Banco de España.
- Marca con honestidad lo no leído (Defensor del Pueblo, OCDE).
- El diagnóstico coincide con el Banco de España, el FMI, la Comisión y el Consejo.

## Fichas

1. **Banco de España, *Informe Anual 2025*, cap. 2 «Retos del mercado de la vivienda: problemas de acceso y restricciones de oferta»** (18-06-2026). https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesAnuales/InformesAnuales/25/InfAnual_2025.pdf (ed. española); …/InfAnual_2025_En.pdf (inglesa); …/Files/InfAnual_2025_Boxes_En.pdf (recuadros).
   - Leído por mí: resumen (pp. 16-18 ed. esp.), índice, títulos de gráficos y recuadro 2.1. El cuerpo del capítulo no lo pude abrir: las cifras de las pp. 143-150 proceden de la lectura de V17.
   - La oferta crece «sistemáticamente por debajo de la demanda» (p. 17).
   - Gráfico 2.1: subidas concentradas en «un número reducido de áreas urbanas, encabezadas por Madrid y Barcelona» (p. 138).
   - Gráfico 2.7: las provincias con más actividad tienen menos vivienda nueva (p. 154).
   - Déficit de unas 750.000 en 2021-2025 (p. 146, V17); 52,5 % en seis provincias (p. 145, V17).
   - Suelo: 7 millones potenciales; 1,1 millones en seis áreas; 320.000 en sus capitales (p. 147, V17).
   - Elasticidad de unos 0,45, que el propio Banco llama «cota superior» (p. 146, V17).
   - Recuadro 2.1: Case-Shiller, 4,7 % real anual en 2014-2024 frente a 2,1 % del precio medio por m² (p. 178).
   - Recomienda priorizar «actuaciones que aumenten la disponibilidad de nuevas viviendas» (p. 18), coordinar suelo y urbanismo, y vigilar las medidas de demanda.
2. **Banco de España, presentación del Informe Anual 2025 (D. López-Salido)** (18-06-2026). https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/IntervencionesPublicas/DirectoresGenerales/economia/IIPP-2026-06-18-lopez-salido-es-or.pdf.
   - Leída. Diap. 29: brecha acumulada de unas 750.000 viviendas, −3,9 % de los hogares (Portugal −7 %, Italia −1,5 %).
   - Diap. 47: la productividad de la construcción cae más del 20 % desde 1995; el 63 % de las empresas señala la falta de mano de obra.
   - Diap. 48: vivienda pública en torno al 1,5 % de las principales.
   - Diap. 31: 0,45 es el valor del indicador sintético de riesgo (diciembre de 2025).
3. **Banco de España, IEF primavera 2026, cap. 4** (14-05-2026). https://www.bde.es/f/webbe/Secciones/Publicaciones/InformesBoletinesRevistas/InformesEstabilidadFinancera/26/IEF_2026_1_Cap4.pdf.
   - Lectura de V17, no mía.
   - 225.000 hogares netos y 92.000 terminadas en 2025 (p. 99).
   - Sobrevaloración «entre el 10 % y el 15 %» en diciembre de 2025 (p. 100).
4. **Banco de España, IEF otoño 2026** (3-12-2026). No leído en el original: no encontré el PDF. Según la prensa (Infobae, 4-12-2026): municipios con subidas reales de más del 10 %, 38 %; hipotecas nuevas +5,7 % en el primer semestre de 2026; vivienda protegida, 17 % de las iniciadas.
5. **OCDE, *Brick by Brick: Building Better Housing Policies*** (31-05-2021). DOI 10.1787/b453b043-en. https://www.oecd.org/en/publications/brick-by-brick_b453b043-en.html. No leído en el original (el PDF no está disponible para la herramienta y la web no se renderiza); solo leí el resumen. Atribuye el problema a una oferta que no alcanza a la demanda en las áreas urbanas con mucho empleo, y a la regulación del suelo y la zonificación. No consta ninguna cifra de España en lo leído.
6. **OCDE, *Brick by Brick (Volume 2)*** (6-06-2023, no 2024). DOI 10.1787/e91cb19d-en. No leído en el original: solo el resumen (trabajo a distancia, asequibilidad, descarbonización).
7. **OCDE, *Economic Surveys: Spain 2025*** (noviembre de 2025). https://www.oecd.org/en/publications/oecd-economic-surveys-spain-2025_abc5c435-en. No leído en el original (la web no se renderiza). La nota de prensa y el resumen visibles no tratan la vivienda.
8. **Comisión Europea, *2025 Country Report – Spain*, SWD(2025) 209** (4-06-2025). https://economy-finance.ec.europa.eu/document/download/a712afe4-d94e-4333-8333-e8bc1ab63f1e_en?filename=ES_CR_SWD_2025_209_1_EN_autre_document_travail_service_part1_v4.pdf.
   - Leído (pp. 1-30; el anexo 11 no).
   - «a housing deficit of approximately 600 000 units» (p. 4), con la cifra del IA2023 del Banco de España.
   - Cerca del 40 % de los inquilinos destina el 40 % de su renta (p. 4).
   - Parque social del 1,5 % frente al 9 % de la UE (p. 5); del 3,3 % frente al 8 % (p. 18).
   - Más del 50 % de los empleadores tiene dificultades para contratar (p. 4).
   - Recomienda completar la reforma de la ley del suelo y ampliar el alquiler social (p. 19).
9. **Comisión Europea, *2026 Country Report – Spain*, SWD(2026) 209** (3-06-2026). https://www.parlament.gv.at/dokument/XXVIII/EU/76359/imfname_11628291.pdf.
   - Leído (parte 1; el anexo 16 de vivienda no).
   - Presión en los «main urban and metropolitan centres, islands and coastal areas» (p. 6).
   - Parque social del 1,5-1,7 % frente al 6-7 % (p. 6); ley del suelo pendiente; Plan Estatal de 7.000 millones (p. 7).
   - Sector dominado por microempresas (p. 6).
10. **Consejo de la UE, Recomendación sobre España** (10-07-2026; DO C/2026/3922). https://eur-lex.europa.eu/eli/C/2026/3922/oj/eng.
    - Leído. Considerandos 33-34: escasez en las áreas urbanas y costeras turísticas y «limited availability of buildable land»; vivienda social por debajo del 2 % frente a cerca del 7 %, sin correspondencia con la demanda.
    - Recomendación 5: agilizar las licencias, facilitar suelo y ampliar el alquiler social.
11. **Comisión Europea, *European Affordable Housing Plan*, COM(2025) 1025** (16-12-2025). https://data.consilium.europa.eu/doc/document/ST-17011-2025-INIT/en/pdf.
    - Leído. La UE necesita «more than two million homes per year»: unas 650.000 más que los 1,6 millones actuales (p. 2).
    - Permisos −22 % desde 2021; en torno al 20 % de las viviendas, desocupadas (p. 2).
    - PERTE español de 15.000 viviendas al año (p. 4).
12. **JRC, *Housing investment needs in the EU*** (diciembre de 2025). https://publications.jrc.ec.europa.eu/repository/bitstream/JRC144703/JRC144703_01.pdf.
    - Leído. Brecha de la UE de 7,14 millones hasta 2035 (p. 3). España, la mayor brecha de los Estados miembros (p. 3).
    - Casi el 70 % de la escasez española, en cinco áreas metropolitanas (p. 3). Madrid: +2,5 % de construcción frente a +15 % de hogares en 2010-2024 (p. 4).
    - Las regiones con exceso de oferta se fijan en cero (p. 6).
13. **FMI, declaración final de la misión del Article IV 2025** (10-04-2025). https://www.imf.org/en/news/articles/2025/04/10/mcs-041025-spain-staff-concluding-statement-of-the-2025-article-iv-mission.
    - Leída. Sin cifra de déficit. Prioridad a la oferta y a la reforma de la ley del suelo.
    - Apoyo focalizado a la demanda solo donde la escasez de suelo es menos aguda. Reevaluar los topes al alquiler.
14. **FMI, Article IV 2026: declaración (20-03-2026) e informe del personal (CR 26/102, mayo de 2026)**. https://www.imf.org/en/news/articles/2026/03/20/mcs032026-spain-2026-article-iv-mission ; https://www.imf.org/-/media/files/publications/cr/2026/english/1espea2026001.pdf.md.
    - Leídos la declaración y el cap. 1 (hasta el carácter 100.000).
    - La brecha de stock se amplía «at a slower pace» (párr. 46). Terminadas, índice 14,2 (2007 = 100) en 2025.
    - «inelastic supply in high-pressure areas». Subida «more broad-based».
    - Recomienda retirar los topes tras tres años, condicionar las zonas tensionadas a medidas de oferta y aplicar medidas sobre el prestatario (párr. 22 y 33).
15. **BCE, J. Gareis, «The fundamental drivers of recent developments in euro area housing investment»**, *Economic Bulletin* 1/2026, recuadro 4 (17-02-2026). https://ecb.europa.eu/press/economic-bulletin/focus/2026/html/ecb.ebbox202601_04~ff6f689474.en.html. Leído. En España, la inversión residencial está unos 10 puntos por encima de 2022T1 en 2025T3. El ajuste de la oferta llega después de la demanda.
16. **MIVAU, Observatorio de Vivienda y Suelo, boletín anual 2024** (4-07-2025). https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/vivienda-agenda-urbana/Documents/2025/040725-ObservatoriodeviviendaysueloBoletnanual24.pdf.
    - Leído parcialmente: sin el capítulo de suelo.
    - 100.980 terminadas en 2024 (p. 4); 97.837 certificados (p. 12).
    - Suelo transado: 2.496 ha y 176 €/m² (p. 4).
    - Madrid y Barcelona, el 25,5 % de las terminadas libres (p. 10).
17. **MIVAU (Secretaría de Estado), capacidad de «hasta 2,4 millones» de viviendas en 1.069 sectores** (25-03-2026). No leído en el original: solo la prensa (brainsre.news). Unas 490.000 en suelo urbano consolidado y unas 250.000 en desarrollo activo.
