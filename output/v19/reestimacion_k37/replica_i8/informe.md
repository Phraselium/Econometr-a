# Réplica independiente (I8) con la muestra K37 — E1-R4 y E2-R1 (2026-12-07)

C4, a posteriori. Ejecuté las réplicas ciegas de V18 (`src/v18/replica/e1_r4.py`, `src/v18/replica/e2_r1.py`) en un worktree temporal sin `V19_SIN_CORTE`, así que los bloques sellados de V15 y V16 quedan abiertos (muestra K37). No ejecuté `comparar.py`. Criterio I8: diferencia relativa < 5 % del coeficiente y diferencia absoluta menor que un error típico.

| id | K37 (EE) | réplica (EE) | dif. relativa | dif. absoluta | I8 |
|---|---|---|---|---|---|
| V19-K37-E1-R4 | 0,00152 (0,00554) | 0,00115 (0,00537) | 24,5 % | 0,00037 | no (solo el criterio absoluto) |
| V19-K37-E2-R1 | −0,04119 (0,00597) | −0,04065 (0,00575) | 1,3 % | 0,00054 | sí |
| V19-K37-E6-R1 | 0,00973 | — | — | — | sin réplica |

- **E1-R4.** El coeficiente es casi cero, así que la diferencia relativa no informa: la absoluta es 0,07 errores típicos, los dos intervalos incluyen el cero y el TOST de la réplica (δ = 0,05) da equivalencia. La réplica pone 24 secciones en el radio y 71 en el anillo, frente a 25 y 70 en K37 (una sección cambia de grupo); 855 observaciones, 2011-2019, 7 clusters en las dos. Con el criterio literal no cumple I8.
- **E2-R1.** Cumple. La réplica tiene 59 regulados y 111 controles (2.210 observaciones), frente a 59 y 112 (2.223) en K37; 2019T1-2022T1. La edición de Incasòl es la misma que la de K37 (Socrata qww9-bvhh, rowsUpdatedAt 1793610041, sha256 d2562dc8…).
- **E6-R1.** No hay réplica ciega: su clase sigue provisional.

Detalle en `comparacion.json`; salidas de la réplica en `e1_r4/resultado.json` y `e2_r1/resultado.json`.
