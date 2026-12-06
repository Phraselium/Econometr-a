# V19 · Cuándo deja de ser construir la solución, concentración territorial y límite del suelo (a posteriori, C4)

Análisis a posteriori, contable y descriptivo, hecho después de ver los datos del proyecto. Capa C4. No estima efectos ni usa lenguaje causal. Provincias analizadas: las no selladas en v6 más Madrid, abierta por orden del autor (V19.2; docs/v19/aperturas_v6.json). Las otras diez selladas no se leen por debajo del nivel nacional (holdout.excluir_sellados_v6_salvo_abiertas). Revisión V19.1 tras el panel crítico (docs/v19/critica/sintesis.md): EPA y valor tasado hasta 2024 (topes de sellado de V18); municipios de bloques sellados de V15 y V16 fuera.

<a id="p1"></a>
## P1. ¿Cuándo dejaría de ser construir la solución?

**Criterio de cantidad (condición necesaria).** La brecha de stock se cierra cuando la producción acumulada iguala el atraso inicial (déficit 2021-2025 y emancipación retrasada; v5.1) más los hogares nuevos que proyecta el INE y la reposición. Es una identidad contable: no dice qué pasaría con los precios, y la formación de hogares que proyecta el INE no reacciona a los precios.

| Producción objetivo | Viviendas/año | Cierre, desde 2026 (atraso central) | Cierre con rampa | Atraso mínimo (desde 2026) | Atraso máximo (desde 2026) | Central menos vacías (desde 2026) |
|---|---|---|---|---|---|---|
| 1,0 veces la actual | 97.315 | después de 2041 | después de 2041 | después de 2041 | después de 2041 | después de 2041 |
| 1,5 veces la actual | 145.972 | después de 2041 | después de 2041 | después de 2041 | después de 2041 | después de 2041 |
| 2,0 veces la actual | 194.630 | después de 2041 | después de 2041 | después de 2041 | después de 2041 | 2039 |
| 2,5 veces la actual | 243.288 | 2040 | después de 2041 | 2039 | 2041 | 2034 |
| 3,0 veces la actual | 291.945 | 2036 | 2040 | 2035 | 2038 | 2031 |

Rampa: la producción actual hasta 2027 (lo terminado en esos años ya está visado o en obra) y subida lineal hasta el objetivo en 2031.

Niveles absolutos (la base de producción difiere entre fuentes: 83.700 al año en V17 con fin de obra de 2024-2025; unas 92.000 en 2025 según el Banco de España; 100.980 terminadas en 2024 según el Observatorio de Vivienda y Suelo):

| Producción objetivo (viviendas/año) | Cierre, desde 2026 | Cierre con rampa |
|---|---|---|
| 150.000 | después de 2041 | después de 2041 |
| 200.000 | después de 2041 | después de 2041 |
| 250.000 | 2039 | después de 2041 |
| 300.000 | 2036 | 2040 |

Rejilla de incertidumbre, triple constante (27 combinaciones de hogares x 0,8-1,2, reposición x 1-5 y atraso mínimo a máximo): cierre entre 2034 y después de 2041; 1 combinaciones no cierran antes de 2041.

Rejilla de incertidumbre, triple rampa (27 combinaciones de hogares x 0,8-1,2, reposición x 1-5 y atraso mínimo a máximo): cierre entre 2037 y después de 2041; 11 combinaciones no cierran antes de 2041.

Hogares nuevos proyectados por el INE: 1.024.156 en 2026-2030, 696.381 en 2031-2035 y 463.511 en 2036-2040. Reposición anual (v5.1, central): 6.941. Producción actual (2024-2025, libres + protegidas): 97.315. El margen entre la producción actual y los hogares nuevos más la reposición en 2040 es de 14.194 viviendas: el año en que el flujo cae por debajo de la producción actual queda indeterminado.
Producción anual constante que cierra la brecha central: a 1-1-2031, 432.674; a 1-1-2036, 289.446; a 1-1-2041, 226.178.

**Criterio de precio.** Se compara el valor tasado medio de 2024 con el coste mínimo de producción de Glaeser y Gyourko (2018): (construcción + suelo) x 1,17, con el suelo en el 20 % de la suma. Construcción por contrata de 1.100 a 1.645 €/m² (central 1.375; juicio experto). Bandas del original: por debajo de 0,75, claramente por debajo del coste; de 0,75 a 1,25, el precio no es distinto del coste; por encima de 1,25, el precio supera el coste. El valor tasado medio mezcla obra nueva y usada y pueblos con capitales: es una aproximación al precio de la obra nueva.

