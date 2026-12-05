# Crítica · econometrista
Las cuentas de la parte IV bis están bien hechas, pero se publican con más precisión y firmeza de las que admiten. Tres problemas: no cuadran con las partes III y IV, leen datos sellados en V15 y V16, y la «divergencia» del empleo depende de la ventana elegida.

Rehíce src/v19/umbral_concentracion.py en /tmp, sin escribir en el repositorio, y salen las mismas 30 cifras. Las cifras de sensibilidad que doy abajo son mías.

## Hallazgos
1. [ALTA] Tres cifras de producción necesaria en el mismo documento, sin conciliar.
   - Qué dice el estudio. Para cerrar la brecha a 1-1-2036 hacen falta 286.894 viviendas al año según la parte IV bis (V19-P1-PROD-CIERRE-2036). La parte IV (V17) da 223.045 en diez años y la parte III (v5.1), 210 mil al año en 2026-2035.
   - Por qué engaña. Cada cifra usa supuestos distintos y el texto no lo dice:
     - Atraso inicial: V19 usa A = 1.078.995, que incluye la emancipación retrasada (A2 = 315.017). V17 usa 705.778.
     - Hogares nuevos: V17 los reparte por igual en 15 años (145.603 al año). V19 sigue el perfil del INE, que pone más al principio (172.054 al año en 2026-2035).
     - Componentes: V19 deja fuera la vacancia friccional (V = 58.674), las vacías movilizables (M) y la cartera en obra (K), que N10 de v5.1 sí incluye.
     Consecuencia: con el triple de la producción actual, la parte IV bis cierra en 2038; con los supuestos de la parte IV, antes de 2036.
   - Propuesta. Una tabla puente con los pasos 223.045 → 286.894 → 210 mil, cada uno atribuido a un componente. Elegir una cifra de referencia. Incluir V en la condición de cierre.

