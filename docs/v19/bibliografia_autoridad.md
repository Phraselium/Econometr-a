# V19 · Bibliografía y publicaciones por autoridad y nivel (a posteriori)

Fecha de comprobación: 2026-12-05. Amplía docs/literatura.md y las 181 fichas de docs/v18/bib/ con las fuentes que responden a las
preguntas de V19: cuándo deja de ser construir la solución, si el empleo y la demanda se concentran en pocas zonas y cuándo terminaría
ese desequilibrio. No sustituye a esas fichas: las referencias que ya estaban se citan aquí solo si son necesarias para V19.

**Cómo está ordenada.** Primero por **autoridad** (quién lo firma y qué control tiene) y, dentro de cada bloque, por **nivel**
(internacional, europeo, nacional, regional) y por fecha. La autoridad no sustituye a la evidencia: un documento oficial puede dar
una cifra sin diseño que la respalde, y se dice cuando ocurre.

| Autoridad | Qué es | Cómo se usa en V19 |
|---|---|---|
| A. Estadística oficial | INE, MIVAU, Eurostat: datos con metodología publicada | Datos de entrada (C1 si dos fuentes coinciden) |
| B. Bancos centrales y supervisores | Banco de España, BCE | Diagnóstico y cifras de documento, citadas como tales |
| C. Organismos internacionales y europeos | FMI, OCDE, Comisión Europea, Consejo de la UE | Diagnóstico y recomendaciones; sin diseño propio salvo que se indique |
| D. Administraciones e instituciones públicas españolas | Ministerios, Defensor del Pueblo, AIReF | Marco normativo y diagnóstico |
| E. Literatura académica revisada por pares | Revistas con revisión externa | Mecanismos y magnitudes (VERIFICADA solo con DOI en Crossref y cuartil) |
| F. Documentos de trabajo | NBER, documentos ocasionales y de trabajo de bancos centrales | Mecanismos; sin revisión externa completa |
| G. Centros de análisis | Fedea, Funcas, IVIE, servicios de estudios bancarios | Contexto; no se usan sus cifras como hechos |
| H. Fuentes sectoriales | Patronales, tasadoras, portales | Solo calibración rotulada como juicio experto |

**Estado de verificación.** Crossref no es accesible desde el entorno de esta ampliación (proxy 403, 2026-12-05). Por eso ninguna
referencia nueva puede marcarse VERIFICADA con la regla del proyecto (DOI en Crossref y cuartil Scimago): las nuevas van como
**NO VERIFICADA (URL comprobada)**, con el DOI que muestra la editorial cuando se vio. Las que ya estaban verificadas en V18 lo indican.
Ninguna cifra se ha completado de memoria: donde no se leyó el original, la ficha no da cifras.

---

## A. Estadística oficial

### Nacional
1. **INE (2026). Proyección de Hogares 2026-2041** (tabla 54562, nota de prensa del 17-06-2026). https://www.ine.es/dyngs/Prensa/es/PROH20262041.htm. Hogares a 1-1-2026: 19.759.349; a 1-1-2041: 21.943.397 (cifras de documento recogidas en src/v5/b1_run.py). *Uso en V19:* senda anual de hogares por provincia (P1, P3). La proyección prolonga las tendencias demográficas recientes y no reacciona a precios ni a vivienda disponible.
2. **INE. Encuesta de Población Activa, ocupados por provincia** (tabla 65345; 2002T1-2026T2). *Uso:* concentración del empleo (P2).
3. **MIVAU. Valor tasado medio de la vivienda libre** (tablas 35101000 y 35103500, Boletín Online). *Uso:* precio frente a coste por provincia y municipio de más de 25.000 habitantes (P1).
4. **MIVAU. Viviendas iniciadas y terminadas; Catastro, altas** (vía V17 D3). *Uso:* producción por provincia (P1).

## B. Bancos centrales y supervisores

