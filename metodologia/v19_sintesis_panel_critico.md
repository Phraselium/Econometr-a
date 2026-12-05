<!-- Generado por `make publicacion` desde docs/v19/critica/sintesis.md. No editar a mano: se regenera y un test lo comprueba. -->

# V19 · Síntesis del panel crítico (2026-12-05)

Catorce críticas independientes de la primera versión de la parte IV bis (encargo en ENCARGO.md; una por fichero en esta carpeta). Cada perspectiva leyó el repositorio y los documentos oficiales que pudo; las fuentes que no leyó en el original van marcadas en su fichero. Aquí se decide qué se hace con cada hallazgo:

- **Aceptado:** cambia el código, las cifras o el texto en V19.1 (decisiones K7-K14).
- **En parte:** se recoge el argumento, pero no la propuesta completa (se dice por qué).
- **Pendiente del autor:** cambia partes ya publicadas, exige datos que el entorno no alcanza o es una decisión de alcance. No se toma aquí.
- **Rechazado:** no se sostiene o contradice una regla del proyecto (se dice cuál).

La regla para decidir no ha sido quién lo dice ni cuántos lo dicen, sino si el argumento se sostiene con los datos y las normas del proyecto. Cuando varias perspectivas llegan a lo mismo por caminos distintos, se cuenta como una sola razón con más apoyo, no como varias.

## 1. Lo que cambió el resultado

| Hallazgo | Quién | Decisión | Qué se hizo |
|---|---|---|---|
| El coste de Glaeser y Gyourko incluye el suelo (20 % de la suma) y un margen del 17 %; la banda 0,75-1,25 es «precio no distinto del coste» | economista urbano 1, promotor 2, econometrista 6 | Aceptado | K8: coste mínimo = construcción × 1,25 × 1,17; bandas del original; se retira «por debajo del coste con cualquier supuesto» |
| La base de la construcción (material o por contrata) no está definida; 1.645 €/m² es techo de Cataluña | promotor 3 | Aceptado | K8: construcción por contrata, €/m² construido; extremo bajo con UVE, IVE y UPV (unos 1.100) |
| Costes blandos y financieros que faltan | promotor 3, financiador 5, técnico municipal 2 | En parte | Sensibilidad de +15 % en la nota de la cifra; las cargas de urbanización y cesión no se suman porque el coste de Glaeser y Gyourko es el de un solar urbanizado: se dice en metodologia |
| La producción no salta al triple en 2026; plazos de licencia, obra y suelo | promotor 1, jurista 1, técnico municipal 1, geógrafo 4, economista urbano 6 | Aceptado | K9: rampa (la actual hasta 2027, subida lineal hasta 2031). Con la rampa, el triple no cierra la brecha central antes de 2041 |
| La incertidumbre del calendario no se propaga; falsa precisión | econometrista 4 | Aceptado | K11: rejilla de 27 combinaciones; brechas redondeadas a decenas de millar; se retira el «año en que el flujo cae por debajo de la producción actual» (margen de unas 600 viviendas) |
| Lectura de 2025 por encima de los topes de V15 y V16 y municipios en bloques sellados | econometrista 2 | Aceptado | K7: EPA y valor tasado hasta 2024 (sellado.tope); municipios cruzados por código INE y filtrados con mascara_v15_v16 (43 fuera) |
| «Convergencia beta» mal nombrada; depende de la ventana | econometrista 3 | Aceptado | K12: contraste de Gibrat en cinco ventanas, MCO y ponderado; con 3 y 10 provincias. Sin ponderar, solo 2014-2019 y 2014-2024 son distintas de cero; ponderada, ninguna |
| Lenguaje de efecto en C4 («construir solo alivia», «no procede de la escasez») | econometrista 5, sociólogo 2, técnico municipal 8, lector 3 | Aceptado | Texto reescrito en términos del cociente; se dice que un cociente bajo es compatible con infravivienda y hacinamiento |
| La regla de parada en cantidad no es económica | economista urbano 3, filósofo 1, politólogo 10 | Aceptado | La brecha pasa a «condición necesaria»; el criterio económico es la convergencia del precio al coste mercado a mercado |
| Los dos criterios no se cruzan | economista urbano 2, financiador 2 | Aceptado | Nueva cifra: parte del atraso en provincias por debajo de 0,75 (51 %) |
| Base de producción por debajo de las cifras oficiales | lector 1, economista urbano 9 | Aceptado | K10: calendario por niveles absolutos (150.000 a 300.000) y las tres bases citadas |
| «¿Se agota el suelo?» sin respuesta | geógrafo 1, 2, 3 y 5; lector 2; técnico municipal 3; jurista 2; ambiental 3; filósofo 6; economista urbano 4 | Aceptado | K13: apartado 5 de la parte IV bis y P4 en output/v19 con solares del Catastro, precio del suelo y documentos oficiales; tres límites separados |
| Cifras sin conciliar entre las partes III, IV y IV bis | econometrista 1 | En parte | Párrafo que explica las diferencias. La tabla puente con cifras queda pendiente: exige recalcular V17 con los supuestos de V19 |
| «5 de 41» cuando solo 39 tienen dato | econometrista 11 | Aceptado | Se escribe «de las 39 provincias con dato» |

