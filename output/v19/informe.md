# V19 · Cuándo deja de ser construir la solución, concentración territorial y límite del suelo (a posteriori, C4)

Análisis a posteriori, contable y descriptivo, hecho después de ver los datos del proyecto. Capa C4. No estima efectos ni usa lenguaje causal. Provincias analizadas: las no selladas en v6 más Madrid, abierta por orden del autor (V19.2; docs/v19/aperturas_v6.json). Las otras diez selladas no se leen por debajo del nivel nacional (holdout.excluir_sellados_v6_salvo_abiertas). Revisión V19.1 tras el panel crítico (docs/v19/critica/sintesis.md): EPA y valor tasado hasta 2024 (topes de sellado de V18); municipios de bloques sellados de V15 y V16 fuera.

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
| Madrid | 159.032 | 19.262 | 187.269 | después de 2041 | 2040 | 3.240 | 1,61 | por encima del coste (1,25-2) |
| Barcelona | 132.749 | 9.665 | 113.931 | después de 2041 | después de 2041 | 2.693 | 1,34 | por encima del coste (1,25-2) |
| Valencia/València | 85.623 | 3.772 | 70.667 | después de 2041 | después de 2041 | 1.504 | 0,75 | claramente por debajo del coste (< 0,75) |
| Alicante/Alacant | 68.166 | 4.815 | 71.262 | después de 2041 | después de 2041 | 1.596 | 0,79 | en torno al coste (0,75-1,25) |
| Murcia | 46.842 | 2.412 | 50.373 | después de 2041 | después de 2041 | 1.107 | 0,55 | claramente por debajo del coste (< 0,75) |
| Málaga | 38.388 | 5.878 | 53.082 | después de 2041 | 2038 | 2.423 | 1,20 | en torno al coste (0,75-1,25) |
| Tarragona | 33.278 | 1.038 | 31.390 | después de 2041 | después de 2041 | 1.490 | 0,74 | claramente por debajo del coste (< 0,75) |
| Sevilla | 31.267 | 4.829 | 24.570 | después de 2041 | 2032 | 1.562 | 0,78 | en torno al coste (0,75-1,25) |
| Palmas, Las | 27.257 | 1.545 | 25.902 | después de 2041 | después de 2041 | 1.858 | 0,92 | en torno al coste (0,75-1,25) |
| Balears, Illes | 26.460 | 2.923 | 32.325 | después de 2041 | después de 2041 | 3.167 | 1,57 | por encima del coste (1,25-2) |
| Granada | 25.352 | 1.597 | 21.825 | después de 2041 | después de 2041 | 1.335 | 0,66 | claramente por debajo del coste (< 0,75) |
| Cádiz | 25.168 | 2.125 | 21.331 | después de 2041 | después de 2041 | 1.639 | 0,82 | en torno al coste (0,75-1,25) |
| Almería | 24.977 | 1.114 | 25.049 | después de 2041 | después de 2041 | 1.244 | 0,62 | claramente por debajo del coste (< 0,75) |
| Santa Cruz de Tenerife | 24.017 | 1.243 | 23.390 | después de 2041 | después de 2041 | 1.806 | 0,90 | en torno al coste (0,75-1,25) |
| Toledo | 23.147 | 1.406 | 19.549 | después de 2041 | después de 2041 | 974 | 0,48 | claramente por debajo del coste (< 0,75) |
| Zaragoza | 22.908 | 1.828 | 15.946 | después de 2041 | después de 2041 | 1.530 | 0,76 | en torno al coste (0,75-1,25) |
| Castellón/Castelló | 22.854 | 703 | 19.985 | después de 2041 | después de 2041 | 1.169 | 0,58 | claramente por debajo del coste (< 0,75) |
| Girona | 22.807 | 1.482 | 24.716 | después de 2041 | después de 2041 | 1.837 | 0,91 | en torno al coste (0,75-1,25) |
| Coruña, A | 22.140 | 1.233 | 13.624 | después de 2041 | después de 2041 | 1.420 | 0,71 | claramente por debajo del coste (< 0,75) |
| Bizkaia | 18.002 | 2.118 | 13.808 | después de 2041 | 2035 | 2.527 | 1,26 | por encima del coste (1,25-2) |
| Pontevedra | 13.356 | 1.033 | 9.966 | después de 2041 | después de 2041 | 1.487 | 0,74 | claramente por debajo del coste (< 0,75) |
| Córdoba | 11.348 | 1.140 | 7.059 | después de 2041 | 2036 | 1.135 | 0,56 | claramente por debajo del coste (< 0,75) |
| Lleida | 11.186 | 557 | 9.359 | después de 2041 | después de 2041 | 1.124 | 0,56 | claramente por debajo del coste (< 0,75) |
| Badajoz | 11.035 | 651 | 5.778 | después de 2041 | después de 2041 | 925 | 0,46 | claramente por debajo del coste (< 0,75) |
| Asturias | 11.025 | 1.847 | 8.135 | 2040 | 2031 | 1.418 | 0,71 | claramente por debajo del coste (< 0,75) |
| Huelva | 10.921 | 779 | 10.816 | después de 2041 | después de 2041 | 1.274 | 0,63 | claramente por debajo del coste (< 0,75) |
| Navarra | 10.050 | 2.281 | 15.381 | después de 2041 | 2032 | 1.655 | 0,82 | en torno al coste (0,75-1,25) |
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
| Rioja, La | 5.341 | 816 | 7.189 | después de 2041 | 2039 | 1.232 | 0,61 | claramente por debajo del coste (< 0,75) |
| Lugo | 5.258 | 218 | 2.216 | después de 2041 | después de 2041 | 978 | 0,49 | claramente por debajo del coste (< 0,75) |
| Ourense | 4.574 | 212 | 3.340 | después de 2041 | después de 2041 | 955 | 0,47 | claramente por debajo del coste (< 0,75) |
| Huesca | 4.227 | 471 | 4.132 | después de 2041 | después de 2041 | 1.233 | 0,61 | claramente por debajo del coste (< 0,75) |
| Cuenca | 3.249 | 323 | 3.006 | después de 2041 | después de 2041 | 789 | 0,39 | claramente por debajo del coste (< 0,75) |
| Segovia | 3.218 | 327 | 2.768 | después de 2041 | después de 2041 | 1.165 | 0,58 | claramente por debajo del coste (< 0,75) |
| Cáceres | 2.656 | 945 | 1.905 | 2031 | 2027 | 862 | 0,43 | claramente por debajo del coste (< 0,75) |
| Ávila | 2.237 | 256 | 1.485 | después de 2041 | 2035 | 939 | 0,47 | claramente por debajo del coste (< 0,75) |
| Ceuta | 1.676 | 48 | 866 | después de 2041 | después de 2041 | — | — | sin dato |
| Melilla | 1.670 | 149 | 1.406 | después de 2041 | después de 2041 | — | — | sin dato |
| Teruel | 1.662 | 296 | 1.685 | después de 2041 | 2032 | 864 | 0,43 | claramente por debajo del coste (< 0,75) |
| Palencia | 1.428 | 252 | -355 | 2030 | 2028 | 946 | 0,47 | claramente por debajo del coste (< 0,75) |
| Zamora | 1.395 | 152 | -116 | 2034 | 2030 | 826 | 0,41 | claramente por debajo del coste (< 0,75) |
| Soria | 517 | 457 | 1.259 | 2028 | 2026 | 962 | 0,48 | claramente por debajo del coste (< 0,75) |