2. [ALTA] Lectura de datos sellados en V15 y V16.
   - Qué dice el estudio (K2). Solo aplica excluir_sellados_v6().
   - Por qué falla.
     - docs/v18/sellado_v18.json fija el tope de entrenamiento en 2024 para ocupados_epa|provincia|A y valor_tasado|provincia|A (vienen de V15 y V16; evaluate_v15 sigue pendiente). V19 lee 2025 de las dos series.
     - El fichero municipal no trae código INE. Crucé por nombre 202 de los 223 municipios: 43 están en bloques de V15 o V16 (por ejemplo, Paterna, Getxo, Estepona y Torrevieja).
     - El control 5 de check_v17 solo busca la cadena «excluir_sellados_v6(» en el código, así que no detecta esta fuga.
   - Propuesta. Pasar las lecturas por sellado.filtrar() o cortar en 2024. Si se mantiene 2025, declararlo en decisiones.md. Añadir códigos INE al fichero municipal.

3. [ALTA] «Convergencia beta» mal nombrada; la divergencia es cíclica y frágil.
   - Qué dice el estudio. Pendiente de 0,39 en 2014-2025 (IC95 de 0,21 a 0,58), leída como divergencia. Añade que la concentración no muestra tendencia a corregirse.
   - Por qué engaña.
     - Regresar el crecimiento del empleo sobre su tamaño es un contraste de Gibrat; la convergencia beta se define sobre niveles por habitante.
     - La pendiente cambia con la ventana: 2014-2020, 0,08 (IC −0,24 a 0,41); 2008-2013, −0,60; 2007-2019, −0,14; 2002-2025, 0,13 (IC −0,06 a 0,31). Ponderada por el empleo inicial, 0,28 con un IC que incluye el cero.
     - Las provincias grandes amplifican el ciclo. La cuota de las cinco pasa del 28,9 % en 2002 al 30,0 % en 2025.
     - El error de muestreo de la EPA en log(E0) sesga la pendiente hacia la convergencia; HC3 no lo recoge.
     - Lo robusto es la cuota del aumento del empleo: con 3 provincias, 22,3 → 23,4 → 26,0 %; con 10, 40,5 → 41,7 → 44,8 %.
   - Propuesta. Llamarla «crecimiento según el tamaño» y publicar la pendiente de ciclo completo y la ponderada. Escribir «sube en las expansiones y baja en las recesiones; un punto en 23 años».

4. [ALTA] La incertidumbre del calendario no se propaga.
   - Qué dice el estudio. Cierre con el triple en 2038 (2037-2040). El rango solo varía el atraso inicial.
   - Por qué engaña.
     - La parte III da a la proyección del INE un rango (1,31-1,77 millones, C2); V19 la trata como dato («OF»).
     - Con ΔH ±20 % y la reposición multiplicada por 1, 3 o 5, el cierre va de 2036 a después de 2041. La reposición (6.941 al año, en torno al 0,03 % del parque) es mínima.
     - V19-P1-ANIO-FLUJO-BAJO-ACTUAL = 2040 depende de un margen de 579 viviendas (83.121 frente a 83.700). Con la reposición doble o un 5 % menos de producción, el año desaparece.
     - Dar la brecha a la unidad (2.111.645) es falsa precisión.
   - Propuesta. Una rejilla ΔH × R × A. Redondear a decenas de miles. Retirar 2040 o rotularlo «indeterminado».

5. [ALTA] Lenguaje causal en C4.
   - Qué dice el estudio. «Construir solo alivia donde…»; «la dificultad de acceso no procede de la escasez física»; producir más «añade viviendas vacías».
   - Por qué falla. Son afirmaciones de efecto que salen de un cociente calibrado y de una identidad contable, y contradicen la parte I («no permite concluir» la magnitud en el precio).
   - Propuesta. Escribir en términos del cociente, por ejemplo: «el valor tasado medio está por debajo del coste calibrado».

6. [MEDIA] Calibración K3 y umbral de 1,25.
   - Por qué falla.
     - Según recuerdo, Glaeser y Gyourko (2018, Journal of Economic Perspectives 32(1), DOI 10.1257/jep.32.1.3) incluyen en el coste mínimo una parte normal de suelo; hay que comprobarlo en el original. Si es así, aplicar 1,25 a un coste sin suelo es casi exigir solo «precio = coste completo».
     - No se dice si los 1.645 €/m² de APCE son presupuesto de ejecución material o de contrata. En el segundo caso, los honorarios se cuentan dos veces.
     - El coste es igual en todas las provincias, de modo que la clasificación solo ordena por precio.
     - El valor tasado mezcla obra nueva y usada.
   - Propuesta. Usar el valor tasado de vivienda de hasta dos años de antigüedad (MIVAU), el valor residual del suelo (valor tasado menos coste) y una variante sin el margen del promotor.

7. [MEDIA] La disimilitud no tiene referencia de ruido.
   - Qué dice el estudio. 15,7 % entre el reparto del empleo nuevo y el de la vivienda nueva.
   - Por qué engaña. El empleo nuevo de 2021-2023 frente al de 2023-2025 ya da 27,8 %, y el empleo en niveles de 2021 frente a la vivienda nueva da 14,4 %. La cifra no se distingue del ruido de la EPA provincial ni de un reparto proporcional al tamaño. El índice de Duncan está sesgado al alza con recuentos pequeños.
   - Propuesta. Bootstrap con los coeficientes de variación provinciales del INE, o retirar la cifra.

8. [MEDIA] Cinco provincias con más déficit, elegidas por el resultado.
   - Qué dice el estudio. Reunieron el 48,5 % de los hogares nuevos en 2021-2025, y el INE proyecta el 52,1 % y el 50,3 %.
   - Por qué engaña. El déficit es hogares nuevos menos producción, así que se eligen por hogares nuevos. Además son las más grandes (39,3 % del stock de hogares en 2026). Faltan esa referencia de tamaño y la regresión a la media.
   - Propuesta. Comparar la cuota de los hogares nuevos con la cuota del stock. Las cinco de más empleo, en cambio, son las mismas con 2002, 2014 o 2019 como año base.

9. [MEDIA] Sin Registry ni control de falsos descubrimientos.
   - Qué dice el estudio. V19 prueba dos regresiones y varias ventanas, cortes y costes, todo a posteriori. resultado.json lleva p_ajustado: null y nada se registra en src/econ_utils.py.
   - Propuesta. Registrar las especificaciones, aplicar Holm a las dos pendientes y publicar la rejilla del punto 3.

10. [MEDIA] Cruces por nombre, no por código INE (regla V7).
    - Qué dice el estudio. Usa kn() y ALIAS_PROV, que contiene erratas («cordaba», «valladodid»).
    - Propuesta. Cruzar por código INE y comprobar con asserts que no se pierden filas.

11. [BAJA] Erratas.
    - «5 de 41 provincias»: con dato de valor tasado son 39. Afecta a la parte IV bis y al resumen.
    - fecha_dato = 2026-07-01 en todas las cifras V19.
    - V19-P2-CUOTA-HOGARES-TOP5-DEFICIT presenta como mínimo y máximo dos referencias heterogéneas, que se leerán como un rango.

12. [BAJA] La ruptura de la EPA de 2021 no altera el resultado.
    - En 2021T1 la cuota de las cinco salta 0,08 puntos, menos que la desviación típica de las variaciones trimestrales (0,19). Decirlo en una línea.

## Lo que el estudio no ve desde mi función
- El suelo. El calendario no tiene restricción de suelo y el criterio de precio, al usar un coste sin suelo, no puede detectar que el suelo se agote. El indicador pertinente para la pregunta del autor es el valor residual del suelo por municipio y su evolución, cruzado con el suelo vacante del Sistema de Información Urbana del MIVAU (no consultado).
- La demanda que no forma hogares (segunda residencia, vivienda turística, compradores no residentes) absorbe producción y no está en ΔH.
- La cuenta nacional traslada implícitamente viviendas entre provincias, aunque K4 lo excluye. El cierre nacional puede coincidir con atrasos abiertos en Barcelona, Valencia o Alicante.

## Qué está bien (máximo 5 líneas)
- La identidad contable y los incrementos anuales del INE están bien calculados; reproduje las 30 cifras.
- Se respeta la regla de v5.1: no se restan las viviendas liberadas por envejecimiento.
- Se declaran la exclusión de Madrid y el sesgo que introduce.
- La cuota del aumento del empleo es robusta al número de provincias elegido.
- El coste se publica con su rango y rotulado como juicio experto.
