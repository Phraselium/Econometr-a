# V19 · Cuándo deja de ser construir la solución, concentración territorial y límite del suelo (a posteriori, C4)

Análisis a posteriori, contable y descriptivo, hecho después de ver los datos del proyecto. Capa C4. No estima efectos ni usa lenguaje causal. Las 11 provincias selladas en v6 (entre ellas Madrid) no se leen por debajo del nivel nacional (holdout.excluir_sellados_v6). Revisión V19.1 tras el panel crítico (docs/v19/critica/sintesis.md): EPA y valor tasado hasta 2024 (topes de sellado de V18); municipios de bloques sellados de V15 y V16 fuera.

<a id="p1"></a>
## P1. ¿Cuándo dejaría de ser construir la solución?

**Criterio de cantidad (condición necesaria).** La brecha de stock se cierra cuando la producción acumulada iguala el atraso inicial (déficit 2021-2025 y emancipación retrasada; v5.1) más los hogares nuevos que proyecta el INE y la reposición. Es una identidad contable: no dice qué pasaría con los precios, y la formación de hogares que proyecta el INE no reacciona a los precios.

| Producción objetivo | Viviendas/año | Cierre, desde 2026 (atraso central) | Cierre con rampa | Atraso mínimo (desde 2026) | Atraso máximo (desde 2026) | Central menos vacías (desde 2026) |
|---|---|---|---|---|---|---|
| 1,0 veces la actual | 83.700 | después de 2041 | después de 2041 | después de 2041 | después de 2041 | después de 2041 |
| 1,5 veces la actual | 125.551 | después de 2041 | después de 2041 | después de 2041 | después de 2041 | después de 2041 |
| 2,0 veces la actual | 167.401 | después de 2041 | después de 2041 | después de 2041 | después de 2041 | después de 2041 |
| 2,5 veces la actual | 209.251 | después de 2041 | después de 2041 | después de 2041 | después de 2041 | 2036 |
| 3,0 veces la actual | 251.102 | 2038 | después de 2041 | 2037 | 2040 | 2032 |

Rampa: la producción actual hasta 2027 (lo terminado en esos años ya está visado o en obra) y subida lineal hasta el objetivo en 2031.

Niveles absolutos (la base de producción difiere entre fuentes: 83.700 al año en V17 con fin de obra de 2024-2025; unas 92.000 en 2025 según el Banco de España; 100.980 terminadas en 2024 según el Observatorio de Vivienda y Suelo):

| Producción objetivo (viviendas/año) | Cierre, desde 2026 | Cierre con rampa |
|---|---|---|
| 150.000 | después de 2041 | después de 2041 |
| 200.000 | después de 2041 | después de 2041 |
| 250.000 | 2038 | después de 2041 |
| 300.000 | 2035 | 2039 |

Rejilla de incertidumbre, triple constante (27 combinaciones de hogares x 0,8-1,2, reposición x 1-5 y atraso mínimo a máximo): cierre entre 2034 y después de 2041; 11 combinaciones no cierran antes de 2041.

Rejilla de incertidumbre, triple rampa (27 combinaciones de hogares x 0,8-1,2, reposición x 1-5 y atraso mínimo a máximo): cierre entre 2038 y después de 2041; 21 combinaciones no cierran antes de 2041.

Hogares nuevos proyectados por el INE: 1.024.156 en 2026-2030, 696.381 en 2031-2035 y 463.511 en 2036-2040. Reposición anual (v5.1, central): 6.941. Producción actual (2024-2025, V17): 83.700. El margen entre la producción actual y los hogares nuevos más la reposición en 2040 es de 580 viviendas: el año en que el flujo cae por debajo de la producción actual queda indeterminado.
Producción anual constante que cierra la brecha central: a 1-1-2031, 427.571; a 1-1-2036, 286.894; a 1-1-2041, 224.477.

**Criterio de precio.** Se compara el valor tasado medio de 2024 con el coste mínimo de producción de Glaeser y Gyourko (2018): (construcción + suelo) x 1,17, con el suelo en el 20 % de la suma. Construcción por contrata de 1.100 a 1.645 €/m² (central 1.375; juicio experto). Bandas del original: por debajo de 0,75, claramente por debajo del coste; de 0,75 a 1,25, el precio no es distinto del coste; por encima de 1,25, el precio supera el coste. El valor tasado medio mezcla obra nueva y usada y pueblos con capitales: es una aproximación al precio de la obra nueva.