Municipios de más de 25.000 habitantes con dato (provincias analizadas, cruzados por código INE; 43 fuera por estar en bloques sellados de V15 o V16 y 21 sin código): 212. claramente por debajo del coste (< 0,75): 99; en torno al coste (0,75-1,25): 84; por encima del coste (1,25-2): 25; muy por encima del coste (> 2): 4. Detalle en p1_umbral_municipal.csv.
Parte del atraso provincial en provincias por debajo de 0,75: 41,4 %; en provincias por encima de 1,25: 32,0 %.

<a id="p2"></a>
## P2. ¿Hay concentración del empleo y de la demanda?

Cinco provincias analizadas con más empleo en 2014: Madrid, Barcelona, Valencia/València, Alicante/Alacant, Sevilla. Madrid, abierta en V19.2, entra en estas cuentas.

| Periodo | Aumento del empleo nacional (miles) | De ello, en las cinco (miles) | Cuota del aumento, cinco (%) | Tres (%) | Diez (%) | Cuota de las cinco en el empleo al inicio (%) |
|---|---|---|---|---|---|---|
| 2002-2007 | 3.789,8 | 1.575,1 | 41,6 | 33,5 | 55,5 | 41,2 |
| 2014-2019 | 2.435,1 | 1.063,0 | 43,7 | 34,3 | 58,4 | 41,3 |
| 2019-2024 | 1.874,6 | 955,8 | 51,0 | 43,2 | 64,8 | 41,6 |
| 2014-2024 | 4.309,7 | 2.018,8 | 46,8 | 38,2 | 61,2 | 41,3 |