| Provincia | Atraso central | Producción/año 2021-2025 | Hogares nuevos 2026-2030 | Cierre al ritmo actual | Cierre x2 | Valor tasado (€/m²) | Precio/coste mínimo (central) | Situación |
|---|---|---|---|---|---|---|---|---|
| Madrid | 159.032 | 19.262 | 187.269 | después de 2041 | 2041 | 3.240 | 1,61 | por encima del coste (1,25-2) |
| Barcelona | 132.749 | 9.665 | 113.931 | después de 2041 | después de 2041 | 2.693 | 1,34 | por encima del coste (1,25-2) |
| Valencia/València | 85.623 | 3.772 | 70.667 | después de 2041 | después de 2041 | 1.504 | 0,75 | claramente por debajo del coste (< 0,75) |
| Alicante/Alacant | 68.166 | 4.815 | 71.262 | después de 2041 | después de 2041 | 1.596 | 0,79 | en torno al coste (0,75-1,25) |
| Murcia | 46.842 | 2.412 | 50.373 | después de 2041 | después de 2041 | 1.107 | 0,55 | claramente por debajo del coste (< 0,75) |
| Málaga | 38.388 | 5.878 | 53.082 | después de 2041 | 2039 | 2.423 | 1,20 | en torno al coste (0,75-1,25) |
| Tarragona | 33.278 | 1.038 | 31.390 | después de 2041 | después de 2041 | 1.490 | 0,74 | claramente por debajo del coste (< 0,75) |
| Sevilla | 31.267 | 4.829 | 24.570 | después de 2041 | 2033 | 1.562 | 0,78 | en torno al coste (0,75-1,25) |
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
| Bizkaia | 18.002 | 2.118 | 13.808 | después de 2041 | 2036 | 2.527 | 1,26 | por encima del coste (1,25-2) |
| Pontevedra | 13.356 | 1.033 | 9.966 | después de 2041 | después de 2041 | 1.487 | 0,74 | claramente por debajo del coste (< 0,75) |
| Córdoba | 11.348 | 1.140 | 7.059 | después de 2041 | 2037 | 1.135 | 0,56 | claramente por debajo del coste (< 0,75) |
| Lleida | 11.186 | 557 | 9.359 | después de 2041 | después de 2041 | 1.124 | 0,56 | claramente por debajo del coste (< 0,75) |
| Badajoz | 11.035 | 651 | 5.778 | después de 2041 | después de 2041 | 925 | 0,46 | claramente por debajo del coste (< 0,75) |
| Asturias | 11.025 | 1.847 | 8.135 | 2041 | 2032 | 1.418 | 0,71 | claramente por debajo del coste (< 0,75) |
| Huelva | 10.921 | 779 | 10.816 | después de 2041 | después de 2041 | 1.274 | 0,63 | claramente por debajo del coste (< 0,75) |
| Navarra | 10.050 | 2.281 | 15.381 | después de 2041 | 2033 | 1.655 | 0,82 | en torno al coste (0,75-1,25) |
| Cantabria | 9.444 | 980 | 9.275 | después de 2041 | después de 2041 | 1.655 | 0,82 | en torno al coste (0,75-1,25) |
| Jaén | 9.311 | 599 | 3.319 | después de 2041 | 2040 | 807 | 0,40 | claramente por debajo del coste (< 0,75) |
| Valladolid | 8.649 | 1.254 | 7.014 | después de 2041 | 2034 | 1.337 | 0,66 | claramente por debajo del coste (< 0,75) |
| Gipuzkoa | 7.988 | 1.544 | 9.328 | después de 2041 | 2033 | 2.960 | 1,47 | por encima del coste (1,25-2) |
| Ciudad Real | 7.642 | 859 | 5.600 | después de 2041 | 2037 | 722 | 0,36 | claramente por debajo del coste (< 0,75) |
| Guadalajara | 7.208 | 1.049 | 9.217 | después de 2041 | 2040 | 1.359 | 0,68 | claramente por debajo del coste (< 0,75) |
| Albacete | 6.446 | 740 | 5.706 | después de 2041 | 2039 | 1.011 | 0,50 | claramente por debajo del coste (< 0,75) |
| Araba/Álava | 6.364 | 749 | 7.091 | después de 2041 | 2041 | 2.133 | 1,06 | en torno al coste (0,75-1,25) |
| León | 5.847 | 429 | 2.006 | después de 2041 | 2037 | 902 | 0,45 | claramente por debajo del coste (< 0,75) |
| Burgos | 5.821 | 849 | 5.478 | después de 2041 | 2035 | 1.198 | 0,60 | claramente por debajo del coste (< 0,75) |
| Salamanca | 5.815 | 394 | 2.848 | después de 2041 | 2040 | 1.218 | 0,61 | claramente por debajo del coste (< 0,75) |
| Rioja, La | 5.341 | 816 | 7.189 | después de 2041 | 2040 | 1.232 | 0,61 | claramente por debajo del coste (< 0,75) |
| Lugo | 5.258 | 218 | 2.216 | después de 2041 | después de 2041 | 978 | 0,49 | claramente por debajo del coste (< 0,75) |
| Ourense | 4.574 | 212 | 3.340 | después de 2041 | después de 2041 | 955 | 0,47 | claramente por debajo del coste (< 0,75) |
| Huesca | 4.227 | 471 | 4.132 | después de 2041 | después de 2041 | 1.233 | 0,61 | claramente por debajo del coste (< 0,75) |
| Cuenca | 3.249 | 323 | 3.006 | después de 2041 | después de 2041 | 789 | 0,39 | claramente por debajo del coste (< 0,75) |
| Segovia | 3.218 | 327 | 2.768 | después de 2041 | después de 2041 | 1.165 | 0,58 | claramente por debajo del coste (< 0,75) |
| Cáceres | 2.656 | 945 | 1.905 | 2032 | 2028 | 862 | 0,43 | claramente por debajo del coste (< 0,75) |
| Ávila | 2.237 | 256 | 1.485 | después de 2041 | 2036 | 939 | 0,47 | claramente por debajo del coste (< 0,75) |
| Ceuta | 1.676 | 48 | 866 | después de 2041 | después de 2041 | — | — | sin dato |
| Melilla | 1.670 | 149 | 1.406 | después de 2041 | después de 2041 | — | — | sin dato |
| Teruel | 1.662 | 296 | 1.685 | después de 2041 | 2033 | 864 | 0,43 | claramente por debajo del coste (< 0,75) |
| Palencia | 1.428 | 252 | -355 | 2031 | 2029 | 946 | 0,47 | claramente por debajo del coste (< 0,75) |
| Zamora | 1.395 | 152 | -116 | 2035 | 2031 | 826 | 0,41 | claramente por debajo del coste (< 0,75) |
| Soria | 517 | 457 | 1.259 | 2029 | 2027 | 962 | 0,48 | claramente por debajo del coste (< 0,75) |