### Europeo
5. **Battistini, N., Baumann, A., Gareis, J. y Rusinova, D. (2026). «Has housing regained its allure? Insights from a new survey-based housing Sharpe ratio».** BCE, *Economic Bulletin* 8/2025, recuadro 5 (14-01-2026). https://www.ecb.europa.eu/press/economic-bulletin/focus/2026/html/ecb.ebbox202508_05~c2d1a140ee.en.html. NO VERIFICADA (URL comprobada). *Uso:* contexto de demanda de inversión residencial en la zona del euro; no trata la oferta ni España.

### Nacional (Banco de España)
6. **Banco de España (2026). *Informe Anual 2025*, capítulo 2: «Retos del mercado de la vivienda: problemas de acceso y restricciones de oferta»** (18-06-2026). https://www.bde.es/f/webbe/SES/Secciones/Publicaciones/PublicacionesAnuales/InformesAnuales/25/InfAnual_2025_Breve.pdf (resumen). Ya en docs/literatura.md: déficit de unas 750.000 viviendas en 2021-2025 y elasticidad de la oferta a largo plazo en torno a 0,45 (cap. 2, pp. 155-157). Resumen leído en esta ampliación: la oferta nueva «se mantiene sistemáticamente por debajo de la demanda»; subidas concentradas en las grandes áreas urbanas; restricciones de suelo, ejecución, productividad, tamaño empresarial y mano de obra; «la rigidez de la oferta de vivienda en España es un problema estructural». *Uso:* referencia principal de P1 y P2.
7. **Núñez, S. (2026). Intervención pública del subgobernador del Banco de España, 3-07-2026.** https://www.bde.es/f/webbe/GAP/Secciones/SalaPrensa/IntervencionesPublicas/Subgobernador/Arc/IIPP-2026-07-03-nunez-es-or.pdf. El esfuerzo medio de los hogares en alquiler supera el 25 % de su renta neta y un tercio está en sobresfuerzo; recomienda reformar la regulación del suelo, agilizar el planeamiento, rehabilitar, movilizar vacías y transporte metropolitano; las medidas de demanda, temporales y vigiladas donde la oferta es inelástica. *Uso:* qué palancas acompañan a construir (P1).
8. **Khametshin, D., López Rodríguez, D. y Pérez García, L. (2024). «El mercado del alquiler de vivienda residencial en España: evolución reciente, determinantes e indicadores de esfuerzo».** Banco de España, Documentos Ocasionales 2432 (octubre de 2024). https://repositorio.bde.es/bitstream/123456789/37872/1/do2432.pdf. Terminadas estabilizadas en torno a 90.000 al año desde 2021 frente a más de 275.000 hogares netos al año en 2022-2023; el crecimiento de la población 2014-2022 se concentró en un 60 % en las periferias de las áreas urbanas y en un 32,5 % en sus centros (7,5 % en el resto); relación negativa entre el suelo potencialmente disponible y la subida del alquiler en las grandes ciudades. *Uso:* concentración de la demanda (P2) y suelo (P1).
9. **Gutiérrez Chacón, E., Moral-Benito, E. y Ramos Magdaleno, R. (2020). «Tendencias recientes de la población en las áreas rurales y urbanas de España».** Banco de España, Documentos Ocasionales 2027 (18-11-2020). https://www.bde.es/wbe/es/publicaciones/analisis-economico-investigacion/documentos-ocasionales/tendencias-recientes-poblacion-aeras-rurales-y-urbanas-espana.html. La población urbana pasó del 65 % al más del 87 % entre 1950 y 2018; las áreas rurales dentro de áreas urbanas funcionales ganan población. *Uso:* la concentración es una tendencia larga (P3).
10. **Banco de España (2024). *Informe Anual 2023*, capítulo 4 (vivienda).** https://repositorio.bde.es/bitstream/123456789/36492/1/InfAnual_2023_Cap4.pdf. Primera estimación del Banco de un déficit de unas 600.000 viviendas hasta 2025 (cifra de prensa; el original no se ha releído en V19). *Uso:* serie de estimaciones oficiales del déficit.

## C. Organismos internacionales y europeos