Cuota de esas cinco en el empleo nacional: 41,2 % en 2002, 41,3 % en 2007, 41,3 % en 2014 y 42,4 % en 2024. Sube en las expansiones y baja en las recesiones.

Contraste de Gibrat (crecimiento anual del empleo sobre el log del empleo inicial; MCO y MCP ponderados por el empleo inicial, errores HC3). Pendiente positiva: las provincias con más empleo crecen más. La pendiente cambia con la ventana y el error de muestreo de la EPA en el empleo inicial la sesga hacia valores negativos.

| Ventana | Pendiente (MCO) | IC95 | Pendiente ponderada | IC95 |
|---|---|---|---|---|
| 2002-2007 | 0,338 | -0,090 a 0,766 | 0,063 | -0,156 a 0,281 |
| 2007-2019 | -0,045 | -0,306 a 0,215 | 0,101 | -0,022 a 0,224 |
| 2014-2019 | 0,307 | 0,082 a 0,533 | 0,152 | -0,060 a 0,363 |
| 2014-2024 | 0,339 | 0,195 a 0,483 | 0,247 | 0,052 a 0,442 |
| 2002-2024 | 0,128 | -0,011 a 0,267 | 0,148 | 0,054 a 0,242 |

Índice de disimilitud (parte del total que habría que reubicar para igualar los repartos): empleo nuevo 2021-2024 frente a vivienda nueva 2021-2025, 18,3 %; hogares nuevos frente a vivienda nueva, 15,1 %; empleo nuevo frente a hogares nuevos, 15,6 %. Sin referencia de ruido muestral.

<a id="p3"></a>
## P3. ¿Cuándo terminaría el desequilibrio?

Cinco provincias analizadas con más déficit 2021-2025: Madrid, Barcelona, Valencia/València, Alicante/Alacant, Murcia. Su cuota en los hogares nuevos fue del 45,6 % en 2021-2025; el INE la proyecta en 48,2 % en 2026-2030, 47,0 % en 2031-2035, 46,9 % en 2036-2040. El INE reparte la inmigración futura con las cuotas provinciales de 2021-2024 y las mantiene: la persistencia de la concentración en la proyección es en parte un supuesto del método, no un resultado.

Lectura: la proyección no fecha el fin del desequilibrio territorial. Depende de dónde se cree el empleo, del transporte y del suelo.

<a id="p4"></a>
## P4. ¿Se agota el suelo?

Viviendas que habría que terminar en 2026-2040 para cerrar la brecha central a 1-1-2041: 3.367.153.
Solares (parcelas urbanas vacantes) en las provincias analizadas de territorio común: 2,8 % entre 2012 y 2026. Solares por cada mil hogares nuevos proyectados en 2026-2040: mediana provincial 1.690 (percentiles 10 y 90: 418 y 14.378). Un solar es una parcela, no un número de viviendas.
Precio del suelo urbano frente al valor tasado (2014-2016 a 2022-2024): el suelo subió más que la vivienda en 26 de 40 provincias analizadas con dato. Es la señal económica de escasez de suelo (la parte del suelo en el precio crece), con una estadística de suelo ruidosa.