## 2. Lo que se recoge en el texto, sin cifra nueva

| Hallazgo | Quién | Decisión |
|---|---|---|
| Agua (art. 25.4 de la Ley de Aguas), zonas inundables, ocupación neta de suelo cero | ambiental 1, 2 y 4; jurista 2; geógrafo 9 | En parte: se dicen como límites no medidos. Cruzar el SNCZI con el Catastro queda como tarea |
| Financiación del triple y riesgo de sobreoferta tras el cierre | financiador 1 y 3; politólogo 3 | En parte: apartado 6. La cuenta de 40.000 millones del panel usa supuestos propios y no entra como cifra |
| La caída de hogares es el supuesto migratorio; la concentración proyectada es del método | demógrafo 1 y 2; geógrafo 7 | Aceptado en el texto y en la nota de la cifra; la rejilla ±20 % lo cubre en parte. Escenarios migratorios del INE, pendientes (servicios.ine.es bloqueado en la nube) |
| La proyección es endógena al precio | demógrafo 3; economista urbano 3 | Aceptado en el texto |
| Valor tasado medio frente a obra nueva; composición; sesgo de tasación | promotor 4; lector 3; financiador 4 | Aceptado en el texto. La serie de vivienda de hasta dos años por provincia no está en el repositorio |
| La provincia no es el mercado de trabajo | economista urbano 5; geógrafo 6 | Aceptado en el texto; áreas urbanas, pendiente |
| Sin Madrid se infravalora la concentración | politólogo 9; ambiental 8 | Ya estaba; se mantiene (K2) |
| Disimilitud sin referencia de ruido | econometrista 7 | Aceptado en la nota; el bootstrap con el error de la EPA queda pendiente |

## 3. Pendiente del autor

| Hallazgo | Quién | Por qué no se hace aquí |
|---|---|---|
| El objeto de los veredictos de las partes II, VII y VIII cambia entre V17 y el documento final | politólogo 1 | Cambia veredictos publicados en la 1.0: exige ERRATA y decisión del autor |
| Las medidas fiscales de vivienda del otoño de 2026 (según el panel, RDL 29/2026) y una columna de coste público en la parte VII | hacienda 1 y 2; jurista 5 | Amplía la auditoría de medidas (parte VII); hay que leer la norma en el BOE antes de auditarla |
| Coste público mínimo por provincia donde el precio no cubre el coste | hacienda 4; promotor 6 | Exige módulos de vivienda protegida por comunidad y una decisión sobre qué subvención se cuenta |
| Quién gana y quién pierde con cada respuesta; frases citables solas | politólogo 2 y 4; sociólogo 3 y 8 | Cambio de alcance del documento; se propone una tabla de efectos distributivos en una versión siguiente |
| Acceso por quintil de renta (ECV) y hacinamiento | sociólogo 1, 4 y 7 | Datos de la ECV no integrados en la base |
| Escenarios de Eurostat y la AIReF; comparador europeo | demógrafo 7; lector 5 | Fuentes no descargables desde la nube |
| Registro de especificaciones y control de falsos descubrimientos para V19 | econometrista 9 | V19 es C4 sin contraste confirmatorio; si el autor quiere promover algo, debe pasar por el Registry |
| Cinco provincias con más déficit elegidas por el resultado | econometrista 8 | Se mantiene como descripción; una versión con una regla fijada de antemano queda como tarea |