### Internacional
11. **FMI (2025). *Spain: 2025 Article IV Consultation*, declaración final de la misión (10-04-2025) y comunicado del Directorio (05-06-2025).** https://www.imf.org/en/news/articles/2025/04/10/mcs-041025-spain-staff-concluding-statement-of-the-2025-article-iv-mission. NO VERIFICADA en su contenido de vivienda (no se leyó el texto). *Uso:* referencia de nivel internacional pendiente de lectura.
12. **Biljanovska, N. y Valderrama, L. (2026). «The Case for Borrower-Based Macroprudential Measures in Spain».** FMI, Selected Issues Paper SIP/2026/055 (Country Report 26/103, junio de 2026). https://www.imf.org/-/media/files/publications/selected-issues-papers/2026/english/sipea2026055.pdf. Subidas especialmente intensas «in large urban areas and touristic regions where supply is more rigid»; préstamos con LTV > 80 % del 9 % (2023) al 16 % (2025T2). *Uso:* la rigidez de la oferta como rasgo local (P2); riesgo financiero de la demanda en zonas rígidas.
13. **OCDE (2021). *Brick by Brick: Building Better Housing Policies*; y (2023) *Brick by Brick (Volume 2)*** (6-06-2023; DOI 10.1787/e91cb19d-en; corregido en V19.1, antes «2024»). https://www.oecd.org/en/publications/brick-by-brick_b453b043-en ; https://www.oecd.org/en/publications/brick-by-brick-volume-2_e91cb19d-en.html. NO VERIFICADA en cifras (no se leyó el texto en V19). *Uso:* marco comparado de respuesta de la oferta y movilidad residencial.
14. **OCDE (2025). *OECD Economic Surveys: Spain 2025*** (noviembre de 2025). https://www.oecd.org/en/publications/oecd-economic-surveys-spain-2025_abc5c435-en. El resumen ejecutivo no trata la vivienda; se cita como referencia de política general.

### Europeo
15. **Comisión Europea (2025). Informe sobre España del Semestre Europeo y recomendaciones específicas** (paquete de primavera, 04-06-2025). https://reforms-investments.ec.europa.eu/european-semester-your-country/european-semester-documents-spain_en. Según la prensa que lo resume (Ara, 04-06-2025), estima un déficit de unas 600.000 viviendas, un parque social del 1,5 % y recomienda liberar suelo público y aprobar la reforma del suelo. NO VERIFICADA (cifras de prensa; el original no se ha leído). *Uso:* contraste europeo del déficit.
16. **Comisión Europea. «Housing and the European Semester»** (portal de vivienda de la Comisión). https://housing.ec.europa.eu/european-affordable-housing-plan/housing-european-semester_en. *Uso:* marco del Plan Europeo de Vivienda Asequible.

## D. Administraciones e instituciones públicas españolas

17. **Defensor del Pueblo (2026). *El problema del acceso y disfrute de la vivienda en España*** (noviembre de 2026). https://www.defensordelpueblo.es/wp-content/uploads/2026/11/EL-PROBLEMA-DEL-ACCESO-Y-DISFRUTE-DE-LA-VIVIENDA-EN-ESPANA.pdf. NO VERIFICADA en su contenido (no leído). *Uso:* diagnóstico institucional reciente, pendiente de lectura.
18. **AIReF.** No se ha encontrado una evaluación de la AIReF dedicada a la política de vivienda a 2026-12-05 (búsqueda sin resultado específico). Se deja constancia para no atribuirle conclusiones.

## E. Literatura académica revisada por pares