Municipios de más de 25.000 habitantes con dato (provincias analizadas, cruzados por código INE; 0 fuera por estar en bloques sellados de V15 o V16 y 21 sin código): 255. claramente por debajo del coste (< 0,75): 120; en torno al coste (0,75-1,25): 100; por encima del coste (1,25-2): 31; muy por encima del coste (> 2): 4. Detalle en p1_umbral_municipal.csv.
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

Viviendas que habría que terminar en 2026-2040 para cerrar la brecha central a 1-1-2041: 3.392.670.
Solares (parcelas urbanas vacantes) en las provincias analizadas de territorio común: 4,1 % entre 2012 y 2026. Solares por cada mil hogares nuevos proyectados en 2026-2040: mediana provincial 2.168 (percentiles 10 y 90: 545 y 19.011). Un solar es una parcela, no un número de viviendas.
Precio del suelo urbano frente al valor tasado (2014-2016 a 2022-2024): el suelo subió más que la vivienda en 26 de 40 provincias analizadas con dato. Es la señal económica de escasez de suelo (la parte del suelo en el precio crece), con una estadística de suelo ruidosa.

| Provincia | Solares 2012 | Solares 2026 | Variación (%) | Solares por mil hogares nuevos | Suelo, variación (%) | Valor tasado, variación (%) |
|---|---|---|---|---|---|---|
| Madrid | 116.827 | 99.820 | -14,6 | 254 | — | 45,8 |
| Melilla | 747 | 941 | 26,0 | 312 | — | — |
| Alicante/Alacant | 84.574 | 71.601 | -15,3 | 465 | 36,5 | 22,4 |
| Ceuta | 740 | 818 | 10,5 | 500 | — | — |
| Málaga | 62.650 | 57.458 | -8,3 | 517 | 31,6 | 46,9 |
| Barcelona | 142.045 | 122.064 | -14,1 | 557 | -15,1 | 33,8 |
| Balears, Illes | 49.778 | 43.531 | -12,5 | 630 | — | 47,8 |
| Cádiz | 33.628 | 29.251 | -13,0 | 634 | 26,9 | 19,1 |
| Valencia/València | 114.268 | 97.372 | -14,8 | 640 | 15,0 | 29,3 |
| Murcia | 102.169 | 86.346 | -15,5 | 706 | — | 7,6 |
| Almería | 41.447 | 43.125 | 4,0 | 731 | 1,7 | 8,9 |
| Tarragona | 68.056 | 55.904 | -17,9 | 740 | 2,7 | 15,4 |
| Castellón/Castelló | 50.353 | 43.872 | -12,9 | 918 | -6,2 | 6,4 |
| Girona | 63.125 | 53.348 | -15,5 | 941 | 28,4 | 20,7 |
| Palmas, Las | 59.407 | 58.461 | -1,6 | 1.072 | 38,2 | 29,2 |
| Zaragoza | 38.936 | 39.057 | 0,3 | 1.100 | -3,7 | 16,2 |
| Huelva | 27.401 | 26.353 | -3,8 | 1.138 | -4,0 | 12,6 |
| Sevilla | 71.884 | 60.148 | -16,3 | 1.144 | 2,7 | 18,5 |
| Granada | 68.404 | 60.493 | -11,6 | 1.191 | 4,6 | 17,4 |
| Lleida | 34.148 | 33.949 | -0,6 | 1.634 | 7,1 | 7,9 |
| Santa Cruz de Tenerife | 81.492 | 79.738 | -2,2 | 1.748 | 33,8 | 32,5 |
| Rioja, La | 32.060 | 31.756 | -0,9 | 1.867 | — | 8,5 |
| Toledo | 111.521 | 96.952 | -13,1 | 1.998 | 7,1 | 15,0 |
| Albacete | 26.406 | 26.776 | 1,4 | 2.077 | 12,5 | 2,7 |
| Valladolid | 30.555 | 30.433 | -0,4 | 2.259 | 16,7 | 12,3 |
| Córdoba | 32.495 | 29.816 | -8,2 | 2.366 | 3,5 | -2,1 |
| Cantabria | 50.288 | 48.895 | -2,8 | 2.467 | — | 6,1 |
| Huesca | 21.265 | 24.169 | 13,7 | 2.482 | 30,8 | 3,7 |
| Ciudad Real | 38.280 | 34.600 | -9,6 | 2.936 | 16,6 | -7,9 |
| Guadalajara | 74.275 | 66.735 | -10,2 | 3.032 | 2,9 | 24,1 |
| Badajoz | 41.643 | 38.429 | -7,7 | 3.476 | 11,5 | 4,0 |
| Burgos | 70.338 | 72.192 | 2,6 | 6.200 | 23,9 | 2,8 |
| Teruel | 23.484 | 22.623 | -3,7 | 6.295 | 9,4 | 1,2 |
| Cuenca | 41.429 | 41.240 | -0,5 | 6.465 | 20,8 | -3,2 |
| Segovia | 40.648 | 43.227 | 6,3 | 6.691 | 26,1 | 8,7 |
| Asturias | 69.670 | 90.087 | 29,3 | 6.721 | — | 5,7 |
| Coruña, A | 203.672 | 231.171 | 13,5 | 8.564 | 39,6 | 12,9 |
| Salamanca | 42.729 | 44.354 | 3,8 | 9.481 | 38,7 | 0,4 |
| Jaén | 51.563 | 41.453 | -19,6 | 9.770 | 10,8 | -1,7 |
| Cáceres | 38.852 | 37.924 | -2,4 | 11.676 | 34,1 | 1,0 |
| Ávila | 40.226 | 38.426 | -4,5 | 11.802 | 22,6 | 4,6 |
| Pontevedra | 180.905 | 263.157 | 45,5 | 13.366 | 43,1 | 14,7 |
| Soria | 31.938 | 34.996 | 9,6 | 15.039 | 30,0 | -12,6 |
| Lugo | 61.407 | 104.092 | 69,5 | 28.278 | 14,8 | 12,4 |
| Ourense | 93.263 | 213.768 | 129,2 | 31.207 | -25,8 | -1,0 |
| León | 142.614 | 142.273 | -0,2 | 47.615 | -0,8 | -0,8 |
| Palencia | 19.960 | 22.509 | 12,8 | inf | 15,1 | -8,8 |
| Zamora | 47.997 | 56.690 | 18,1 | inf | 49,1 | -7,8 |

