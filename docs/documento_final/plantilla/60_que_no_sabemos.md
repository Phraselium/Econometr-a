## Parte IX. Qué no sabemos

### IX.1 Limitaciones generales

- **Capa y evaluación.** Toda cifra V18 es de capa C4 y ninguna ha pasado una evaluación en muestra sellada. Las hipótesis reservadas para la evaluación sellada diferida (E1-A1, E2-A1, E3-A1 a E3-A3, E5-R1 y E6-R2 de V18, y H1 a H5 de V15) se cerraron sin evaluar el 5-12-2026 por decisión del autor al abrir el corte temporal (docs/v19/apertura_corte.json); la evaluación sellada de V15 y V16 se cerró también sin hacer al abrir sus bloques (V19, K37). Son C4 de forma definitiva: con los datos del proyecto, ninguna puede llegar a C3, y una capa superior exigiría un diseño nuevo con datos no vistos. Los episodios históricos (Ley 11/2020, el auge anterior a 2010, Barcelona 2011-2019, las cohortes de obra de 2015-2018 y los cambios del ITP) no pueden llegar a C3 con la definición actual de capas.
- **Pre-registro interno.** El plan y la adenda no tienen sello de tiempo externo, y casi todos los factores se habían estimado antes con estos datos: las réplicas no son primeras miradas. Parte de la evidencia de V18 es a posteriori (anexo E).
- **Potencia.** La mayoría de las ampliaciones son NO ESTIMABLES porque la magnitud mínima detectable supera la magnitud de la literatura o el número efectivo de choques es insuficiente. Un resultado NO ESTIMABLE no es un resultado nulo.
- **Literatura.** Muchas fichas son «solo resumen», NO VERIFICADAS o DISCREPANTES (la ficha describe una versión de trabajo y el DOI corresponde a la publicada), y el cuartil de Scimago es el del año de publicación cuando el proyecto tiene la tabla y, si no, el de 2025, rotulado «aproximado» (V19.2; anexo F). La búsqueda sistemática adicional con OpenAlex quedó incompleta por agotarse la cuota, y está pendiente. Las magnitudes de otros países se aplican a España con unidades que no siempre coinciden. Para los tipos de interés (E7) no hay estudios con error típico en la unidad: la literatura da un rango de {{V18-B5-E7:rango}}.
- **Herramientas.** El BVAR, la proyección local con Newey-West, el SVAR con proxy y el metaanálisis bayesiano son NO APTOS en el Monte Carlo, y la herramienta de Honest DiD es apta solo sin desviación de tendencias paralelas. Sus resultados se publican con esa etiqueta.
- **Sellado y muestra.** Las estimaciones V18 publicadas excluyen las comunidades y provincias selladas de v6 (entre ellas Madrid, Baleares y Canarias) y los bloques de V15 y V16: las ciudades con más presión turística y de alquiler no están en su muestra, salvo Barcelona con tres distritos menos. Tras la apertura de diciembre de 2026 (todas las provincias v6 y los bloques de V15 y V16), la reestimación exploratoria de V19 (K31 y K37, parte V.2) las incluye; ya no queda ninguna muestra sin ver.
- **Reestimación de diciembre de 2026 (V19, K31 y K37; exploratoria, C4).** Topes (E2-R1), {{V19-K37-E2-R1:sig}}, sigue SUGESTIVO; grandes tenedores (E10-A1), {{V19-K37-E10-A1:sig}}, ASOCIACIÓN; E6-R1 y E1-R1 pasan a estimarse, ASOCIACIÓN y sin relación detectable. Las cifras V18 de este documento no cambian.
- **Medidas.** El precio se mide con el valor tasado, el IPV por comunidad o el IPVA; el alquiler, con SERPAVI, el IPC de alquiler o los contratos nuevos del Incasòl (solo Cataluña). No son equivalentes.
- **Contabilidad.** Es contabilidad con elasticidades estimadas, sin interacciones ni efectos de equilibrio general, y no una atribución. La variación observada no tiene error. Las diferencias asociadas que proceden de paneles son relativas entre territorios; la versión 1 de la cuenta no las resta de la variación nacional, y la versión 2 (juicio experto) lo hace solo como supuesto escrito, con rangos que proceden de rangos de estudios sin error típico.
- **Réplica ciega.** Solo E2-R1, E8-R1 y E1-R4 tienen réplica ciega; las clases de las demás estimaciones con cifra son provisionales (anexo A.3).
- **Modelos de conjunto.** F1 no predice mejor que el AR(4) fuera de muestra, y los coeficientes de corto plazo de los paneles con PMG no se publican porque suponen una cointegración que no se encuentra (anexo B.11).
- **Fechas del ITP.** Proceden de memorias de Hacienda y no están contrastadas con el BOE.
- **Sin muestra de reserva.** Tras abrir todas las unidades selladas y el corte temporal, el proyecto no tiene ninguna muestra sin ver. Toda afirmación predictiva (F1 frente al AR(4), anexo B.11) y toda especificación nueva son a posteriori; una capa superior exigiría datos posteriores a 2026T3 reservados antes de mirarlos.
- **Criterio de precio frente a coste.** Usa un coste de construcción único para todo el país, una cuota del suelo fija y un margen fijo, de modo que el cociente provincial ordena las provincias casi como su valor tasado. El reparto es sensible: con un coste de 1.100 a 1.645 €/m² y una cuota del suelo del 15 al 30 %, las provincias por encima de 1,25 van de {{V19-P11-BANDA-ALTO-SENS:min_num}} a {{V19-P11-BANDA-ALTO-SENS:max_num}} ({{V19-P11-BANDA-ALTO-SENS:num}} en el central) y las de por debajo de 0,75, de {{V19-P11-BANDA-BAJO-SENS:min_num}} a {{V19-P11-BANDA-BAJO-SENS:max_num}} ({{V19-P11-BANDA-BAJO-SENS:num}}). Falta un coste por provincia de fuente primaria y la cuota del suelo observada; el valor tasado no es el precio de transacción.
- **Concentración del empleo.** La curva de Gibrat y el índice de disimilitud se calculan con la EPA provincial sin bootstrap con su diseño (los microdatos de la EPA no están en el repositorio) ni referencia de ruido; las cuotas de las seis áreas usan las áreas urbanas del Ministerio (AUDES) y no se han repetido con las áreas funcionales de la OCDE ni con las del Banco de España.