| Provincia | Solares 2012 | Solares 2026 | Variación (%) | Solares por mil hogares nuevos | Suelo, variación (%) | Valor tasado, variación (%) |
|---|---|---|---|---|---|---|
| Madrid | 116.827 | 99.820 | -14,6 | 254 | — | 45,8 |
| Melilla | 747 | 941 | 26,0 | 312 | — | — |
| Alicante/Alacant | 60.439 | 50.650 | -16,2 | 329 | 36,5 | 22,4 |
| Málaga | 44.470 | 41.159 | -7,4 | 370 | 31,6 | 46,9 |
| Cádiz | 21.652 | 18.788 | -13,2 | 407 | 26,9 | 19,1 |
| Valencia/València | 76.192 | 64.167 | -15,8 | 422 | 15,0 | 29,3 |
| Barcelona | 115.154 | 98.875 | -14,1 | 451 | -15,1 | 33,8 |
| Ceuta | 740 | 818 | 10,5 | 500 | — | — |
| Castellón/Castelló | 33.197 | 26.877 | -19,0 | 562 | -6,2 | 6,4 |
| Balears, Illes | 49.778 | 43.531 | -12,5 | 630 | — | 47,8 |
| Murcia | 102.169 | 86.346 | -15,5 | 706 | — | 7,6 |
| Almería | 41.447 | 43.125 | 4,0 | 731 | 1,7 | 8,9 |
| Tarragona | 67.472 | 55.340 | -18,0 | 732 | 2,7 | 15,4 |
| Huelva | 17.142 | 17.271 | 0,8 | 746 | -4,0 | 12,6 |
| Sevilla | 51.952 | 42.630 | -17,9 | 811 | 2,7 | 18,5 |
| Girona | 63.125 | 53.348 | -15,5 | 941 | 28,4 | 20,7 |
| Granada | 59.567 | 52.642 | -11,6 | 1.036 | 4,6 | 17,4 |
| Lleida | 22.955 | 21.914 | -4,5 | 1.055 | 7,1 | 7,9 |
| Palmas, Las | 59.407 | 58.461 | -1,6 | 1.072 | 38,2 | 29,2 |
| Zaragoza | 38.936 | 39.057 | 0,3 | 1.100 | -3,7 | 16,2 |
| Albacete | 17.190 | 17.737 | 3,2 | 1.376 | 12,5 | 2,7 |
| Toledo | 81.204 | 69.294 | -14,7 | 1.428 | 7,1 | 15,0 |
| Cantabria | 29.675 | 28.699 | -3,3 | 1.448 | — | 6,1 |
| Valladolid | 21.947 | 21.992 | 0,2 | 1.632 | 16,7 | 12,3 |
| Santa Cruz de Tenerife | 81.492 | 79.738 | -2,2 | 1.748 | 33,8 | 32,5 |
| Rioja, La | 32.060 | 31.756 | -0,9 | 1.867 | — | 8,5 |
| Córdoba | 27.218 | 24.682 | -9,3 | 1.959 | 3,5 | -2,1 |
| Ciudad Real | 30.071 | 26.852 | -10,7 | 2.278 | 16,6 | -7,9 |
| Huesca | 21.265 | 24.169 | 13,7 | 2.482 | 30,8 | 3,7 |
| Badajoz | 31.754 | 29.537 | -7,0 | 2.672 | 11,5 | 4,0 |
| Guadalajara | 74.275 | 66.735 | -10,2 | 3.032 | 2,9 | 24,1 |
| Burgos | 42.415 | 43.438 | 2,4 | 3.731 | 23,9 | 2,8 |
| Cuenca | 31.521 | 31.399 | -0,4 | 4.922 | 20,8 | -3,2 |
| Teruel | 23.484 | 22.623 | -3,7 | 6.295 | 9,4 | 1,2 |
| Segovia | 38.563 | 40.834 | 5,9 | 6.321 | 26,1 | 8,7 |
| Asturias | 69.670 | 90.087 | 29,3 | 6.721 | — | 5,7 |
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

<a id="p6"></a>
## P6. Robustez: escenarios migratorios y precio de la vivienda reciente

Hogares de cada escenario: los del escenario central del INE multiplicados por la población del escenario sobre la central (el tamaño medio del hogar no cambia entre escenarios; con saldo nulo, el envejecimiento haría caer menos los hogares de lo que indica este escalado).

| Fuente | Escenario | Forma | Hogares nuevos 2026-2040 | Cierre con el triple | Brecha 2041 con el triple | Brecha 2041 al ritmo actual | Producción que cierra en 2041 |
|---|---|---|---|---|---|---|---|
| INE 2026-2075 | Central | constante | 2.184.048 | 2038 | 0 | 2.110.000 | 224.477 |
| INE 2026-2075 | Central | rampa | 2.184.048 | después de 2041 | 190.000 | 2.110.000 | 224.477 |
| INE 2026-2075 | Saldo migratorio nulo | constante | -699.609 | 2029 | 0 | 0 | 32.233 |
| INE 2026-2075 | Saldo migratorio nulo | rampa | -699.609 | 2032 | 0 | 0 | 32.233 |
| INE 2026-2075 | Saldo migratorio bajo | constante | 1.671.890 | 2036 | 0 | 1.600.000 | 190.333 |
| INE 2026-2075 | Saldo migratorio bajo | rampa | 1.671.890 | 2039 | 0 | 1.600.000 | 190.333 |
| INE 2026-2075 | Saldo migratorio alto | constante | 2.696.352 | después de 2041 | 110.000 | 2.620.000 | 258.630 |
| INE 2026-2075 | Saldo migratorio alto | rampa | 2.696.352 | después de 2041 | 700.000 | 2.620.000 | 258.630 |
| INE 2026-2075 | Fecundidad y saldo migratorio bajos | constante | 1.429.641 | 2036 | 0 | 1.360.000 | 174.183 |
| INE 2026-2075 | Fecundidad y saldo migratorio bajos | rampa | 1.429.641 | 2038 | 0 | 1.360.000 | 174.183 |
| INE 2026-2075 | Fecundidad y saldo migratorio altos | constante | 2.941.833 | después de 2041 | 360.000 | 2.870.000 | 274.996 |
| INE 2026-2075 | Fecundidad y saldo migratorio altos | rampa | 2.941.833 | después de 2041 | 940.000 | 2.870.000 | 274.996 |
| EUROPOP2023 | BSL | constante | 2.184.048 | 2038 | 0 | 2.110.000 | 224.477 |
| EUROPOP2023 | BSL | rampa | 2.184.048 | después de 2041 | 190.000 | 2.110.000 | 224.477 |
| EUROPOP2023 | NMIGR | constante | 333.985 | 2032 | 0 | 260.000 | 101.139 |
| EUROPOP2023 | NMIGR | rampa | 333.985 | 2035 | 0 | 260.000 | 101.139 |
| EUROPOP2023 | LMIGR | constante | 1.338.322 | 2034 | 0 | 1.270.000 | 168.095 |
| EUROPOP2023 | LMIGR | rampa | 1.338.322 | 2037 | 0 | 1.270.000 | 168.095 |
| EUROPOP2023 | HMIGR | constante | 3.038.532 | después de 2041 | 460.000 | 2.970.000 | 281.442 |
| EUROPOP2023 | HMIGR | rampa | 3.038.532 | después de 2041 | 1.040.000 | 2.970.000 | 281.442 |

