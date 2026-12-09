## Cómo leer este documento

**Tres etiquetas por cifra.** Cada cifra lleva su capa del proyecto; las de V18 llevan además su clase; y los juicios del autor llevan su grado de confianza.

| Etiqueta | Valores | Qué dice |
|---|---|---|
| Capa del proyecto | C1 hecho (dos fuentes independientes coinciden); C2 cota con supuestos explícitos; C3 efecto con un diseño que supera las pruebas; C3s descomposición con restricciones de signo; C4 exploratorio | Cómo se sabe. Ningún resultado del proyecto alcanza C3. La capa nunca se promueve |
| Clase V18 | IDENTIFICADO, SUGESTIVO, ASOCIACIÓN, NO CONCLUYENTE, NO ESTIMABLE (y, sin clase propia, literatura, diagnóstico o variante, robustez a posteriori) | Qué permite el diseño de una estimación propia. Ninguna es IDENTIFICADO; toda cifra V18 es de capa C4 |
| Confianza (escala del Banco de España) | la evidencia indica; la evidencia sugiere; es compatible con; no permite concluir | Juicio experto del autor sobre el conjunto de la evidencia (literatura y datos propios), como en V17 |

**Cuatro términos.** *Déficit*: viviendas que faltaron en 2021-2025 frente a los hogares formados, {{V19-P7-DEFICIT-2021-2025:num}} ({{V19-P7-DEFICIT-2021-2025:min_num}} a {{V19-P7-DEFICIT-2021-2025:max_num}} según cómo se midan hogares y oferta; C4). La cota de capa C2 de 2021-2024 ({{L3-DEF-2124-SINBAJAS:rango_breve}}) es otra medida y conserva su capa. *Atraso*: el déficit de v5.1, sumado provincia a provincia sin compensar superávits y con bajas estimadas ({{E-B1-A1:num}}), más la emancipación retrasada ({{E-B1-A2:num}}): {{B1-H2:num}} a 1-10-2025, a los que la parte IV bis suma los {{V19-P1-HUECO-HOGARES:num}} hogares formados hasta el 1-1-2026. Como su componente de déficit no compensa superávits provinciales, es mayor que el déficit nacional. *Brecha*: el atraso más los hogares nuevos y la reposición, menos lo que se produce; es lo que se cierra. *Año de cierre*: el año a cuyo 1 de enero la brecha está cerrada.

| Déficit de 2021-2025 en cifras_clave | Hogares | Oferta | Bajas | Cifra |
|---|---|---|---|---|
| V19 (el de «déficit» de este glosario) | EPA y ECP | terminadas libres y protegidas, o Catastro | sin bajas | {{V19-P7-DEFICIT-2021-2025:num}} |
| V19, ECP revisada | ECP revisada (1-1-2021 a 1-1-2026) | terminadas libres y protegidas | sin bajas | {{V19-P7-DEFICIT-ECP-2021-2025:num}} |
| v6.2 (L3), todas las variantes | EPA y ECP | MIVAU y Catastro | sin bajas | {{L3-DEF-2125:num}} |
| v5 (B2), de partida | ECP | MIVAU | bajas 0 | {{B2-H2:num}} |
| v5.1 (T1), con bajas estimadas | ECP | MIVAU, con protegida | estimadas | {{T1-H10:num}} |
| v5.1, componente del atraso (suma provincial) | proyección y Censo | MIVAU y Catastro | estimadas | {{E-B1-A1:num}} |

**Precios reales.** Las cifras en términos reales de este documento y del informe ejecutivo se expresan en euros de 2025, deflactadas con el deflactor del PIB del INE; los índices de la base del proyecto usan 2020 = 100. Las cifras históricas de V8 se publicaron deflactadas con el IPC (2015 = 100) y se conservan así, rotuladas; no se recalculan para no cambiar cifras ya publicadas.

**Juicio experto.** Lo es la columna «mejor estimación» del resumen ejecutivo, la confianza de cada factor y la contabilidad con magnitudes de la literatura de la parte V. Se rotula así cada vez y no es una estimación propia. La regla del proyecto no cambia: sin un diseño que supere las pruebas no hay lenguaje causal, también en el juicio experto.

**Cifras.** Toda cifra sale de output/v5/cifras_clave.csv con su id (en publicacion/cifras_clave.csv, con fuente, periodo, fecha del dato y capa). El generador redondea al presentar; los valores completos están en la tabla. Los puntos porcentuales de la contabilidad (pp) son cien veces la variación del logaritmo del precio o del alquiler real.

**Lo que no hace.** No estima nada nuevo: integra lo publicado en las versiones internas vigentes (déficit y necesidad: v7.1 con v7.2; por qué ha subido: V8; qué causa qué: V9; base y atlas: V10; demografía y titularidad: V12) con lo que añaden V15 a V18. No evalúa partidos ni personas: evalúa afirmaciones e instrumentos.