### Precio frente a coste: cuándo construir alivia el precio
19. **Glaeser, E. y Gyourko, J. (2018). «The Economic Implications of Housing Supply».** *Journal of Economic Perspectives* 32(1), 3-30. DOI 10.1257/jep.32.1.3 (sin consulta a Crossref). Ya en docs/literatura.md. Criterio que usa V19: el precio por encima de 1,25 veces el coste mínimo de producción indica oferta restringida; por debajo del coste, construir no es rentable y la vivienda existente se deprecia. VERIFICADA (DOI en Crossref; Q1, aproximación SJR 2025; V19.2).
20. **Glaeser, E. y Gyourko, J. (2005). «Urban Decline and Durable Housing».** *Journal of Political Economy* 113(2). Ya en docs/literatura.md: en 1990 cerca del 60 % de las viviendas unifamiliares en propiedad de las ciudades centrales del Medio Oeste valían menos que su coste de construcción. *Uso:* la oferta es elástica al alza y rígida a la baja (P1).
21. **Saiz, A. (2010). «The Geographic Determinants of Housing Supply».** *Quarterly Journal of Economics* 125(3). DOI 10.1162/qjec.2010.125.3.1253, en la caché de Crossref de V18 (docs/v18/bib/crossref_cache.json). VERIFICADA (Q1, aproximación SJR 2025; V19.2). *Uso:* la elasticidad es menor donde el suelo es escaso.
22. **Mense, A. (2025).** VERIFICADA según el documento final (parte IV; ficha en docs/v18/bib, E6): −0,192 de elasticidad del alquiler respecto a la oferta nueva cercana. *Uso:* orden de magnitud de lo que alivia construir en el alquiler (parte IV).