| Provincia | Atraso central | Producción/año 2021-2025 | Hogares nuevos 2026-2030 | Cierre al ritmo actual | Cierre x2 | Valor tasado (€/m²) | Precio/coste mínimo (central) | Situación |
|---|---|---|---|---|---|---|---|---|
| Barcelona | 132.749 | 9.665 | 113.931 | después de 2041 | después de 2041 | 2.693 | 1,34 | por encima del coste (1,25-2) |
| Valencia/València | 85.623 | 3.772 | 70.667 | después de 2041 | después de 2041 | 1.504 | 0,75 | claramente por debajo del coste (< 0,75) |
| Alicante/Alacant | 68.166 | 4.815 | 71.262 | después de 2041 | después de 2041 | 1.596 | 0,79 | en torno al coste (0,75-1,25) |
| Málaga | 38.388 | 5.878 | 53.082 | después de 2041 | 2038 | 2.423 | 1,20 | en torno al coste (0,75-1,25) |
| Tarragona | 33.278 | 1.038 | 31.390 | después de 2041 | después de 2041 | 1.490 | 0,74 | claramente por debajo del coste (< 0,75) |
| Sevilla | 31.267 | 4.829 | 24.570 | después de 2041 | 2032 | 1.562 | 0,78 | en torno al coste (0,75-1,25) |
| Granada | 25.352 | 1.597 | 21.825 | después de 2041 | después de 2041 | 1.335 | 0,66 | claramente por debajo del coste (< 0,75) |
| Cádiz | 25.168 | 2.125 | 21.331 | después de 2041 | después de 2041 | 1.639 | 0,82 | en torno al coste (0,75-1,25) |
| Almería | 24.977 | 1.114 | 25.049 | después de 2041 | después de 2041 | 1.244 | 0,62 | claramente por debajo del coste (< 0,75) |
| Toledo | 23.147 | 1.406 | 19.549 | después de 2041 | después de 2041 | 974 | 0,48 | claramente por debajo del coste (< 0,75) |
| Castellón/Castelló | 22.854 | 703 | 19.985 | después de 2041 | después de 2041 | 1.169 | 0,58 | claramente por debajo del coste (< 0,75) |
| Girona | 22.807 | 1.482 | 24.716 | después de 2041 | después de 2041 | 1.837 | 0,91 | en torno al coste (0,75-1,25) |
| Coruña, A | 22.140 | 1.233 | 13.624 | después de 2041 | después de 2041 | 1.420 | 0,71 | claramente por debajo del coste (< 0,75) |
| Bizkaia | 18.002 | 2.118 | 13.808 | después de 2041 | 2035 | 2.527 | 1,26 | por encima del coste (1,25-2) |
| Pontevedra | 13.356 | 1.033 | 9.966 | después de 2041 | después de 2041 | 1.487 | 0,74 | claramente por debajo del coste (< 0,75) |
| Córdoba | 11.348 | 1.140 | 7.059 | después de 2041 | 2036 | 1.135 | 0,56 | claramente por debajo del coste (< 0,75) |
| Lleida | 11.186 | 557 | 9.359 | después de 2041 | después de 2041 | 1.124 | 0,56 | claramente por debajo del coste (< 0,75) |
| Badajoz | 11.035 | 651 | 5.778 | después de 2041 | después de 2041 | 925 | 0,46 | claramente por debajo del coste (< 0,75) |
| Huelva | 10.921 | 779 | 10.816 | después de 2041 | después de 2041 | 1.274 | 0,63 | claramente por debajo del coste (< 0,75) |
| Cantabria | 9.444 | 980 | 9.275 | después de 2041 | después de 2041 | 1.655 | 0,82 | en torno al coste (0,75-1,25) |
| Jaén | 9.311 | 599 | 3.319 | después de 2041 | 2039 | 807 | 0,40 | claramente por debajo del coste (< 0,75) |
| Valladolid | 8.649 | 1.254 | 7.014 | después de 2041 | 2033 | 1.337 | 0,66 | claramente por debajo del coste (< 0,75) |
| Gipuzkoa | 7.988 | 1.544 | 9.328 | después de 2041 | 2032 | 2.960 | 1,47 | por encima del coste (1,25-2) |
| Ciudad Real | 7.642 | 859 | 5.600 | después de 2041 | 2036 | 722 | 0,36 | claramente por debajo del coste (< 0,75) |
| Guadalajara | 7.208 | 1.049 | 9.217 | después de 2041 | 2039 | 1.359 | 0,68 | claramente por debajo del coste (< 0,75) |
| Albacete | 6.446 | 740 | 5.706 | después de 2041 | 2038 | 1.011 | 0,50 | claramente por debajo del coste (< 0,75) |
| Araba/Álava | 6.364 | 749 | 7.091 | después de 2041 | 2040 | 2.133 | 1,06 | en torno al coste (0,75-1,25) |
| León | 5.847 | 429 | 2.006 | después de 2041 | 2036 | 902 | 0,45 | claramente por debajo del coste (< 0,75) |
| Burgos | 5.821 | 849 | 5.478 | después de 2041 | 2034 | 1.198 | 0,60 | claramente por debajo del coste (< 0,75) |
| Salamanca | 5.815 | 394 | 2.848 | después de 2041 | 2039 | 1.218 | 0,61 | claramente por debajo del coste (< 0,75) |
| Lugo | 5.258 | 218 | 2.216 | después de 2041 | después de 2041 | 978 | 0,49 | claramente por debajo del coste (< 0,75) |
| Ourense | 4.574 | 212 | 3.340 | después de 2041 | después de 2041 | 955 | 0,47 | claramente por debajo del coste (< 0,75) |
| Cuenca | 3.249 | 323 | 3.006 | después de 2041 | después de 2041 | 789 | 0,39 | claramente por debajo del coste (< 0,75) |
| Segovia | 3.218 | 327 | 2.768 | después de 2041 | después de 2041 | 1.165 | 0,58 | claramente por debajo del coste (< 0,75) |
| Cáceres | 2.656 | 945 | 1.905 | 2031 | 2027 | 862 | 0,43 | claramente por debajo del coste (< 0,75) |
| Ávila | 2.237 | 256 | 1.485 | después de 2041 | 2035 | 939 | 0,47 | claramente por debajo del coste (< 0,75) |
| Ceuta | 1.676 | 48 | 866 | después de 2041 | después de 2041 | — | — | sin dato |
| Melilla | 1.670 | 149 | 1.406 | después de 2041 | después de 2041 | — | — | sin dato |
| Palencia | 1.428 | 252 | -355 | 2030 | 2028 | 946 | 0,47 | claramente por debajo del coste (< 0,75) |
| Zamora | 1.395 | 152 | -116 | 2034 | 2030 | 826 | 0,41 | claramente por debajo del coste (< 0,75) |
| Soria | 517 | 457 | 1.259 | 2028 | 2026 | 962 | 0,48 | claramente por debajo del coste (< 0,75) |