<a id="p6"></a>
## P6. Robustez: escenarios migratorios y precio de la vivienda reciente

Hogares de cada escenario: los del escenario central del INE multiplicados por la población del escenario sobre la central (el tamaño medio del hogar no cambia entre escenarios; con saldo nulo, el envejecimiento haría caer menos los hogares de lo que indica este escalado).

| Fuente | Escenario | Forma | Hogares nuevos 2026-2040 | Cierre con el triple | Brecha 2041 con el triple | Brecha 2041 al ritmo actual | Producción que cierra en 2041 |
|---|---|---|---|---|---|---|---|
| INE 2026-2075 | Central | constante | 2.184.048 | 2036 | 0 | 1.930.000 | 226.178 |
| INE 2026-2075 | Central | rampa | 2.184.048 | 2040 | 0 | 1.930.000 | 226.178 |
| INE 2026-2075 | Saldo migratorio nulo | constante | -699.609 | 2030 | 0 | 0 | 33.934 |
| INE 2026-2075 | Saldo migratorio nulo | rampa | -699.609 | 2032 | 0 | 0 | 33.934 |
| INE 2026-2075 | Saldo migratorio bajo | constante | 1.671.890 | 2035 | 0 | 1.420.000 | 192.034 |
| INE 2026-2075 | Saldo migratorio bajo | rampa | 1.671.890 | 2038 | 0 | 1.420.000 | 192.034 |
| INE 2026-2075 | Saldo migratorio alto | constante | 2.696.352 | 2038 | 0 | 2.450.000 | 260.332 |
| INE 2026-2075 | Saldo migratorio alto | rampa | 2.696.352 | después de 2041 | 210.000 | 2.450.000 | 260.332 |
| INE 2026-2075 | Fecundidad y saldo migratorio bajos | constante | 1.429.641 | 2035 | 0 | 1.180.000 | 175.884 |
| INE 2026-2075 | Fecundidad y saldo migratorio bajos | rampa | 1.429.641 | 2038 | 0 | 1.180.000 | 175.884 |
| INE 2026-2075 | Fecundidad y saldo migratorio altos | constante | 2.941.833 | 2039 | 0 | 2.690.000 | 276.697 |
| INE 2026-2075 | Fecundidad y saldo migratorio altos | rampa | 2.941.833 | después de 2041 | 450.000 | 2.690.000 | 276.697 |
| EUROPOP2023 | BSL | constante | 2.184.048 | 2036 | 0 | 1.930.000 | 226.178 |
| EUROPOP2023 | BSL | rampa | 2.184.048 | 2040 | 0 | 1.930.000 | 226.178 |
| EUROPOP2023 | NMIGR | constante | 333.985 | 2032 | 0 | 80.000 | 102.840 |
| EUROPOP2023 | NMIGR | rampa | 333.985 | 2035 | 0 | 80.000 | 102.840 |
| EUROPOP2023 | LMIGR | constante | 1.338.322 | 2034 | 0 | 1.090.000 | 169.796 |
| EUROPOP2023 | LMIGR | rampa | 1.338.322 | 2037 | 0 | 1.090.000 | 169.796 |
| EUROPOP2023 | HMIGR | constante | 3.038.532 | 2041 | 0 | 2.790.000 | 283.144 |
| EUROPOP2023 | HMIGR | rampa | 3.038.532 | después de 2041 | 550.000 | 2.790.000 | 283.144 |