### Concentración del empleo, movilidad y vivienda
23. **Hsieh, C.-T. y Moretti, E. (2019). «Housing Constraints and Spatial Misallocation».** *American Economic Journal: Macroeconomics* 11(2), 1-39. DOI 10.1257/mac.20170388. VERIFICADA (DOI en Crossref; Q1, aproximación SJR 2025; V19.2). *Uso:* las restricciones de vivienda en las ciudades más productivas impiden que el empleo se desplace hacia ellas y reducen el crecimiento agregado; marco de P2.
24. **Ganong, P. y Shoag, D. (2017). «Why Has Regional Income Convergence in the U.S. Declined?».** *Journal of Urban Economics* 102, 76-90. NO VERIFICADA (URL comprobada: https://econpapers.repec.org/RePEc:eee:juecon:v:102:y:2017:i:c:p:76-90). Citado en docs/v18/bib. *Uso:* cuando el precio de la vivienda sube en las zonas ricas, la migración hacia ellas se frena y la convergencia regional se detiene; marco de P3.
25. **Diamond, R. (2016). «The Determinants and Welfare Implications of US Workers' Diverging Location Choices by Skill: 1980-2000».** *American Economic Review* 106(3). NO VERIFICADA (sin consulta en V19). *Uso:* concentración de la demanda cualificada en pocas ciudades y su efecto sobre los precios locales.
26. **Duranton, G. y Puga, D. (2023). «Urban Growth and Its Aggregate Implications».** *Econometrica* 91(6). NO VERIFICADA (sin consulta en V19). *Uso:* crecimiento de las ciudades con costes de congestión y oferta de vivienda; por qué la concentración no se corrige sola.

### España
27. **Garcia-López, M.-À., Jofre-Monseny, J., Martínez-Mazza, R. y Segú, M. (2020).** *Journal of Urban Economics*. Ficha en docs/v18/bib (E1), con su estado de verificación.
28. **González, L. y Ortega, F. (2013).** *Journal of Regional Science* 53(1), 37-59. Ficha en docs/v18/bib (E3), con su estado de verificación.

## F. Documentos de trabajo

29. **Hsieh y Moretti (2015), NBER WP 21154; Glaeser y Gyourko (2017), NBER WP 23833; Ganong y Shoag (2017), NBER WP 23609.** Versiones de trabajo de 23, 19 y 24; se citan solo las publicadas.
30. **de la Fuente, Á. (2019). «La dinámica territorial de la renta en España, 1955-2016: una primera aproximación».** Fedea, Estudios sobre la Economía Española 2019/14. https://documentos.fedea.net/pubs/eee/eee2019-14.pdf. La dispersión de la renta regional se redujo a la mitad en 1955-1980 y después se estabilizó; tras 1980 los pesos de población de las macrorregiones se mantienen aproximadamente estables. *Uso:* la concentración actual no es una tendencia de convergencia en marcha (P3).

## G. Centros de análisis
31. **Funcas (2026). *Políticas de vivienda en Europa*** (febrero de 2026). https://www.funcas.es/wp-content/uploads/2026/02/Politicas-de-vivienda-en-EuropaWEB.pdf. No leído en V19. *Uso:* comparación de políticas.
32. **CaixaBank Research (2025-2026). «La escasez de vivienda nueva sigue tensionando el mercado residencial en España».** https://www.caixabankresearch.com/es/analisis-sectorial/inmobiliario/escasez-vivienda-nueva-sigue-tensionando-mercado-residencial-espana. No leído en V19. *Uso:* contexto.

## H. Fuentes sectoriales (solo calibración)
33. **APCE (2026). Estudio de costes de construcción 2025 (Cataluña),** difundido por idealista y recogido por Merca2 (21-07-2026), https://www.merca2.es/2026/07/21/coste-construir-vivienda-espana-subida-25-2421492/. Edificio plurifamiliar: 1.644,78 €/m² (+2,7 %); unifamiliar estándar: 1.385,01 €/m²; +25,1 % desde 2019. NO VERIFICADA (fuente secundaria; el estudio original no se ha leído). *Uso:* techo del coste de ejecución de la calibración de P1 (decisión K3).
34. **Sociedad de Tasación (2025).** La vivienda nueva se tasa en torno a un 43 % por encima de la usada (Forbes, 2025; fuente secundaria). NO VERIFICADA. *Uso:* advertencia de que el valor tasado medio infravalora el precio de la obra nueva (límite de P1).

## Qué falta leer (tarea del autor o de una sesión con acceso)
- Texto completo del capítulo 2 del Informe Anual 2025 del Banco de España (desglose territorial del déficit y senda futura).
- Informe sobre España del Semestre Europeo 2025 y 2026 (original, no la prensa).
- *Brick by Brick* (OCDE) y el Article IV 2025 y 2026 del FMI: párrafos sobre vivienda.
- Defensor del Pueblo (2026).
- Comprobación en Scimago (cuartil) de todas las referencias con DOI; Crossref hecho en V19.2 (abajo). Diamond (2016) y Duranton y Puga (2023) siguen sin DOI comprobado.


## Fuentes añadidas tras el panel crítico (V19.1, 2026-12-05)

Leídas por el panel crítico (docs/v19/critica/) salvo donde se indica. Todas NO VERIFICADA en Crossref (proxy 403). Correcciones a la lista anterior: *Brick by Brick* volumen 2 es de 2023; el informe sobre España de la Comisión de 2025 (ref. 15) se ha leído en el original («a housing deficit of approximately 600 000 units», p. 4, con la cifra del Banco de España de 2024); la ref. 18 (AIReF) queda pendiente de comprobar si sus revisiones del gasto sobre beneficios fiscales cubren la vivienda.

**A. Estadística oficial y registros**
20. **MIVAU, Observatorio de Vivienda y Suelo, boletín anual 2024** (4-07-2025). 100.980 viviendas terminadas en 2024 (p. 4); 97.837 certificados de fin de obra (p. 12). Leído parcialmente. *Uso:* base de producción alternativa (K10).
21. **MIVAU, precio medio del suelo urbano** (Boletín Online, tabla 36400500) y **Catastro, solares por municipio** (data/raw/mivau_v2_suelo.csv; data/raw/v4/catastro_solares_municipios.csv.gz). *Uso:* P4.
22. **MITECO (2018). *Perfil Ambiental de España 2017*, capítulo de suelo.** https://www.miteco.gob.es/es/calidad-y-evaluacion-ambiental/publicaciones/02_05_suelo_pae2017_tcm30-498085.pdf. Parcelas urbanas en torno al 2 % del territorio (Catastro, territorio común). *Uso:* límite físico (P4).

**B. Bancos centrales**
23. **Banco de España, *Informe Anual 2025*, cap. 2, epígrafe de suelo y recuadro 2.1** (18-06-2026). Unos 7 millones de viviendas potenciales en el planeamiento (Sistema de Información Urbana); 1,1 millones en las seis grandes áreas (16 % del total, con el 36 % de los hogares) y unas 320.000 en sus capitales; ejecución del suelo previsto entre el 28 % (Sevilla) y el 46 % (Zaragoza); densificar añadiría unas 500.000 viviendas, con un máximo teórico de 1-1,2 millones. El recuadro 2.1 muestra que el precio medio por metro cuadrado infravalora la subida en las grandes áreas por composición. Lectura de V17 y del panel. *Uso:* P4 y límites del criterio de precio.
24. **BCE, Gareis, J. (2026). «The fundamental drivers of recent developments in euro area housing investment».** *Economic Bulletin* 1/2026, recuadro 4. Leído. *Uso:* el ajuste de la oferta llega después de la demanda.

**C. Organismos internacionales y europeos**
25. **FMI (2026). *Spain: 2026 Article IV*, declaración (20-03-2026) e informe del personal (CR 26/102).** Leídos la declaración y el capítulo 1. Subida «more broad-based», oferta inelástica en las zonas de presión. *Uso:* límites del criterio de precio.
26. **Comisión Europea (2026). *2026 Country Report – Spain*, SWD(2026) 209**, y **Consejo de la UE, Recomendación sobre España** (DO C/2026/3922). Leídos (parte 1). Escasez en áreas urbanas, islas y costa; «limited availability of buildable land». *Uso:* P4.
27. **Comisión Europea (2025). *European Affordable Housing Plan*, COM(2025) 1025**, y **JRC (2025). *Housing investment needs in the EU*.** Leídos. El JRC sitúa casi el 70 % de la escasez española en cinco áreas metropolitanas. *Uso:* P2 y P4.

**D. Instituciones españolas**
28. **CNMC (2026). *Estudio sobre el suelo y la vivienda*, E/CNMC/001/25** (29-06-2026). https://www.cnmc.es/sites/default/files/6658260.pdf. El proceso urbanizador y edificatorio puede durar de 10 a 15 años, con frecuentes nulidades de planes. *Uso:* plazo del suelo (P4, K9).
29. **Texto refundido de la Ley de Aguas, art. 25.4**, y **Sistema Nacional de Cartografía de Zonas Inundables (MITECO).** Norma y cartografía oficiales; no se han cruzado con los datos del proyecto. *Uso:* límites no económicos (P4).

**E. Literatura revisada y documentos de trabajo**
30. **Glaeser, E. y Gyourko, J. (2017). «The Economic Implications of Housing Supply».** NBER Working Paper 23833. https://www.nber.org/papers/w23833.pdf. Leído por el panel: coste mínimo = (construcción + suelo) × 1,17, con el suelo en el 20 % de la suma; banda 0,75-1,25 = precio no distinto del coste. *Uso:* criterio de precio (K8).
31. **García-Montalvo, J. y Raya, J. M. (2018). «Constraints on LTV as a macroprudential tool: a precautionary tale».** *Oxford Economic Papers* 70(3). Sesgo al alza de las tasaciones antes de 2008. *Uso:* límite del valor tasado. Cuartil no verificado.
32. **Ezquiaga, I. (2025). «Los suelos vacantes y la sombra del legado de la crisis bancaria».** *Investigaciones de Funcas* (junio de 2025). https://www.funcas.es/wp-content/uploads/2025/06/Los-suelos-vacantes-y-la-sombra-del-legado-de-la-crisis-bancaria.pdf. Unos 6,8 millones de viviendas en suelo en transformación (SIU 2023). *Uso:* P4.

**H. Sectoriales (calibración del coste)**
33. **UVE Valoraciones (2026), IVE y Cátedra Observatorio de la Vivienda UPV (Cos-Gayón, 2026).** Construcción por contrata del plurifamiliar en torno a 1.100-1.130 €/m² construido en 2025 (municipios grandes y Comunitat Valenciana). UVE, solo por la prensa (no leído en el original). *Uso:* extremo bajo del coste (K8).
34. **KPMG (2025). Informe sobre la financiación del sector promotor** (noviembre de 2025). Saldo de crédito promotor de unos 25.000 millones en 2024, según el panel. *Uso:* límite de financiación (parte IV bis, apartado 6).

**No leídas en el original (solo prensa), citadas con esa marca:** Pla Director Urbanístic metropolità de Barcelona (aprobación inicial, 10-02-2026; unas 220.000 viviendas hasta 2050); MIVAU, capacidad de «hasta 2,4 millones» de viviendas en 1.069 sectores (25-03-2026); Banco de España, IEF de otoño de 2026.


## Verificación en Crossref (V19.2, 2026-12-05)

Consulta hecha desde el ordenador del autor (Crossref no es accesible desde la nube): 164 DOI del proyecto (docs/literatura.md y este fichero),
detalle en docs/v19/verificacion_referencias.csv. **162 existen en Crossref** con título, revista y año coincidentes; **2 no**:
10.2307/4615733 (Holm 1979; ya anotado como verificación parcial en docs/literatura.md) y 10.12842/mesval_dt2022_05 (MESVAL DT 05/2022;
ya anotado como no verificado). Scimago devolvió 403 a la consulta automática: **ningún cuartil se ha podido comprobar**.

Estado que resulta para las referencias de este fichero con DOI: Glaeser y Gyourko (2018, ref. 19), Saiz (2010, ref. 21), Hsieh y Moretti
(2019, ref. 23) y *Brick by Brick* vol. 2 (OCDE 2023, ref. 13): **DOI verificado en Crossref; cuartil no verificado**. Con la regla del
proyecto (DOI y cuartil) ninguna pasa todavía a VERIFICADA. Pendiente del autor: anotar a mano el cuartil SJR de cada revista en la columna
cuartil_sjr del CSV.

**Cuartiles (decisiones del autor, 2026-12-05).** Primero se eligió el cuartil Scimago del año de publicación; después, para no
descargar 20 tablas más, el autor aceptó usar el SJR 2025 como aproximación rotulada cuando falta la tabla del año. src/v19/cuartiles.py
rellena la columna cuartil_sjr desde data/raw/v19/referencias/scimago_cuartiles_referencias.csv (tablas SJR 2021-2025). Resultado sobre
164 DOI: 144 con cuartil (133 Q1, 10 Q2 y 1 Q3), de ellos 32 con el SJR de su año y 112 con el SJR 2025 como aproximación; 11 sin ISSN en
Crossref, 7 de revistas no indexadas en SJR 2025 y 2 DOI inexistentes, todos «cuartil no verificado». Con la regla del proyecto (DOI en
Crossref y cuartil), Glaeser y Gyourko (2018, ref. 19), Saiz (2010, ref. 21) y Hsieh y Moretti (2019, ref. 23) pasan a **VERIFICADA
(cuartil: aproximación SJR 2025)**; *Brick by Brick* vol. 2 (ref. 13) sigue con DOI verificado y sin cuartil (no es una revista).

## Publicaciones nuevas incorporadas (K30, 2026-12-05)

Búsqueda de publicaciones de 2026 que no estaban en docs/literatura.md, docs/v18/bib ni este fichero. Todas **NO VERIFICADA (URL
comprobada)**: Crossref no es accesible desde la nube. Ninguna cifra suya entra en cifras_clave; el informe ejecutivo las cita en texto.

**B. Banco de España**
35. **Banco de España (2026). *Informe de Estabilidad Financiera, otoño de 2026*, cap. 1** (datos hasta el 18-11-2026), pp. 19-21.
    https://www.bde.es/f/webbe/Secciones/Publicaciones/InformesBoletinesRevistas/InformesEstabilidadFinancera/26/IEF_2026_2_Cap1.pdf.
    Precio de compraventa +12,2 % nominal y +8,7 % real interanual en 2026T2; 38 % de los municipios con subidas reales > 10 %; subidas
    más concentradas que en el auge previo a 2008; obra nueva muy por debajo de la formación neta de hogares; LTP 76,9, LTV 67,1, LTI 4,3
    y LSTI 23,5 en 2026 (máximos históricos 106,3, 71,2, 5,7 y 35,1); riesgo inmobiliario para la estabilidad financiera contenido; no da
    una cifra de sobrevaloración. Son datos posteriores al tope de sellado de V18 (2026T2 incluido; publicados después de la etiqueta):
    se citan como documento, no entran en ningún modelo. *Uso:* página de crédito del informe ejecutivo (misma lectura).

**D. Instituciones españolas**
36. **Defensor del Pueblo (2026). *La efectividad del derecho a una vivienda digna y adecuada. Un problema social crítico*** (3-11-2026;
    35 recomendaciones). https://www.defensordelpueblo.es/wp-content/uploads/2026/11/Informe_Derecho_Vivienda.pdf. Leídas la presentación,
    la introducción y el inicio del cap. II (hasta la p. 47); las recomendaciones (desde la p. 309) no se han leído. Cifras de documento con
    fuente secundaria (OVS, CJE, BdE): vivienda social 3,3 % de los hogares; 5,7 millones de viviendas protegidas en 1962-2020, la mayoría
    ya descalificadas; unas 13.000 protegidas iniciadas al año desde 2021. Sustituye a la ref. 17 (no leída). *Uso:* tabla de medidas
    (recomendación de ampliar el parque público y protegido, sin estimación de efectos).

**F. Documentos de trabajo**
37. **Nguyen, H., Arulrajhan, A., Pizzinelli, C. y Shibata, I. (2026). «The Impact of House Prices on Internal Migration: Case of Spain».**
    FMI, WP/2026/065. https://ideas.repec.org/p/imf/imfwpa/2026-065.html. Gravedad entre provincias 2007-2023, precio instrumentado con un
    Bartik de llegadas de extranjeros: +10 % de precio en destino, −4 % de llegadas; +10 % en origen, +2,8 % de salidas; el alquiler pesa
    más que la compra. *Uso:* concentración (P2) y mecanismo de Hsieh y Moretti en España. *Límite:* usa la inmigración como desplazador de
    la demanda, igual que E3 de V18; si la exclusión del instrumento falla en E3, la duda se traslada.
38. **Pérez García, L. (2026). «Effectiveness of Rent Controls: Evidence from Spain».** arXiv 2602.08631 (9-02-2026). Ya tenía ficha en
    docs/v18/bib/topes/perezgarcia2026.md; se cita ahora en el informe ejecutivo. Cataluña 2024: menos contratos, moderación de la renta
    menos robusta; el autor advierte de límites de datos. *Límite:* sin revisión por pares.
39. **Hidalgo, A. y Velázquez, F. J. (2026). «The economic impacts of short-term rentals and regulations: A literature review».** Fedea,
    DT 2026/02 (17-02-2026). https://documentos.fedea.net/documento/dt2026-02/texto. Revisión sistemática PRISMA (429 trabajos): las
    viviendas de uso turístico elevan precios y, casi siempre, alquileres, con efectos concentrados cerca de los núcleos turísticos y en
    oferta inelástica; inquilinos con los costes y propietarios con las ganancias; la regulación desplaza actividad a zonas menos reguladas.
    *Uso:* página de factores (turismo).
40. **Páscoa, J., Peralta, S. y Pereira dos Santos, J. (2026). «Touristification and the Unequal Incidence of Housing Shocks: Evidence from
    Tax Records».** IZA DP 18666. https://docs.iza.org/dp18666.pdf. Lisboa y Oporto, no España. *Uso:* límite declarado: el proyecto no mide
    la incidencia distributiva (quién gana y quién pierde) del turismo; la evidencia portuguesa sugiere que es muy desigual.

**Limitaciones que añade esta revisión.** (1) La incidencia distributiva de la vivienda turística y de los topes no se ha medido en España
con datos administrativos (refs. 39-40). (2) El canal vivienda → movilidad interior (ref. 37) no está en los diseños de V18. (3) Los datos de
2026T3 del Banco de España (ref. 35) son posteriores al corte y no se han contrastado con los modelos.