Lectura: el año en que construir deja de ser la solución depende sobre todo del saldo migratorio. Con saldo bajo, el triple cierra la brecha antes de 2041; con saldo alto, no.

Precio de la vivienda reciente (libre de hasta 5 años, 2024) sobre el coste mínimo con suelo: 6 provincias por encima de 1,25 y 19 por debajo de 0,75, de 45 con dato. La vivienda reciente se tasa más cara que el conjunto; la clasificación apenas cambia.

<a id="p5"></a>
## P5. Suelo y demanda por áreas urbanas

Áreas: MIVAU, Atlas Digital de las Áreas Urbanas 2026 (grandes áreas urbanas, GAU). Madrid está abierta por orden del autor (V19.2); las otras diez provincias selladas en v6 y los municipios de bloques sellados de V15 y V16 no se leen; un área con un núcleo sellado queda fuera entera, y la tabla da la parte de la población de cada área que queda excluida. Viviendas y solares: solo territorio común (el Catastro no cubre País Vasco ni Navarra).

| Área | Municipios | % población excluida | Población 2025 | Δ población 2015-2025 | Δ afiliados 2015-2024 | Δ viviendas 2015-2025 | Viviendas por 100 hab. nuevos | Solares 2026 | Hogares nuevos 2026-2040 | Precio/coste mínimo | Incompleta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fuera de las grandes áreas urbanas | 5904 | 23 | 11.519.935 | 343.479 | 475.499 | 254.131 | 74 | 1.784.745 | 505.720 | — | sí |
| Área de Madrid | 52 | 0 | 6.615.528 | 626.291 | 864.321 | 149.212 | 24 | 58.891 | 364.173 | 1,74 | no |
| Área de Barcelona | 144 | 8 | 5.016.453 | 387.429 | 465.329 | 76.850 | 20 | 80.141 | 183.617 | 1,52 | sí |
| Área de Sevilla | 7 | 23 | 1.032.698 | 14.423 | 120.042 | 20.278 | 141 | 12.118 | 27.464 | 0,95 | sí |
| Área de Málaga | 7 | 5 | 1.003.444 | 80.101 | 128.337 | 20.960 | 26 | 17.002 | 62.286 | 1,31 | sí |
| Área de Valencia | 2 | 44 | 931.720 | 65.424 | 125.087 | 11.491 | 18 | 7.529 | 51.361 | 1,04 | sí |
| Área de Central De Asturias | 18 | 0 | 799.515 | -17.987 | 35.933 | 11.240 | — | 34.485 | 10.301 | 0,75 | no |
| Área de Zaragoza | 15 | 0 | 777.594 | 37.109 | 65.431 | 14.164 | 38 | 11.852 | 27.826 | 0,87 | no |
| Área de Murcia | 10 | 0 | 704.814 | 59.716 | 88.336 | -5.045 | -8 | 40.100 | 54.245 | 0,61 | no |
| Área de Alicante - Elche | 2 | 20 | 611.778 | 55.818 | 80.719 | 11.322 | 20 | 8.670 | 46.448 | — | sí |
| Área de Palma De Mallorca | 8 | 0 | 592.055 | 50.854 | 66.189 | 10.929 | 21 | 11.305 | 33.064 | — | no |
| Área de Vigo - Pontevedra | 14 | 0 | 589.379 | 3.781 | 39.951 | 10.651 | 282 | 74.255 | 12.264 | 0,86 | no |
| Área de Bilbao | 5 | 36 | 585.669 | 5.994 | 36.098 | — | — | — | 13.735 | 1,32 | sí |
| Área de Granada | 31 | 0 | 550.974 | 27.050 | 53.790 | 10.623 | 39 | 22.294 | 29.690 | 0,98 | no |
| Área de Las Palmas De Gran Canaria | 4 | 0 | 544.034 | 6.554 | 56.173 | 10.441 | 159 | 13.034 | 25.417 | — | no |
| Área de La Bahía De Cádiz | 4 | 21 | 507.786 | -4.466 | 40.300 | 7.873 | — | 6.989 | 18.637 | 0,86 | sí |
| Área de Santa Cruz De Tenerife - La Laguna | 6 | 0 | 456.155 | 20.734 | 57.925 | 8.616 | 42 | 19.471 | 19.229 | — | no |
| Área de A Coruña | 10 | 0 | 431.318 | 21.388 | 38.637 | 6.085 | 28 | 23.040 | 10.252 | 0,99 | no |
| Área de Tarragona - Reus | 16 | 0 | 417.569 | 39.279 | 32.083 | 5.431 | 14 | 10.830 | 36.073 | 0,79 | no |
| Área de Valladolid | 17 | 0 | 416.097 | 9.465 | 27.173 | 7.101 | 75 | 13.248 | 10.601 | 0,77 | no |
| Área de Pamplona | 18 | 0 | 376.994 | 29.781 | 34.337 | — | — | — | 19.667 | 1,18 | no |
| Área de Córdoba | 1 | 0 | 323.262 | -4.100 | 27.042 | 12.157 | — | 5.153 | 5.276 | 0,72 | no |
| Área de Santander - Torrelavega | 7 | 2 | 322.316 | 4.205 | 18.494 | 3.669 | 87 | 9.720 | 10.754 | 0,94 | sí |
| Área de Vitoria/Gasteiz | 1 | 0 | 260.699 | 16.781 | 17.039 | — | — | — | 11.695 | — | no |
| Área de Castellón De La Plana | 3 | 27 | 242.165 | 17.690 | 22.465 | -69 | -0 | 6.304 | 18.452 | — | sí |