Lectura: el año en que construir deja de ser la solución depende sobre todo del saldo migratorio. Con saldo bajo, el triple cierra la brecha antes de 2041; con saldo alto, no.

Precio de la vivienda reciente (libre de hasta 5 años, 2024) sobre el coste mínimo con suelo: 6 provincias por encima de 1,25 y 19 por debajo de 0,75, de 45 con dato. La vivienda reciente se tasa más cara que el conjunto; la clasificación apenas cambia.

<a id="p5"></a>
## P5. Suelo y demanda por áreas urbanas

Áreas: MIVAU, Atlas Digital de las Áreas Urbanas 2026 (grandes áreas urbanas, GAU). Madrid está abierta por orden del autor (V19.2); las otras diez provincias selladas en v6 y los municipios de bloques sellados de V15 y V16 no se leen; un área con un núcleo sellado queda fuera entera, y la tabla da la parte de la población de cada área que queda excluida. Viviendas y solares: solo territorio común (el Catastro no cubre País Vasco ni Navarra).

| Área | Municipios | % población excluida | Población 2025 | Δ población 2015-2025 | Δ afiliados 2015-2024 | Δ viviendas 2015-2025 | Viviendas por 100 hab. nuevos | Solares 2026 | Hogares nuevos 2026-2040 | Precio/coste mínimo | Incompleta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Fuera de las grandes áreas urbanas | 7373 | 0 | 14.915.161 | 393.190 | 558.611 | 316.804 | 81 | 2.228.444 | 634.803 | — | no |
| Área de Madrid | 52 | 0 | 6.615.528 | 626.291 | 864.321 | 149.212 | 24 | 58.891 | 364.173 | 1,74 | no |
| Área de Barcelona | 165 | 0 | 5.443.218 | 413.490 | 493.354 | 84.204 | 20 | 88.289 | 199.238 | 1,50 | no |
| Área de Valencia | 45 | 0 | 1.673.963 | 132.916 | 204.266 | 18.929 | 14 | 22.703 | 92.277 | 0,95 | no |
| Área de Sevilla | 24 | 0 | 1.335.028 | 30.415 | 137.428 | 26.339 | 87 | 19.402 | 35.504 | 0,93 | no |
| Área de Málaga | 8 | 0 | 1.055.898 | 89.420 | 130.413 | 22.411 | 25 | 18.311 | 65.542 | 1,32 | no |
| Área de Bilbao | 36 | 0 | 915.422 | 13.805 | 51.192 | — | — | — | 21.468 | 1,35 | no |
| Área de Central De Asturias | 18 | 0 | 799.515 | -17.987 | 35.933 | 11.240 | — | 34.485 | 10.301 | 0,75 | no |
| Área de Zaragoza | 15 | 0 | 777.594 | 37.109 | 65.431 | 14.164 | 38 | 11.852 | 27.826 | 0,87 | no |
| Área de Alicante - Elche | 6 | 0 | 767.189 | 76.189 | 91.653 | 14.325 | 19 | 12.657 | 58.247 | — | no |
| Área de Murcia | 10 | 0 | 704.814 | 59.716 | 88.336 | -5.045 | -8 | 40.100 | 54.245 | 0,61 | no |
| Área de La Bahía De Cádiz | 6 | 0 | 640.296 | -1.800 | 49.027 | 8.922 | — | 9.185 | 23.500 | 0,87 | no |
| Área de Palma De Mallorca | 8 | 0 | 592.055 | 50.854 | 66.189 | 10.929 | 21 | 11.305 | 33.064 | — | no |
| Área de Vigo - Pontevedra | 14 | 0 | 589.379 | 3.781 | 39.951 | 10.651 | 282 | 74.255 | 12.264 | 0,86 | no |
| Área de Granada | 31 | 0 | 550.974 | 27.050 | 53.790 | 10.623 | 39 | 22.294 | 29.690 | 0,98 | no |
| Área de Las Palmas De Gran Canaria | 4 | 0 | 544.034 | 6.554 | 56.173 | 10.441 | 159 | 13.034 | 25.417 | — | no |
| Área de Santa Cruz De Tenerife - La Laguna | 6 | 0 | 456.155 | 20.734 | 57.925 | 8.616 | 42 | 19.471 | 19.229 | — | no |
| Área de A Coruña | 10 | 0 | 431.318 | 21.388 | 38.637 | 6.085 | 28 | 23.040 | 10.252 | 0,99 | no |
| Área de Tarragona - Reus | 16 | 0 | 417.569 | 39.279 | 32.083 | 5.431 | 14 | 10.830 | 36.073 | 0,79 | no |
| Área de Donostia/San Sebastián | 13 | 0 | 417.290 | 10.872 | 28.156 | — | — | — | 10.475 | — | no |
| Área de Valladolid | 17 | 0 | 416.097 | 9.465 | 27.173 | 7.101 | 75 | 13.248 | 10.601 | 0,77 | no |
| Área de Pamplona | 18 | 0 | 376.994 | 29.781 | 34.337 | — | — | — | 19.667 | 1,18 | no |
| Área de Castellón De La Plana | 6 | 0 | 329.552 | 24.506 | 27.686 | 561 | 2 | 11.183 | 25.110 | — | no |
| Área de Santander - Torrelavega | 8 | 0 | 328.620 | 4.804 | 18.982 | 3.679 | 77 | 10.488 | 10.964 | 0,94 | no |
| Área de Córdoba | 1 | 0 | 323.262 | -4.100 | 27.042 | 12.157 | — | 5.153 | 5.276 | 0,72 | no |

