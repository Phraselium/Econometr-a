# Crítica · financiador-bancario

La parte IV bis cuenta viviendas y hogares, pero no cuenta el dinero: el escenario del triple no está contrastado con la financiación disponible, el criterio de precio descansa en una tasación cuyo sesgo histórico está documentado, y el calendario no ve el riesgo de sobreoferta que su propia tabla implica después del cierre.

## Hallazgos

1. [ALTA] El escenario «el triple» no tiene una prueba de financiabilidad.
   - Qué dice el estudio: parte IV y IV bis (output/v19/informe.md, P1): 251.102 viviendas al año cerrarían la brecha en 2038; la capacidad se mide solo en ocupados (parte IV, «Capacidad»). No hay una línea sobre crédito promotor, capital ni preventas.
   - Por qué falla: una promoción se financia contra suelo, preventas y fondos propios; la producción no responde a la necesidad, sino al crédito que se concede. Orden de magnitud (cuenta mía, ilustrativa): con 100 m² construidos por vivienda, un supuesto, y el coste central de K3 sin margen (1.375 × 1,15 €/m²), el triple supone unos 40.000 millones de euros al año de coste de obra sin suelo. KPMG sitúa el saldo de crédito bancario al promotor en unos 25.000 millones en 2024, frente a 29.000 en 2018 («I Observatorio de la financiación del sector promotor», KPMG, noviembre de 2025, https://kpmg.com/es/es/informes-publicaciones/2025/11/i-observatorio-financiacion-sector-promotor.html). Con ciclos de obra de dos a tres años, el triple exigiría multiplicar ese saldo. El Banco de España describe la financiación a construcción e inmobiliario como recuperándose «desde niveles próximos a mínimos históricos» (IEF primavera 2026, https://www.bde.es/wbe/p/b248c7ed1b52e910VgnVCM100000dec89783RCRD/webbe/GAP/informacion-embargada/20260514_IEF_Primavera2026.pdf).
   - Qué lo zanjaría: saldo y flujo de crédito a promoción (Banco de España), superficie media visada y un supuesto de préstamo sobre coste (LTC).
   - Propuesta: añadir a la parte IV un límite «financiación»: crédito promotor necesario por escenario frente al saldo actual (LTC y m² como juicio experto), y decir que el triple exige una expansión del crédito que los indicadores macroprudenciales están hechos para señalar.

2. [ALTA] Los dos criterios de la parte IV bis no se cruzan: el triple nacional choca con el criterio de precio.
   - Qué dice el estudio: el calendario nacional supone producción constante triple; el criterio de precio sitúa 32 de 41 provincias por debajo del coste central y solo 5 por encima de 1,25 veces.
   - Por qué falla: el banco financia contra el valor tasado del terminado; donde no cubre el coste, no hay préstamo. Producción a precio de mercado solo es financiable en las provincias y municipios con cociente holgado; el triple nacional reparte de hecho producción donde el estudio dice que no es rentable, salvo que la promueva o garantice el sector público.
   - Propuesta: un escenario «triple financiable» que limite la producción de mercado a los municipios con cociente > 1 (o > 1,25) y marque el resto como «producción que requiere financiación o garantía pública». Separar en el texto «brecha que cierra el mercado» y «brecha que solo cierra la promoción pública o protegida».

3. [ALTA] Riesgo de sobreoferta: el calendario implica una caída brusca de la producción tras el cierre.
   - Qué dice el estudio: «producir más que eso solo añade viviendas vacías» (parte IV bis, punto 1); los hogares nuevos bajan a 463.511 en 2036-2040, unos 93.000 al año más 6.941 de reposición.
   - Por qué puede engañar: con el triple, la producción pasaría de unas 251.000 a unas 100.000 viviendas al año en torno a 2038, una caída de cerca del 60 %. Esa es la forma del ajuste de 2008: obra iniciada con dos o tres años de antelación, señal de cierre que llega tarde, stock sin vender en zonas donde se construyó sin demanda y préstamos promotor dudosos. La proyección del INE puede sobrestimar hogares si cambia la inmigración, y el error es asimétrico: el exceso se paga en balances; el defecto, en precios.
   - Qué lo zanjaría: calendario con migración baja y stock sin vender si los hogares quedan un 20 % por debajo.
   - Propuesta: sustituir la regla «producción constante hasta el cierre» por una senda que converja a la formación de hogares, y añadir un párrafo «riesgo de sobreoferta» con el stock de vivienda nueva sin vender (Ministerio, estimación anual) como indicador de alerta.

4. [MEDIA] El valor tasado como precio: sesgo de tasación sin tratar.
   - Qué dice el estudio: K3 y P1 usan el valor tasado de 2025 y advierten solo de la mezcla de obra nueva y usada (prima del 43 %, Sociedad de Tasación, NO VERIFICADA).
   - Por qué falla: la tasación es un valor hipotecario (Orden ECO/805/2003), no un precio de transacción, y su sesgo cambia con el ciclo. García-Montalvo y Raya (2018), «Constraints on LTV as a macroprudential tool: a precautionary tale», Oxford Economic Papers 70(3), 821-845 (https://ideas.repec.org/a/oup/oxecpp/v70y2018i3p821-845..html), documentan que antes de 2008 las tasadoras ligadas a bancos inflaban tasaciones para cumplir los límites de LTV. Hoy el sesgo puede tener el signo contrario; el cociente lo hereda.
   - Qué lo zanjaría: repetir el cociente con el precio por m² de Notariado o Registradores.
   - Propuesta: publicar el cociente con ambas medidas.

5. [MEDIA] El coste de reposición omite el coste financiero y el suelo.
   - Qué dice el estudio: K3: ejecución × 1,15 (honorarios, licencias, tributos) × 1,15 (margen).
   - Por qué falla: falta el coste financiero de dos o tres años de obra: KPMG (misma fuente) da del 11 al 15 % esperado en la deuda alternativa frente a un 4 % aproximado en la bancaria. Sin suelo, el criterio dice si el suelo tiene valor residual positivo, no si la promoción es viable.
   - Propuesta: añadir un tramo de coste financiero (bancario y alternativo) a K3 y renombrar el criterio como «valor residual del suelo positivo».

6. [MEDIA] Basilea y preventas: el canal de capital no aparece.
   - Qué dice el estudio: nada sobre capital bancario.
   - Por qué falta: el reglamento CRR3 (Reglamento (UE) 2024/1623, art. 126 bis) pondera al 150 % las exposiciones de adquisición de suelo, promoción y construcción (ADC), con un 100 % para la promoción residencial si hay preventas con anticipos sustanciales o fondos propios significativos (lectura propia del reglamento, no leído en el original en esta sesión). Por eso se exigen preventas: la producción queda anclada a la demanda solvente previa. El colchón anticíclico sube al 1 % desde octubre de 2026 (Banco de España, IEF otoño 2025, https://www.bde.es/f/webbe/Secciones/Publicaciones/InformesBoletinesRevistas/InformesEstabilidadFinancera/25/IEF_2025_2_Cap1.pdf).
   - Propuesta: un párrafo en la parte IV sobre el capital como límite de ritmo.

7. [MEDIA] Medidas macroprudenciales sobre el prestatario y su interacción con «construir».
   - Qué dice el estudio: la parte VII audita ayudas, topes, ITP, oferta, vacías y vivienda pública; no audita límites al LTV o a la renta.
   - Por qué falta: el FMI (Biljanovska y Valderrama, SIP/2026/055, https://www.imf.org/-/media/files/publications/selected-issues-papers/2026/english/sipea2026055.pdf) registra préstamos con LTV > 80 % que pasan del 9 % (2023) al 16 % (2025T2) y propone un límite del 80 %. El estudio da 9,6 % (parte VI): conciliar fuente y fecha. El Banco de España advierte que esos límites reducirían la propiedad y presionarían el alquiler (IEF primavera 2026, tabla 6.2); además restringen las preventas.
   - Propuesta: fila nueva en la parte VII, «Límites al LTV/LTI», con el veredicto en forma de evidencia disponible, y conciliación de la cifra del 9,6 % con la del FMI.

8. [MEDIA] Demanda sin hipoteca e inversores: quién compra lo que se construye.
   - Qué dice el estudio: al menos un 29,9 % de las compras sin hipoteca (parte VI) y 7,6 % de no residentes; la parte IV bis iguala demanda a hogares nuevos.
   - Por qué puede engañar: parte de la obra nueva la compran inversores o compradores al contado. Menos apalancamiento reduce el riesgo sistémico, pero desacopla producción y hogares (segunda residencia, inversión), y un crédito contenido no excluye presión de precio con fondos propios.
   - Propuesta: declarar que el calendario supone que hogares nuevos ocupan toda la producción y dar un rango con un 10-20 % absorbido por segunda residencia o inversión (supuesto rotulado).

## Lo que el estudio no ve desde mi función

- La producción la deciden la preventa, el valor tasado del terminado y el capital, no la necesidad agregada.
- La financiación del suelo es la parte más escasa: los bancos apenas financian suelo no finalista y la deuda alternativa la cubre a coste alto. Ante la pregunta del autor sobre si el suelo se agota, el límite práctico aparece antes que el físico: suelo finalista financiable.
- La sobrevaloración del Banco de España (de 1,1 a 8,5 % a final de 2024, según Ara, 27-05-2025, https://es.ara.cat/economia/inmobiliario/banco-espana-detecta-incremento-sobrevaloracion-precio-vivienda_1_5393242.html; no leído en el original) debería citarse con fecha en la parte VI, junto a la Financial Stability Review del BCE de noviembre de 2025 (https://www.ecb.europa.eu/press/financial-stability-publications/fsr/html/ecb.fsr202511~263b5810d4.en.html; no leída: se agotó el cupo web).

## Qué está bien

- Separa cantidad y precio y rotula el calendario como contable y C4.
- La parte VI distingue nivel de precio y crédito, sin afirmar ni negar una burbuja.
- Declara que la proyección del INE no reacciona a precios y que el valor tasado mezcla nueva y usada.