## 4. Rechazado o rebajado

| Hallazgo | Quién | Por qué |
|---|---|---|
| El sistema de capas está hecho para que nada propio suba y nada publicado cambie | filósofo 4 | Es la regla del autor para evitar la búsqueda de especificaciones; las cifras sí cambian con ERRATA. Se deja constancia, no se cambia la regla |
| Ordenar por autoridad antepone el emisor a la evidencia | filósofo 5 | El orden lo pidió el autor; el anexo F ya dice que la autoridad no sustituye a la evidencia. Se acepta la otra mitad: las fuentes no leídas se marcan como tales |
| El rótulo «juicio experto» readmite lo excluido | filósofo 3 | Es el rótulo del proyecto para calibraciones (V18); se mantiene, con los supuestos declarados en cada cifra |
| Agua urbana como límite agregado | ambiental 7 (el propio panel lo rebaja) | De acuerdo: el agua es límite local, no nacional; así se escribe |

## 5. Conclusión del panel, tras la revisión

1. Cerrar la brecha de stock es necesario, no suficiente. Con una subida realista de la producción, ni el triple la cierra antes de 2041, y la incertidumbre demográfica pesa más que el escenario de producción.
2. El criterio económico es el precio frente al coste mínimo, mercado a mercado. Con el valor tasado medio de 2024, solo unas pocas provincias lo superan con holgura, y la mitad del atraso está donde el precio queda por debajo de 0,75 veces el coste: allí la producción a precio de mercado no es el instrumento.
3. El suelo no se agota a escala nacional. Escasea en los polos y lo que limita es el planeamiento, la gestión, el plazo y, en el litoral, el agua y la inundabilidad.
4. La concentración del empleo sube en las expansiones y baja en las recesiones; no hay tendencia de largo plazo distinguible del ciclo, y no hay fecha de fin.

## 6. Después de la síntesis (V19.2, 2026-12-05)

El autor ordenó los cinco cambios propuestos y la apertura de Madrid («Hazlo todo»). Con ello:

- «La provincia no es el mercado de trabajo» (economista urbano 5; geógrafo 6) pasa de pendiente a hecho: sección 5 bis y P5, por áreas urbanas.
- «Sin Madrid se infravalora la concentración» (politólogo 9; ambiental 8): Madrid entra en todas las cuentas (K15). Con ella, la cuota de las cinco mayores provincias en el aumento del empleo de 2019-2024 supera la mitad, y la pendiente de Gibrat ponderada de 2002-2024 es positiva.
- El suelo de los polos (geógrafo 1-5; técnico municipal 3) se mide con datos propios del Catastro por área; el SIU y las restricciones ambientales llegan de las descargas hechas en el PC del autor (K17).
- La revisión humana externa tiene una guía (docs/v19/revision_externa_v19.md).

Integración de las descargas (V19.2, K20-K24):

- Áreas oficiales del MIVAU en lugar de la aproximación: las seis mayores áreas reunieron el 69 % del aumento de la población y el 44 % del de las viviendas.
- Capacidad neta del suelo (técnico municipal 3; geógrafo 2; promotor 4): el suelo en desarrollo del SIU da en las seis mayores áreas 1,04 viviendas pendientes por hogar nuevo (0,78 con ejecución parcial; 1,57 con más densidad), sin el atraso. 10 de 65 grandes áreas con cobertura no llegan a 1.
- Escenarios migratorios (demógrafo 1-3): la producción que cierra a 2041 va de unas 174.000 a 275.000 viviendas al año según el escenario del INE; con saldo bajo, el triple cierra en 2036; con saldo alto, no.
- Precio de la vivienda reciente (promotor 2; economista urbano 3): con la vivienda de hasta 5 años, 5 provincias superan 1,25 veces el coste (se añade Málaga).
- Zonas inundables (agua y territorio 2): 5,6 % de la superficie de las seis mayores áreas a 100 años, cota inferior. Cuartiles Scimago: tabla de 2025 descargada; pendiente de decidir si sirve como aproximación.