Seis mayores áreas: 52,3 % del aumento de la población, 48,8 % del de los afiliados y 33,8 % del de las viviendas. Viviendas nuevas por cada 100 habitantes nuevos: 23 en esas áreas y 52 en el resto.
Lectura: la demanda se concentra en las grandes áreas en mayor proporción que la vivienda nueva. Es una descripción, no un efecto. Fuera de las grandes áreas pesan las segundas residencias y los municipios que pierden población, que inflan las viviendas por habitante nuevo.
Respuesta de la oferta (descriptiva): variación del log de las viviendas 2015-2025 sobre la del valor tasado 2015-2024, columna viv_sobre_precio de p5_areas.csv; no es una elasticidad, porque precio y cantidad se mueven a la vez.
Capacidad del suelo en desarrollo (SIU, MIVAU): viviendas previstas pendientes de materializar por hogar nuevo proyectado 2026-2040 en las seis mayores áreas con cobertura: 1,12 (con ejecución del 75 %: 0,84; con densidad un 50 % mayor: 1,68). Por debajo de 1, el suelo en desarrollo no basta ni para los hogares nuevos, sin contar el atraso; el suelo urbano consolidado (solares, rehabilitación, cambios de uso) queda fuera del SIU.
Red Natura 2000: 16,6 % de la superficie de las seis mayores áreas (media de áreas). Zona inundable a 100 años (SNCZI): 6,3 % (cota inferior: el SNCZI solo cubre los tramos estudiados). Las dos capas se solapan en parte y no se restan del SIU, que no da la localización de cada sector.
Detalle: p5_areas.csv y p5_municipios_area.csv.
<a id="p7"></a>
## P7. Series nacionales del informe ejecutivo

Descriptivo (C4), sin estimación: resume con identificador lo que dibuja el informe ejecutivo (output/v19/informe_ejecutivo). Topes de sellado de V18; último periodo 2026T2.

- Valor tasado: 2.355 €/m² en 2026T2, 12,1 % frente a 2008T1 en nominal y -15,2 % en real (deflactor del PIB).
- Viviendas terminadas: mínimo de 44.630 en 2016; 2,61 hogares nuevos por vivienda terminada en 2021-2025.
- Crédito para vivienda sobre el PIB: máximo de 61,8 % en 2010T2; 30,3 % en 2026T2.
- Eurostat (2015=100): España 101 %, zona del euro 59 % hasta 2026T2.

Detalle: p7_series_anuales.csv, p7_series_trimestrales.csv y p7_hpi_paises.csv.
<a id="p9"></a>
## P9. Mapas y cifras del informe ejecutivo para lectores no economistas (K32, 2026-12-06)

Descriptivo (C4), sin estimación. Mapas de Europa (países y regiones NUTS 2), de España por provincias, del área de Madrid por municipios y de los barrios de Madrid, Barcelona y València (secciones censales), y la serie de llegadas netas desde el extranjero con la proyección del INE. Provincias y comunidades selladas en v6 en gris rayado (Madrid abierta, K31); municipios y distritos sellados en V15 y V16 también. Topes de V18 abiertos en K31 (año máximo 2025). La proyección del INE es un supuesto, no una previsión. Tablas en output/v19/mapas/.