Municipios de más de 25.000 habitantes con dato (provincias no selladas, cruzados por código INE; 43 fuera por estar en bloques sellados de V15 o V16 y 21 sin código): 159. claramente por debajo del coste (< 0,75): 79; en torno al coste (0,75-1,25): 62; por encima del coste (1,25-2): 16; muy por encima del coste (> 2): 2. Detalle en p1_umbral_municipal.csv.
Parte del atraso provincial en provincias por debajo de 0,75: 51,1 %; en provincias por encima de 1,25: 21,5 %.

<a id="p2"></a>
## P2. ¿Hay concentración del empleo y de la demanda?

Cinco provincias no selladas con más empleo en 2014: Barcelona, Valencia/València, Alicante/Alacant, Sevilla, Málaga. Madrid está sellada y no entra en estas cuentas.

| Periodo | Aumento del empleo nacional (miles) | De ello, en las cinco (miles) | Cuota del aumento, cinco (%) | Tres (%) | Diez (%) | Cuota de las cinco en el empleo al inicio (%) |
|---|---|---|---|---|---|---|
| 2002-2007 | 3.789,8 | 1.151,1 | 30,4 | 22,3 | 40,5 | 28,9 |
| 2014-2019 | 2.435,1 | 789,5 | 32,4 | 23,4 | 41,7 | 28,8 |
| 2019-2024 | 1.874,6 | 719,4 | 38,4 | 28,4 | 47,0 | 29,2 |
| 2014-2024 | 4.309,7 | 1.508,9 | 35,0 | 25,6 | 44,0 | 28,8 |