Seis mayores áreas: 51,8 % del aumento de la población, 49,0 % del de los afiliados y 37,1 % del de las viviendas. Viviendas nuevas por cada 100 habitantes nuevos: 25 en esas áreas y 48 en el resto.
Lectura: la demanda se concentra en las grandes áreas en mayor proporción que la vivienda nueva. Es una descripción, no un efecto. Fuera de las grandes áreas pesan las segundas residencias y los municipios que pierden población, que inflan las viviendas por habitante nuevo.
Respuesta de la oferta (descriptiva): variación del log de las viviendas 2015-2025 sobre la del valor tasado 2015-2024, columna viv_sobre_precio de p5_areas.csv; no es una elasticidad, porque precio y cantidad se mueven a la vez.
Capacidad del suelo en desarrollo (SIU, MIVAU): viviendas previstas pendientes de materializar por hogar nuevo proyectado 2026-2040 en las seis mayores áreas con cobertura: 1,16 (con ejecución del 75 %: 0,87; con densidad un 50 % mayor: 1,74). Por debajo de 1, el suelo en desarrollo no basta ni para los hogares nuevos, sin contar el atraso; el suelo urbano consolidado (solares, rehabilitación, cambios de uso) queda fuera del SIU.
Red Natura 2000: 17,8 % de la superficie de las seis mayores áreas (media de áreas). Zona inundable a 100 años (SNCZI): 5,5 % (cota inferior: el SNCZI solo cubre los tramos estudiados). Las dos capas se solapan en parte y no se restan del SIU, que no da la localización de cada sector.
Detalle: p5_areas.csv y p5_municipios_area.csv.
<a id="p7"></a>
## P7. Series nacionales del informe ejecutivo

Descriptivo (C4), sin estimación: resume con identificador lo que dibuja el informe ejecutivo (output/v19/informe_ejecutivo). Topes de sellado de V18; último periodo 2026T2.