- V19-P9-EU-RANGO-PRECIO: Puesto de España entre los 27 de la UE por subida del precio real de la vivienda, 2015-2025: 10.0 puesto (1 = mayor subida).
- V19-P9-EU-RANGO-MIGRACION: Puesto de España entre los 27 de la UE por migración neta por 1.000 habitantes, 2025: 2.0 puesto (1 = mayor).
- V19-P9-EU-RANGO-PRECIO-2022: Puesto de España en la UE por subida del precio real de la vivienda, 2022-2025: 5.0 puesto (1 = mayor subida).
- V19-P9-EU-RANGO-MIGRACION-2022: Puesto de España en la UE por saldo migratorio medio por 1.000 habitantes, 2022-2025: 6.0 puesto (1 = mayor).
- V19-P9-EU-N-PRECIO-2022: Países de la UE con dato de precio real, 2022-2025: 26.0 países.
- V19-P9-EU-N-MIGRACION-2022: Países de la UE con dato de saldo migratorio, 2022-2025: 27.0 países.
- V19-P9-EU-CAPITALES-MAS-QUE-SU-PESO: Países de la UE (de 16 con dato) en los que la región de la capital se queda más empleo nuevo que su peso, 2015-2025: 14.0 países.
- V19-P9-EU-MADRID-PESO-EMPLEO: Peso de la Comunidad de Madrid en el empleo de España, 2015: 15.7042 %.
- V19-P9-EU-MADRID-PARTE-EMPLEO-CREADO: Parte del empleo creado en España 2015-2025 que está en la Comunidad de Madrid: 17.3305 %.
- V19-P9-EU-MADRID-KIS: Empleo en servicios intensivos en conocimiento, Comunidad de Madrid, 2025: 45.7 % del empleo.
- V19-P9-EU-ESPANA-KIS: Empleo en servicios intensivos en conocimiento, España, 2025: 38.0 % del empleo.
- V19-P9-EU-MADRID-PIB-HAB: PIB por habitante en paridad de poder de compra, Comunidad de Madrid, 2024 (UE = 100): 125.0627 índice UE-27 = 100.
- V19-P9-FLUJO-MEDIA-RECIENTE: Llegadas netas desde el extranjero, media anual 2022-2025: 652084.75 personas al año.
- V19-P9-FLUJO-MEDIA-2008-2013: Llegadas netas desde el extranjero, media anual 2008-2013: -25161.6667 personas al año.
- V19-P9-FLUJO-MEDIA-2014-2019: Llegadas netas desde el extranjero, media anual 2014-2019: 157057.8333 personas al año.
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
- V19-P9-PROV-PARQUE-CREC-MEDIANA: Crecimiento del parque por viviendas libres terminadas 2015-2023, mediana provincial (parque de 2015 estimado): 1.8378 % del parque de 2015 (de 0.8444 a 7.0341).
- V19-P9-PROV-PARQUE-CREC-MENOS-4: Provincias en las que el parque crece menos de un 4 % por viviendas libres terminadas, 2015-2023: 50.0 provincias.
- V19-P9-PROV-EMPLEO-FUERA-TOP5: Parte del empleo creado 2015-2025 fuera de las cinco provincias que más crean: 52.3899 % del empleo creado.
- V19-P9-PROV-TOP5-PESO-EMPLEO-2015: Peso en el empleo de 2015 de las cinco provincias que más empleo crean 2015-2025: 40.8819 % del empleo.
- V19-P9-PROV-TOP5FIJO-PESO-EMPLEO-2015: Peso en el empleo de 2015 de las cinco provincias con más empleo en 2015: 41.3743 % del empleo.
- V19-P9-PROV-TOP5FIJO-CUOTA-EMPLEO-NUEVO: Parte del empleo creado 2015-2025 en las cinco provincias con más empleo en 2015: 46.4058 % del empleo creado.
- V19-P9-PROV-TOP5FIJO-PESO-EMPLEO-FINAL: Peso en el empleo de 2025 de las cinco provincias con más empleo en 2015: 42.3605 % del empleo.
- V19-P9-MAD-POB-CAPITAL: Crecimiento de la población 2015-2025: Madrid (municipio): 11.6085 %.
- V19-P9-MAD-POB-RESTO-PROVINCIA: Crecimiento de la población 2015-2025: resto de la provincia de Madrid: 10.1759 %.
- V19-P9-MAD-POB-GUADALAJARA-TOLEDO: Crecimiento de la población 2015-2025: provincias de Guadalajara y Toledo: 9.4132 %.
- V19-P9-MAD-PENDIENTES-CAPITAL: Viviendas pendientes en el planeamiento por hogar nuevo previsto 2026-2040, Madrid (municipio): 0.8191 viviendas por hogar nuevo.
- V19-P9-BARRIOS-MADRID-P90-P10: Alquiler mediano por m²: secciones caras (percentil 90) frente a baratas (percentil 10), Madrid, 2024: 1.7733 veces.
- V19-P9-BARRIOS-MADRID-P10: Alquiler mediano por m², percentil 10 de las secciones, Madrid, 2024: 10.1486 €/m² al mes.
- V19-P9-BARRIOS-MADRID-P90: Alquiler mediano por m², percentil 90 de las secciones, Madrid, 2024: 17.9961 €/m² al mes.
- V19-P9-BARRIOS-BARCELONA-P90-P10: Alquiler mediano por m²: secciones caras (percentil 90) frente a baratas (percentil 10), Barcelona, 2024: 1.3982 veces.
- V19-P9-BARRIOS-BARCELONA-P10: Alquiler mediano por m², percentil 10 de las secciones, Barcelona, 2024: 11.2963 €/m² al mes.
- V19-P9-BARRIOS-BARCELONA-P90: Alquiler mediano por m², percentil 90 de las secciones, Barcelona, 2024: 15.7948 €/m² al mes.
- V19-P9-BARRIOS-VALENCIA-P90-P10: Alquiler mediano por m²: secciones caras (percentil 90) frente a baratas (percentil 10), València, 2024: 1.609 veces.
- V19-P9-BARRIOS-VALENCIA-P10: Alquiler mediano por m², percentil 10 de las secciones, València, 2024: 6.2444 €/m² al mes.
- V19-P9-BARRIOS-VALENCIA-P90: Alquiler mediano por m², percentil 90 de las secciones, València, 2024: 10.0473 €/m² al mes.
<a id="p10"></a>
## P10. Capacidad de oferta: mano de obra, antigüedad del parque, desplazamientos y segunda residencia