Cuota de esas cinco en el empleo nacional: 28,9 % en 2002, 29,2 % en 2007, 28,8 % en 2014 y 30,0 % en 2024. Sube en las expansiones y baja en las recesiones.

Contraste de Gibrat (crecimiento anual del empleo sobre el log del empleo inicial; MCO y MCP ponderados por el empleo inicial, errores HC3). Pendiente positiva: las provincias con más empleo crecen más. La pendiente cambia con la ventana y el error de muestreo de la EPA en el empleo inicial la sesga hacia valores negativos.

| Ventana | Pendiente (MCO) | IC95 | Pendiente ponderada | IC95 |
|---|---|---|---|---|
| 2002-2007 | 0,449 | -0,060 a 0,957 | 0,081 | -0,494 a 0,656 |
| 2007-2019 | -0,142 | -0,456 a 0,171 | 0,067 | -0,037 a 0,171 |
| 2014-2019 | 0,320 | 0,044 a 0,595 | 0,225 | -0,342 a 0,793 |
| 2014-2024 | 0,379 | 0,207 a 0,551 | 0,333 | -0,165 a 0,831 |
| 2002-2024 | 0,109 | -0,065 a 0,284 | 0,154 | -0,049 a 0,356 |

Índice de disimilitud (parte del total que habría que reubicar para igualar los repartos): empleo nuevo 2021-2024 frente a vivienda nueva 2021-2025, 16,6 %; hogares nuevos frente a vivienda nueva, 15,0 %; empleo nuevo frente a hogares nuevos, 16,3 %. Sin referencia de ruido muestral.

<a id="p3"></a>
## P3. ¿Cuándo terminaría el desequilibrio?

Cinco provincias no selladas con más déficit 2021-2025: Barcelona, Valencia/València, Alicante/Alacant, Tarragona, Málaga. Su cuota en los hogares nuevos fue del 48,5 % en 2021-2025; el INE la proyecta en 52,1 % en 2026-2030, 50,6 % en 2031-2035, 50,3 % en 2036-2040. El INE reparte la inmigración futura con las cuotas provinciales de 2021-2024 y las mantiene: la persistencia de la concentración en la proyección es en parte un supuesto del método, no un resultado.

Lectura: la proyección no fecha el fin del desequilibrio territorial. Depende de dónde se cree el empleo, del transporte y del suelo.

<a id="p4"></a>
## P4. ¿Se agota el suelo?

Viviendas que habría que terminar en 2026-2040 para cerrar la brecha central a 1-1-2041: 3.367.153.
Solares (parcelas urbanas vacantes) en las provincias no selladas de territorio común: 4,6 % entre 2012 y 2026. Solares por cada mil hogares nuevos proyectados en 2026-2040: mediana provincial 1.795 (percentiles 10 y 90: 418 y 21.401). Un solar es una parcela, no un número de viviendas.
Precio del suelo urbano frente al valor tasado (2014-2016 a 2022-2024): el suelo subió más que la vivienda en 22 de 35 provincias no selladas con dato. Es la señal económica de escasez de suelo (la parte del suelo en el precio crece), con una estadística de suelo ruidosa.