- Valor tasado: 2.355 €/m² en 2026T2, 12,1 % frente a 2008T1 en nominal y -15,2 % en real (deflactor del PIB).
- Viviendas terminadas: mínimo de 35.382 en 2014; 2,97 hogares nuevos por vivienda terminada en 2021-2025.
- Crédito para vivienda sobre el PIB: máximo de 61,8 % en 2010T2; 30,3 % en 2026T2.
- Eurostat (2015=100): España 101 %, zona del euro 59 % hasta 2026T2.

Detalle: p7_series_anuales.csv, p7_series_trimestrales.csv y p7_hpi_paises.csv.
<a id="p8"></a>
## P8. Revisiones de la ECP adoptadas (INE, 2026-12-05)

Descriptivo (C4), sin estimación. El INE revisó la población a 1-1-2026 y los hogares de la ECP; el autor adoptó la edición vigente el 2026-12-05 (docs/v19/decisiones.md, K29; ERRATA.md). Nada posterior a 1-1-2026 (tope de sellado de V18).

- Población 1-1-2015 a 1-1-2026: +3.192.900 (antes +3.170.654).
- Saldo vegetativo 2015-2025: -896.778 (sin cambios); residuo migratorio y ajustes: +4.089.678 (antes +4.067.432).
- Hogares 1-1-2021 a 1-1-2026: +1.222.460 (antes +1.222.836).

Ninguna lectura ni veredicto cambia; el documento final 2.0 conserva la edición anterior hasta que se regenere.
<a id="p9"></a>
## P9. Mapas y cifras del informe ejecutivo para lectores no economistas (K32, 2026-12-06)

Descriptivo (C4), sin estimación. Mapas de Europa (países y regiones NUTS 2), de España por provincias, del área de Madrid por municipios y de los barrios de Madrid, Barcelona y València (secciones censales), y la serie de llegadas netas desde el extranjero con la proyección del INE. Provincias y comunidades selladas en v6 en gris rayado (Madrid abierta, K31); municipios y distritos sellados en V15 y V16 también. Topes de V18 abiertos en K31 (año máximo 2025). La proyección del INE es un supuesto, no una previsión. Tablas en output/v19/mapas/.