### IX.2 Qué falta por factor y qué dato lo resolvería

La tercera columna cita, cuando existe, la tarea correspondiente de docs/v18/tareas_autor.md (resumidas en docs/tareas_autor.md).

| Factor | Qué falta | Dato que lo resolvería |
|---|---|---|
| E1 Turismo | Más barrios con cambio de stock; primera etapa del IV; zonas y fechas de la regulación local | Microdatos de portales; geometría del PEUAT y fechas de moratorias; Inside Airbnb anterior a 2025-12 |
| E2 Topes | Renta anterior, superficie y tipo de contrato; tramo de renta; más trimestres posteriores en las zonas de 2024; desvío a temporada | Microdatos de fianzas con renta anterior y registros de otras comunidades; Registro Único de Arrendamientos |
| E3 Inmigración | Variación suficiente para detectar la magnitud de la literatura; Censo de 1991 y más grupos de origen | Series de nacionalidad más finas por provincia; ventanas más largas con datos posteriores |
| E4 Ayudas | Cualquier estimación propia | Microdatos de beneficiarios del Bono Alquiler Joven y de las ayudas autonómicas |
| E5 Oferta y suelo | Restricciones físicas y de planeamiento; primera etapa del Bartik | Sistema de Información Urbana, modelo digital del terreno, costa y agua; descarga masiva del Catastro |
| E6 Obra nueva | Edificios nuevos fuera de la provincia de València; lluvia de AEMET | Descarga masiva del Catastro; lluvia de AEMET |
| E7 Tipos | Primera etapa fuerte; exposición hipotecaria; saldo de préstamos | Licencia de EA-MPD; Encuesta Financiera de las Familias; saldo de préstamos del Banco de España; compraventas anteriores a 2007 |
| E8 Fiscalidad | Fechas verificadas; recaudación; compraventas por tramo | BOE y diarios autonómicos; compras por tramo de precio (Notariado) |
| E9 No residentes | Series de riesgo de más países de origen; compras por nacionalidad y provincia | Notariado y Registradores por nacionalidad y provincia; autorizaciones de golden visa |
| E10 Grandes tenedores | Serie homogénea de titularidad y entrada por zona | Serie del Catastro por tramo de titular, municipio y año; Panel de Hogares AEAT-IEF |
| E11 Vacías | Calendario del recargo del IBI y del impuesto catalán | Ordenanzas fiscales por municipio; calendario de la Ley catalana de vacías; serie anual de vacancia |
| E12 Vivienda pública | Promociones públicas por municipio y año | MIVAU, CASA 47 y empresas públicas autonómicas, por transparencia |
| F1 a F3 | Cointegración detectable con series más largas | Más años de datos y la Encuesta Financiera de las Familias |

### IX.3 Tareas pendientes del autor

Están en docs/tareas_autor.md: datos que harían estimable lo que hoy no lo es, la verificación de cuartiles y de la búsqueda sistemática y los pasos de la publicación {{proyecto.version_publica}}. Ninguna bloquea este documento.

### IX.4 Qué no cambia

Ninguna cifra publicada cambia de valor ni de capa. No hay parada por contradicción con una conclusión publicada, porque ninguna estimación propia es IDENTIFICADO.