| Provincia | Solares 2012 | Solares 2026 | Variación (%) | Solares por mil hogares nuevos | Suelo, variación (%) | Valor tasado, variación (%) |
|---|---|---|---|---|---|---|
| Melilla | 747 | 941 | 26,0 | 312 | — | — |
| Alicante/Alacant | 60.439 | 50.650 | -16,2 | 329 | 36,5 | 22,4 |
| Málaga | 44.470 | 41.159 | -7,4 | 370 | 31,6 | 46,9 |
| Cádiz | 21.652 | 18.788 | -13,2 | 407 | 26,9 | 19,1 |
| Valencia/València | 76.192 | 64.167 | -15,8 | 422 | 15,0 | 29,3 |
| Barcelona | 115.154 | 98.875 | -14,1 | 451 | -15,1 | 33,8 |
| Ceuta | 740 | 818 | 10,5 | 500 | — | — |
| Castellón/Castelló | 33.197 | 26.877 | -19,0 | 562 | -6,2 | 6,4 |
| Almería | 41.447 | 43.125 | 4,0 | 731 | 1,7 | 8,9 |
| Tarragona | 67.472 | 55.340 | -18,0 | 732 | 2,7 | 15,4 |
| Huelva | 17.142 | 17.271 | 0,8 | 746 | -4,0 | 12,6 |
| Sevilla | 51.952 | 42.630 | -17,9 | 811 | 2,7 | 18,5 |
| Girona | 63.125 | 53.348 | -15,5 | 941 | 28,4 | 20,7 |
| Granada | 59.567 | 52.642 | -11,6 | 1.036 | 4,6 | 17,4 |
| Lleida | 22.955 | 21.914 | -4,5 | 1.055 | 7,1 | 7,9 |
| Albacete | 17.190 | 17.737 | 3,2 | 1.376 | 12,5 | 2,7 |
| Toledo | 81.204 | 69.294 | -14,7 | 1.428 | 7,1 | 15,0 |
| Cantabria | 29.675 | 28.699 | -3,3 | 1.448 | — | 6,1 |
| Valladolid | 21.947 | 21.992 | 0,2 | 1.632 | 16,7 | 12,3 |
| Córdoba | 27.218 | 24.682 | -9,3 | 1.959 | 3,5 | -2,1 |
| Ciudad Real | 30.071 | 26.852 | -10,7 | 2.278 | 16,6 | -7,9 |
| Badajoz | 31.754 | 29.537 | -7,0 | 2.672 | 11,5 | 4,0 |
| Guadalajara | 74.275 | 66.735 | -10,2 | 3.032 | 2,9 | 24,1 |
| Burgos | 42.415 | 43.438 | 2,4 | 3.731 | 23,9 | 2,8 |
| Cuenca | 31.521 | 31.399 | -0,4 | 4.922 | 20,8 | -3,2 |
| Segovia | 38.563 | 40.834 | 5,9 | 6.321 | 26,1 | 8,7 |
| Salamanca | 33.715 | 34.499 | 2,3 | 7.375 | 38,7 | 0,4 |
| Cáceres | 27.036 | 25.979 | -3,9 | 7.998 | 34,1 | 1,0 |
| Coruña, A | 201.074 | 221.289 | 10,1 | 8.198 | 39,6 | 12,9 |
| Jaén | 46.151 | 37.091 | -19,6 | 8.742 | 10,8 | -1,7 |
| Ávila | 36.577 | 34.952 | -4,4 | 10.735 | 22,6 | 4,6 |
| Pontevedra | 156.471 | 213.458 | 36,4 | 10.841 | 43,1 | 14,7 |
| Soria | 24.550 | 26.707 | 8,8 | 11.477 | 30,0 | -12,6 |
| Lugo | 41.138 | 77.848 | 89,2 | 21.149 | 14,8 | 12,4 |
| Ourense | 63.541 | 150.628 | 137,1 | 21.989 | -25,8 | -1,0 |
| León | 125.321 | 125.536 | 0,2 | 42.013 | -0,8 | -0,8 |
| Palencia | 19.516 | 21.674 | 11,1 | inf | 15,1 | -8,8 |
| Zamora | 45.822 | 52.590 | 14,8 | inf | 49,1 | -7,8 |

## Límites

- Madrid y las otras diez provincias selladas no se leen; las cifras provinciales cubren 41 provincias (39 con dato de precio). Los totales nacionales sí las incluyen.
- La proyección del INE no reacciona a los precios ni a la vivienda disponible; su caída de hogares nuevos depende sobre todo del supuesto migratorio.
- El coste mínimo es una calibración (juicio experto) con fuentes sectoriales; el valor tasado mezcla obra nueva y usada.
- Nada de este informe es una estimación de un efecto. Capa C4.