Descriptivo (C4), sin estimación, desde data/raw/v19/k39_20261206 (descargas oficiales del 2026-12-06, con manifiesto). Las reposiciones potenciales y la escala del plan estatal son calibraciones con supuestos declarados, no previsiones.

- Edad media aproximada de los ocupados de la construcción, 2025 (min: 2008): 45,0 años (38,1-43,8)
- Ocupados de la construcción con menos de 30 años, % (2025; min: 2008): 10,8 % de los ocupados del sector (25,2-15,1)
- Ocupados de la construcción con 50 años o más, % (2025; min: 2008): 38,0 % de los ocupados del sector (17,5-35,8)
- Ocupados de la construcción con nacionalidad extranjera, % (2025; min: 2015; max: todas las ramas): 25,3 % de los ocupados del sector (13,5-15,7)
- Parte del aumento de ocupados de la construcción 2015-2025 con nacionalidad extranjera: 53,0 % del aumento (53,0-70,0)
- Vacantes en la construcción, media trimestral 2025 (min: 2016; max: máximo anual): 6.449,2 puestos vacantes (1.718,5-7.171,0)
- Viviendas familiares en edificios construidos antes de 1961 (Censo 2021): 5.104.633,0 viviendas (3.049.983,0-—)
- Viviendas familiares en edificios construidos en 1961-1980 (Censo 2021): 7.938.844,0 viviendas
- Viviendas al año que cumplen 80-100 años de vida en 2026-2040 (todas las familiares): 86.073,4 viviendas/año (52.776,4-119.370,4)
- Viviendas principales al año que cumplen 80-100 años de vida en 2026-2040: 57.158,9 viviendas/año (30.731,2-83.586,6)
- Personas que dedican 40 minutos o más al día a ir al trabajo o al estudio, España: 43,7 % de quienes se desplazan
- Personas que dedican 40 minutos o más al día a desplazarse, municipio de Madrid (min y max: municipios de más de 50.000 habitantes del área): 65,0 % de quienes se desplazan (50,0-66,1)
- Personas que dedican 40 minutos o más al día a desplazarse, municipio de Barcelona (min y max: municipios de más de 50.000 habitantes del área): 61,2 % de quienes se desplazan (42,3-64,9)
- Personas que dedican 40 minutos o más al día a desplazarse, municipios de Guadalajara y Toledo (min y max: cada uno): 36,6 % de quienes se desplazan (35,5-37,7)
- Personas que dedican 40 minutos o más al día a desplazarse, municipio central de otras siete grandes áreas (mediana; min y max): 47,3 % de quienes se desplazan (40,5-51,4)
- Hogares residentes con segunda residencia (ECEPOV 2021): 2.916.000,0 hogares
- Segundas residencias de hogares residentes situadas en otra comunidad autónoma, %: 34,4 % de los hogares con segunda residencia
- Hogares con segunda residencia que la usan 60 días o más al año, %: 41,1 % de los hogares con segunda residencia
- Segundas residencias de hogares residentes sobre las viviendas no principales del Censo 2021: 36,1 %
- Viviendas al año que pagaría la parte de construcción y adquisición del Plan Estatal 2026-2030 si cubriera el coste completo de construir (90 m², sin suelo): 4.525,3 viviendas/año (3.782,5-5.656,6)
- Coste de construcción de una vivienda de 90 m² construidos, sin suelo: 123.750,0 euros (99.000,0-148.050,0)

Detalle: p10_mano_obra.csv, p10_parque_antiguedad.csv, p10_desplazamientos_areas.csv, p10_desplazamientos_resumen.csv.

## Límites

- Diez provincias selladas no se leen; las cifras provinciales cubren 52 provincias (50 con dato de precio), Madrid incluida. Los totales nacionales incluyen todas.
- La proyección del INE no reacciona a los precios ni a la vivienda disponible; su caída de hogares nuevos depende sobre todo del supuesto migratorio.
- El coste mínimo es una calibración (juicio experto) con fuentes sectoriales; el valor tasado mezcla obra nueva y usada (P6 lo repite con la vivienda de hasta 5 años).
- Nada de este informe es una estimación de un efecto. Capa C4.
