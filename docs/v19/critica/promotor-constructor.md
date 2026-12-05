# Crítica · promotor-constructor

Las cuentas de la parte IV bis son útiles, pero suponen que la producción salta a 2-3 veces en 2026 y aplican a un coste sin suelo un umbral pensado para un coste con suelo: el año de cierre es optimista y «por debajo del coste» no significa lo que dice el texto.

## Hallazgos

1. [ALTA] La producción no puede saltar a 2, 2,5 o 3 veces en 2026: hay un retardo de varios años.
   - Qué dice: K4 (docs/v19/decisiones.md) y la tabla de P1 (output/v19/informe.md) suponen producción constante de 167.401-251.102 viviendas al año desde 2026.
   - Por qué falla: lo que se termina en 2026-2027 ya está visado o en obra. El proyecto mide 3,2 años entre inicio y fin de obra (output/v17/auditoria/filas/mas_oferta.md), sin licencia ni planeamiento; la licencia suma de 8 a 16 meses de retraso en grandes municipios (ASPRIMA y EY, 18-05-2020, https://www.ey.com/es_es/newsroom/2020/05/el-retraso-en-la-concesion-de-licencias-de-obra-nueva-tiene-un-sobrecoste-medio-para-el-comprador-de-casi-13-000-euros-por-vivienda; sectorial) y la gestión de suelo no finalista, años. Los visados de 2025 fueron 139.016 (Brainsre, 02-03-2026, https://brainsre.news/?p=288670; no leído en el original): techo de lo terminable en 2027-2028, unas 1,7 veces 83.700.
   - Qué lo zanjaría: visados e iniciadas como cota superior de las terminadas a dos o tres años.
   - Propuesta: sustituir el salto por una rampa (2026-2028 acotado por los visados; después, un crecimiento anual explícito) y publicar ambos años de cierre. El cierre «en 2038» con el triple probablemente pasaría a después de 2040.

2. [ALTA] El umbral de 1,25 de Glaeser y Gyourko se aplica a un coste distinto del suyo.
   - Qué dice: K3 y la parte IV bis, punto 2: coste sin suelo = ejecución × 1,15 × 1,15; umbral «de Glaeser y Gyourko (2018)» de 1,25.
   - Por qué falla: en el original (NBER w23833, https://www.nber.org/papers/w23833.pdf) el coste mínimo incluye el suelo: (suelo + construcción) × 1,17, con suelo de no más del 20 % de la suma; unas 1,46 veces la construcción, frente a 1,32 en el estudio. Y su banda 0,75-1,25 es «precio no distinto del coste»: «por debajo» es menos de 0,75. Reescalado a su coste, Valencia (0,95) quedaría en 0,86 y Tarragona (0,90) en 0,81: banda de normalidad, no «por debajo del coste».
   - Qué lo zanjaría: reclasificar con la definición original.
   - Propuesta: o se adopta la definición del original o se retira la atribución del umbral. Cambiar «por debajo del coste con cualquier supuesto» por «por debajo del coste de reposición sin suelo (calibración propia)».

3. [ALTA] La partida de ejecución no está definida y los recargos se quedan cortos.
   - Qué dice: K3, ejecución de 1.100 a 1.645 €/m² con el techo de APCE Cataluña 2025 (fuente secundaria).
   - Por qué falla: no se sabe si 1.644,78 €/m² es ejecución material o por contrata (que añade gastos generales y beneficio industrial), ni sobre qué m². La nota de Merca2 citada no lo aclara. Otras fuentes dan cifras por contrata parecidas al suelo del rango, no al techo: UVE Valoraciones, 1.105 €/m² en 2025 para plurifamiliares en municipios de más de 50.000 habitantes (Brainsre, 18-02-2026, https://brainsre.news/coste-de-construccion-sube-un-4-2025-32-2020/; no leído en el original); IVE, ACR y UVE convergen en 1.100-1.130 €/m² construido por contrata en la Comunitat Valenciana (Cos-Gayón, Cátedra Observatorio de la Vivienda UPV, 2026, https://observa.webs.upv.es/wp-content/uploads/2026/08/Informe_impacto_costes_construccion_en_VPP_GVA.pdf). Y el 15 % de «honorarios, licencias y tributos» tiene que cubrir proyecto y dirección, ICIO y tasas, seguro decenal, control técnico, notaría, registro, AJD, comercialización y gastos financieros; un margen del 15 % sobre coste es un 13 % sobre ventas. Los dos sesgos pueden compensarse en parte; el estudio no lo sabe.
   - Qué lo zanjaría: el estudio original de APCE y una cuenta tipo de promoción con fuente (IVE, serie PEC).
   - Propuesta: fijar la base (por contrata, €/m² construido) y separar recargos blandos, financieros y margen sobre ventas.

4. [ALTA] El valor tasado medio no es el precio al que se vendería la obra nueva.
   - Qué dice: el estudio reconoce que el valor tasado mezcla nueva y usada y que la obra nueva se tasa más alta (límite de P1).
   - Por qué falla: el sesgo es de composición. En una provincia barata la media la arrastran pueblos con vivienda antigua donde nadie construiría; las promociones se hacen en la capital y la costa. Y el m² de tasación y el de coste deben ser el mismo: con 1 m² útil = 1,30 m² construido (conversión de la UPV), un desajuste mueve el cociente un 30 %.
   - Qué lo zanjaría: valor tasado de vivienda libre de hasta dos años de antigüedad (MIVAU; comprobar su desagregación territorial) y la superficie de referencia de cada serie.
   - Propuesta: cociente con valor de obra nueva en los municipios con visados; retirar de las provincias la frase «no se resolvería solo construyendo», que la media no sostiene.

5. [MEDIA] Necesidad no es demanda que paga: falta decir quién construye cada vivienda.
   - Qué dice: P1 cierra la brecha con «producción» sin tenencia ni promotor.
   - Por qué falla: el banco financia al promotor con preventas y donde el precio cubre coste y suelo. Donde el cociente es menor que uno, la producción adicional solo puede ser pública, protegida con ayuda o de alquiler con rentabilidad baja.
   - Qué lo zanjaría y propuesta: desdoblar el escenario de 2,5-3 veces en libre (zonas con cociente mayor que uno) y protegida o pública, con su coste fiscal como orden de magnitud.

6. [MEDIA] La vivienda protegida depende de módulos que no cubren el coste.
   - Qué dice: la producción incluye altas protegidas (V17), sin comentar su viabilidad.
   - Por qué falla: en la Comunitat Valenciana el precio máximo estuvo congelado en 1.212,80 €/m² útil de 2013 a 2023 y pasó a 2.400 en 2024; según la UPV, aun así la promoción era viable en unos 40 municipios y los costes subieron después (fuente citada en el hallazgo 3). Las reservas de suelo para protegida (Ley 12/2023, https://www.boe.es/eli/es/l/2023/05/24/12) bajan el valor residual del suelo si el módulo no cubre el coste.
   - Qué lo zanjaría y propuesta: módulo vigente frente a coste por contrata en cada comunidad.

7. [MEDIA] La mano de obra se mide con todo el sector y sin rehabilitación.
   - Qué dice: parte IV, 1.498 miles de ocupados y 0,05 viviendas terminadas por ocupado en 2025.
   - Por qué falla: incluye obra civil y rehabilitación, que hoy pesan más que en 2007, y deforma la productividad residencial. La CNC habla de unos 700.000 trabajadores que faltan (Merca2, 20-01-2025, https://www.merca2.es/2025/01/20/la-escasez-de-mano-de-obra-en-el-sector-de-la-construccion-agrava-la-crisis-de-la-vivienda-segun-la-cnc-2119541/; sectorial, sin método publicado).
   - Propuesta: ocupados de la CNAE 41 (edificación) y oficios de la 43 por separado, con edad media; tratar la cifra de la CNC como afirmación sectorial, no como dato.

8. [MEDIA] La industrialización no cambia el calendario a corto plazo.
   - Qué dice: el documento no la trata.
   - Evidencia: el caso de la UPF (Bastida y Piqué, abril de 2025, https://www.bsm.upf.edu/documents/2025-upf-bsm-impactos-construccion-industrializada-es.pdf) da un ahorro del 2,68 % del presupuesto por contrata y plazos de obra un 20-50 % menores según las empresas; barreras: financiación por certificaciones de obra, pocos proveedores, escala mínima. No acorta suelo ni licencia.
   - Propuesta: decirlo en un párrafo; no usarla para justificar el triple.

9. [MEDIA] «¿Se agota el suelo?»: la respuesta es suelo finalista en los polos, y el suelo no es un coste fijo.
   - Qué dice: parte IV, «Suelo»: solo el potencial del Banco de España para seis áreas y Barcelona a 0,39 de la necesidad.
   - Por qué falla: quien compra suelo no ve escasez de hectáreas, sino de suelo finalista donde hay empleo. El suelo se valora por el método residual (Orden ECO/805/2003): precio esperado menos costes y margen; absorbe las subidas de precio, y por eso medir con un coste sin suelo es correcto, pero hay que explicarlo. El suelo «se agota» en un mercado cuando el finalista restante, a la densidad permitida, es menor que la demanda a diez años y transformar más tarda más que ese plazo.
   - Propuesta: definirlo así en la parte IV bis y medirlo por área funcional cuando haya SIU; hasta entonces, el estudio solo puede responder en Barcelona.

10. [BAJA] Reposición muy baja.
   - Qué dice: 6.941 viviendas al año (v5.1), un 0,03 % del parque.
   - Por qué falla: quien construye ve más obsolescencia; el calendario es sensible a ello.
   - Propuesta: sensibilidad con 0,1-0,3 % (ya usada en V17) en P1.

## Lo que el estudio no ve desde mi función
- El coste y las condiciones de la financiación promotora, que deciden qué se inicia.
- La capacidad empresarial: el triple exige más promotoras y constructoras con balance y avales, no solo más obreros.
- Los impuestos de la compra de obra nueva (IVA y AJD), que separan precio pagado y valor tasado.

## Qué está bien (máximo 5 líneas)
- Medir escasez con coste sin suelo es coherente con el método residual.
- Rotular todo como C4 y no restar las viviendas liberadas por envejecimiento es correcto.
- Publicar el rango de coste y el recuento municipal es mejor que una cifra única.
