# Crítica · hacienda-fiscalidad

El estudio trata los impuestos como un factor más de precio (solo el ITP, E8) y no como una cuña entre coste y precio ni como un coste público, de modo que la parte IV bis y la parte VII comparan vías para cerrar la brecha sin saber cuánto cuestan ni quién las paga.

## Hallazgos

1. [ALTA] La reforma fiscal de la vivienda de otoño de 2026 no está en el documento.
   - Qué dice el estudio: la parte VII audita «ayudas a la demanda (bono joven, avales)» y «rebajar el ITP» con enunciados de V17 (octubre de 2026); no hay ninguna mención al RDL 26/2026 ni al RDL 29/2026 en el repositorio (búsqueda en `*.md` del 2026-12-05).
   - Por qué falla: el RDL 29/2026, de 6 de octubre, convalidado el 12-11-2026, cambia las reducciones del IRPF del arrendador para contratos desde el 1-12-2026 (de 15 a 100 % según la variación de la renta y si es gran tenedor), recupera una deducción estatal del 10 % del alquiler para bases inferiores a 33.007,20 € (máximo 1.163 €), amplía los recargos del IBI a vacías, pasa al IVA del 10 % ciertos alquileres de temporada desde el 1-12-2026 y exime la venta de vacías a entidades públicas hasta 2027. Fuentes: Andersen, «Alerta fiscal: convalidación del RDL 29/2026», noviembre de 2026, https://es.andersen.com/wp-content/uploads/2026/11/Alerta-Fiscal-Andersen-Convalidacion-RDL-29-2026-Medidas-tributarias-1.pdf (fuente secundaria); OCU, «Novedades fiscales en el alquiler», octubre de 2026, https://www.ocu.org/fincas-y-casas/gestion/fiscalidad/analisis/2026/10/cambios-fiscales-en-alquileres (leída en parte, muro de pago); AEAT, boletín informativo del RDL 29/2026, https://sede.agenciatributaria.gob.es/static_files/Sede/Actualidad/Novedades/2026/BOLINFORM_RDL%2029_2026.pdf (no leído en el original).
   - Qué lo zanjaría: el texto del BOE y la memoria de impacto normativo con su coste recaudatorio (dos titulares de prensa lo sitúan en 1.850 y 2.200 millones, https://www.elsaltodiario.com/alquiler/letra-pequena-medidas-fiscales-del-decreto-vivienda-1850-millones-rebajas-impuestos y https://www.democrata.es/vivienda/coste-fiscal-decreto-ley-vivienda-medidas-tributarias/; no leídos en el original, no usar como cifra).
   - Propuesta: fila nueva en la parte VII («deducción estatal del inquilino» y «reducciones del IRPF condicionadas a la renta»), con la regla de traslación de E4 y la nota de que la deducción es permanente, a diferencia del bono.

2. [ALTA] La parte VII no tiene columna de coste público ni de quién lo soporta.
   - Qué dice: «se evalúan instrumentos [...] y no se hacen recomendaciones»; la tabla da veredicto sobre eficacia, no sobre coste.
   - Por qué falla: sin coste, una vía «prometedora» y otra «sin evidencia» parecen comparables a cualquier precio. Las vías difieren: gasto directo (vivienda pública, Plan Estatal 2026-2030), gasto fiscal (IRPF, IVA reducido), pasivo contingente (avales ICO, que solo afloran con impagos, en la fase baja) y recaudación cedida a las comunidades (ITP), cada una en un nivel de gobierno distinto.
   - Qué lo zanjaría: Presupuesto de Beneficios Fiscales de los PGE (memoria por concepto, https://www.sepg.pap.hacienda.gob.es/Presup/PGE2023Proyecto/MaestroDocumentos/PGE-ROM/doc/3/2/7/N_23_A_A_1B_C11_1.PDF, no leído en el original); memorias de beneficios fiscales autonómicas; dotación del Plan Estatal; riesgo vivo de los avales ICO-MIVAU.
   - Propuesta: añadir columnas «naturaleza del coste», «nivel que lo soporta» y «orden de magnitud con fuente», sin juicio de conveniencia.

3. [ALTA] El criterio de precio de la parte IV bis no separa los impuestos de la cuña precio-coste.
   - Qué dice: K3 multiplica la ejecución por 1,15 («honorarios, licencias y tributos») y por 1,15 de margen, y lo compara con el valor tasado (IV bis, punto 2).
   - Por qué falla: (a) el comprador de obra nueva paga además IVA del 10 % y AJD; el de usada, ITP; el estudio no dice si el valor tasado está antes o después de esos impuestos, y el cociente de 1,17 cambia de lectura según la respuesta. (b) El ICIO, las tasas de licencia y la plusvalía no son un 15 % uniforme: dependen de ordenanzas municipales. (c) Las cesiones obligatorias de aprovechamiento lucrativo al municipio (entre el 5 y el 15 %, art. 18 del TRLSRU, RDL 7/2015) y las reservas para vivienda protegida (art. 20) hacen que las viviendas libres financien a las protegidas: el umbral de Glaeser y Gyourko (1,25), calibrado en EE. UU., no incorpora esa subvención cruzada.
   - Qué lo zanjaría: la Orden ECO/805/2003 sobre impuestos en el valor tasado; ordenanzas del ICIO.
   - Propuesta: descomponer el 1,15 en tributos y honorarios; dar el cociente con y sin IVA y AJD; añadir una sensibilidad con cesión del 10-15 % y reserva protegida.

4. [ALTA] La parte IV bis concluye que construir a precio de mercado no cubre el coste en 32 provincias, pero no calcula cuánto costaría cubrirlo con dinero público.
   - Por qué importa: si el precio está por debajo del coste, la oferta nueva solo llega con subvención, vivienda pública o suelo cedido. El estudio ya tiene coste K3, valor tasado y brecha por provincia para una cota contable.
   - Propuesta: C4, contable: subvención mínima = máx(0, coste − valor tasado) × superficie tipo × viviendas de la brecha, por provincia y con el rango de K3; y su suma frente a la dotación anual del Plan Estatal. La brecha de vivienda social de 1,73-1,76 millones (V17) debería ir acompañada del mismo cálculo con el módulo de precio protegido.

5. [MEDIA] E8 (ITP) mide un tipo que no es el tipo efectivo.
   - Qué dice: anexo B.8, «tipo general del ITP por comunidad», fechas «de memorias de Hacienda».
   - Por qué falla: los tipos reducidos (jóvenes, familias numerosas, vivienda protegida) y las bonificaciones cubren una parte de las compras que varía por comunidad; desde el 1-1-2022 la base mínima es el valor de referencia del Catastro (Ley 11/2021), que cambia la presión efectiva sin cambiar el tipo; y el AJD de la hipoteca pasó al prestamista en 2018 (RDL 17/2018). Esos tres cambios contaminan la dosis.
   - Qué lo zanjaría: recaudación del ITP onerosas por comunidad dividida por el valor de las compraventas (tipo efectivo); Las haciendas autonómicas en cifras (https://www.hacienda.gob.es/cdi/sist%20financiacion%20y%20deuda/informaci%C3%B3nccaa/las-haciendas-autonomicas-en-cifras-2023.pdf, no leído en el original).
   - Propuesta: reestimar con el tipo efectivo, o al menos declarar el sesgo en B.8 y en IX.2.

6. [MEDIA] Dependencia de las haciendas territoriales de los ingresos inmobiliarios: ni se mide ni se discute.
   - Datos: el ITP y AJD de las comunidades de régimen común fue de 10.594 millones en 2023 (recaudación real) y de 12.033 en 2022 (de la Fuente, «La evolución de la financiación de las comunidades autónomas de régimen común, 2002-2023», Fedea EEE 2025/32, diciembre de 2025, https://documentos.fedea.net/pubs/eee/2025/eee2025-32.pdf). Con sus series homogéneas, mi cálculo da en torno al 6 % de la financiación homogénea en 2023 y al 11 % en 2002 (cálculo propio, a comprobar).
   - Por qué importa: (a) una rebaja del ITP o una caída de compraventas pesa en la comunidad, no en el Estado; (b) los municipios obtienen ICIO, IBI y plusvalía de la urbanización, lo que crea un incentivo a clasificar suelo en la expansión y a perder ingresos en la contracción; (c) la plusvalía municipal cambió de método tras la STC 182/2021 y el RDL 26/2021.
   - Qué lo zanjaría: Haciendas Locales en cifras 2023 (https://www.hacienda.gob.es/cdi/sgfal/hhll%20en%20cifras/hhll-en-cifras-2023.pdf; no se pudo leer, el servidor no respondió) para la cuota del IBI, ICIO e IIVTNU en los ingresos no financieros municipales, por tamaño de municipio.
   - Propuesta: un recuadro C1 en la parte IV con esas cuotas en 2007 y en el último año, y una frase en IX: el ciclo de la vivienda es también un ciclo de ingresos territoriales.

7. [MEDIA] «¿Se agota el suelo?» tiene una respuesta fiscal que el estudio no da.
   - El suelo urbanizable no se agota solo por geografía: su ritmo depende de quién paga la urbanización, de la monetización de las cesiones y del uso de los patrimonios municipales del suelo, afectos por ley a vivienda protegida. El repositorio no tiene su destino.
   - Propuesta: nota de límite en IV bis; dato pendiente: liquidación de esos patrimonios en la cuenta general de las entidades locales.

8. [MEDIA] La rentabilidad del alquiler y el esfuerzo de la parte VI son brutos de impuestos.
   - No descuenta IRPF del arrendador (reducción variable según la fecha del contrato) ni IBI. Propuesta: variante neta con supuestos explícitos, notando los cambios de 2023 y 2026.

9. [BAJA] El anexo F dice que no hay evaluación de la AIReF sobre vivienda.
   - La AIReF evaluó beneficios fiscales en el Spending Review (fase II, 2019-2020; nota del Gobierno de 2-4-2024 sobre la segunda fase, https://www.hacienda.gob.es/Documentacion/Publico/GabineteMinistro/Notas%20Prensa/2024/CONSEJO-MINISTROS/02-04-24-NP-CM-Segunda-Fase-Spending-Review-AIREF.pdf, no leída). Un artículo de prensa atribuye a los incentivos fiscales al alquiler un coste de unos mil millones al año (https://www.eldiario.es/economia/incentivos-fiscales-alquiler-le-cuestan-espana-mil-millones-ano-benefician-rentas-altas_1_7249320.html; no leído, no usar como cifra).
   - Propuesta: comprobar si alguno de esos estudios cubre las reducciones del IRPF por arrendamiento o el IVA de la vivienda y, si es así, corregir la entrada 18 del anexo F.

## Lo que el estudio no ve desde mi función
- La cuña fiscal total sobre la vivienda nueva (IVA o ITP, AJD, ICIO, tasas, cesiones) frente a la usada, y su efecto en la elección entre construir y comprar usada.
- La asimetría fiscal entre propiedad (renta imputada no gravada) y alquiler en el coste de uso.
- Los regímenes forales (País Vasco y Navarra) tienen otro IRPF y otro ITP; las provincias vascas aparecen en la lista de «precio por encima de 1,25 veces el coste» sin nota fiscal.

## Qué está bien (máximo 5 líneas)
- E8 se rotula ASOCIACIÓN, con su cambio de signo sin 2012-2013 y fechas sin contrastar con el BOE: es honesto.
- La parte VII separa eficacia de conveniencia y no recomienda.
- K3 publica el rango completo y lo llama calibración.