- V19-P9-EU-RANGO-PRECIO: Puesto de España entre los 27 de la UE por subida del precio real de la vivienda, 2015-2025: 10.0 puesto (1 = mayor subida).
- V19-P9-EU-RANGO-MIGRACION: Puesto de España entre los 27 de la UE por migración neta por 1.000 habitantes, 2025: 2.0 puesto (1 = mayor).
- V19-P9-EU-CAPITALES-MAS-QUE-SU-PESO: Países de la UE (de 16 con dato) en los que la región de la capital se queda más empleo nuevo que su peso, 2015-2025: 14.0 países.
- V19-P9-EU-MADRID-PESO-EMPLEO: Peso de la Comunidad de Madrid en el empleo de España, 2015: 15.7042 %.
- V19-P9-EU-MADRID-PARTE-EMPLEO-CREADO: Parte del empleo creado en España 2015-2025 que está en la Comunidad de Madrid: 17.3305 %.
- V19-P9-EU-MADRID-KIS: Empleo en servicios intensivos en conocimiento, Comunidad de Madrid, 2025: 45.7 % del empleo.
- V19-P9-EU-ESPANA-KIS: Empleo en servicios intensivos en conocimiento, España, 2025: 38.0 % del empleo.
- V19-P9-EU-MADRID-PIB-HAB: PIB por habitante en paridad de poder de compra, Comunidad de Madrid, 2024 (UE = 100): 125.0627 índice UE-27 = 100.
- V19-P9-FLUJO-MEDIA-RECIENTE: Llegadas netas desde el extranjero, media anual 2022-2025: 652084.75 personas al año.
- V19-P9-FLUJO-MINIMO-CRISIS: Llegadas netas desde el extranjero en el peor año de la crisis de 2008-2014: -251531.0 personas.
- V19-P9-FLUJO-PROY-2026: Llegadas netas desde el extranjero en la proyección del INE, 2026: 615376.0 personas.
- V19-P9-FLUJO-PROY-2030: Llegadas netas desde el extranjero en la proyección del INE, 2030: 499649.0 personas.
- V19-P9-FLUJO-PROY-2035: Llegadas netas desde el extranjero en la proyección del INE, 2035: 337505.0 personas.
- V19-P9-FLUJO-PROY-2040: Llegadas netas desde el extranjero en la proyección del INE, 2040: 285236.0 personas.
- V19-P9-FLUJO-PROY-ANIO-MITAD: Primer año en que la proyección del INE deja las llegadas netas en la mitad de las de 2026: 2037.0 año.
- V19-P9-PROV-MADRID-POB: Crecimiento de la población, provincia de Madrid, 2015-2024: 9.9366 %.
- V19-P9-PROV-MADRID-SALDO-INTERIOR: Saldo de la migración entre provincias por 1.000 habitantes, Madrid, 2015-2023: 3.0467 por 1.000 habitantes de 2015.
- V19-P9-PROV-GUADALAJARA-POB: Crecimiento de la población, provincia de Guadalajara, 2015-2024: 10.1262 %.
- V19-P9-PROV-GUADALAJARA-SALDO-INTERIOR: Saldo de la migración entre provincias por 1.000 habitantes, Guadalajara, 2015-2023: 37.6644 por 1.000 habitantes de 2015.
- V19-P9-PROV-TOLEDO-POB: Crecimiento de la población, provincia de Toledo, 2015-2024: 7.0336 %.
- V19-P9-PROV-TOLEDO-SALDO-INTERIOR: Saldo de la migración entre provincias por 1.000 habitantes, Toledo, 2015-2023: 25.8437 por 1.000 habitantes de 2015.
- V19-P9-PROV-EMPLEO-FUERA-TOP5: Parte del empleo creado 2015-2025 fuera de las cinco provincias que más crean: 42.7896 % del empleo creado.
- V19-P9-PROV-TOP5-PESO-EMPLEO-2015: Peso en el empleo de 2015 de las cinco provincias que más empleo crean 2015-2025: 49.5981 % del empleo.
- V19-P9-MAD-POB-CAPITAL: Crecimiento de la población 2015-2025: Madrid (municipio): 11.6085 %.
- V19-P9-MAD-POB-RESTO-PROVINCIA: Crecimiento de la población 2015-2025: resto de la provincia de Madrid: 10.1759 %.
- V19-P9-MAD-POB-GUADALAJARA-TOLEDO: Crecimiento de la población 2015-2025: provincias de Guadalajara y Toledo: 9.7584 %.
- V19-P9-MAD-PENDIENTES-CAPITAL: Viviendas pendientes en el planeamiento por hogar nuevo previsto 2026-2040, Madrid (municipio): 0.8191 viviendas por hogar nuevo.
- V19-P9-BARRIOS-MADRID-P90-P10: Alquiler mediano por m²: secciones caras (percentil 90) frente a baratas (percentil 10), Madrid, 2024: 1.8002 veces.
- V19-P9-BARRIOS-MADRID-P10: Alquiler mediano por m², percentil 10 de las secciones, Madrid, 2024: 10.1234 €/m² al mes.
- V19-P9-BARRIOS-MADRID-P90: Alquiler mediano por m², percentil 90 de las secciones, Madrid, 2024: 18.2241 €/m² al mes.
- V19-P9-BARRIOS-BARCELONA-P90-P10: Alquiler mediano por m²: secciones caras (percentil 90) frente a baratas (percentil 10), Barcelona, 2024: 1.3605 veces.
- V19-P9-BARRIOS-BARCELONA-P10: Alquiler mediano por m², percentil 10 de las secciones, Barcelona, 2024: 11.8394 €/m² al mes.
- V19-P9-BARRIOS-BARCELONA-P90: Alquiler mediano por m², percentil 90 de las secciones, Barcelona, 2024: 16.1075 €/m² al mes.
- V19-P9-BARRIOS-VALENCIA-P90-P10: Alquiler mediano por m²: secciones caras (percentil 90) frente a baratas (percentil 10), València, 2024: 1.5602 veces.
- V19-P9-BARRIOS-VALENCIA-P10: Alquiler mediano por m², percentil 10 de las secciones, València, 2024: 6.4922 €/m² al mes.
- V19-P9-BARRIOS-VALENCIA-P90: Alquiler mediano por m², percentil 90 de las secciones, València, 2024: 10.1293 €/m² al mes.

## Límites

- Diez provincias selladas no se leen; las cifras provinciales cubren 52 provincias (50 con dato de precio), Madrid incluida. Los totales nacionales incluyen todas.
- La proyección del INE no reacciona a los precios ni a la vivienda disponible; su caída de hogares nuevos depende sobre todo del supuesto migratorio.
- El coste mínimo es una calibración (juicio experto) con fuentes sectoriales; el valor tasado mezcla obra nueva y usada (P6 lo repite con la vivienda de hasta 5 años).
- Nada de este informe es una estimación de un efecto. Capa C4.
