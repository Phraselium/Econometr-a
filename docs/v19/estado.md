# V19 · Estado (ampliación a posteriori)

## Hecho
- 2026-12-05 · Preguntas del autor (decisiones K1): cuándo deja de ser construir la solución, concentración del empleo y de la demanda, cuándo terminaría, y fuentes por autoridad y nivel.
  - src/v19/umbral_concentracion.py → output/v19/ (informe.md, p1_calendario_nacional.csv, p1_umbral_provincial.csv, p1_umbral_municipal.csv, p2_*.csv, hechos.json con 30 cifras V19-*, resultado.json). Guarda de fuga v6 (K2).
  - cifras_clave admite V19-* desde output/v19/hechos.json (src/v5/cifras_clave.py, src/v13/check_v13.py, tests/test_k4a_cifras.py; render.py escribe la unidad «año natural» sin separador de millares). ERRATA del 2026-12-05. Ninguna cifra anterior cambia (comprobado con git diff: solo filas V19- añadidas).
  - Documento final: parte IV bis (docs/documento_final/plantilla/23_construir_concentracion.md), párrafo en el resumen ejecutivo y en el inglés, y anexo F (95_anexo_f_bibliografia.md). Bibliografía completa: docs/v19/bibliografia_autoridad.md (34 entradas).
  - Resultados principales: al ritmo actual (83.700/año) la brecha no se cierra antes de 2041; con el triple, en 2038 (2037-2040); con el triple y movilizando vacías, en 2032. La formación de hogares proyectada cae de 1.024.156 (2026-2030) a 463.511 (2036-2040). Precio frente a coste: solo 5 de 41 provincias superan 1,25 veces el coste central; 100 municipios grandes superan el coste. Empleo: las cinco provincias no selladas con más empleo reúnen el 35,9 % del aumento de 2019-2025 frente al 30,4 % de 2002-2007; convergencia beta positiva (divergencia) en 2014-2025.

- 2026-12-05 · Segunda orden del autor: «¿No hay un límite en el que se agota el suelo?» y panel crítico con todas las perspectivas. 14 críticas en docs/v19/critica/ (economía urbana, econometría, promoción y construcción, derecho urbanístico, ciencia política, sociología, filosofía, geografía, informes oficiales, banca, urbanismo municipal, agua y territorio, Hacienda, demografía); síntesis en docs/v19/critica/sintesis.md.
  - Revisión V19.1 (decisiones K7-K14): topes de sellado de V18 y municipios por código INE; coste mínimo de Glaeser y Gyourko con suelo y margen; rampa; rejilla de incertidumbre; niveles absolutos; contraste de Gibrat; P4 suelo (solares del Catastro y precio del suelo). 37 cifras V19-* (ERRATA del 2026-12-05, segunda fila). Método: docs/v19/metodologia.md (copiado a metodologia/ por make publicacion).
  - Resultados V19.1: el triple desde 2026 cierra la brecha central en 2038, pero con una rampa realista quedan unas 190.000 en 2041; en la rejilla, el triple no cierra antes de 2041 en el 41 % (constante) y el 78 % (rampa) de las combinaciones. Precio frente a coste mínimo (2024): 3 de 39 provincias por encima de 1,25 y 29 por debajo de 0,75, con el 51 % del atraso. Suelo: no se agota a escala nacional (unos 7 millones planificados frente a unos 3,37 millones necesarios a 2041); el suelo subió más que la vivienda en 22 provincias. Gibrat: solo 2014-2019 y 2014-2024 sin ponderar son distintas de cero.
  - MCP del INE: configurado en .mcp.json, pero servicios.ine.es está bloqueado en la nube; el directorio de conectores no tiene servidores de datos públicos (Eurostat, BdE, OCDE, Catastro).

- 2026-12-05 · V19.2 (orden del autor: «Hazlo todo»; K15-K19). Madrid abierta y registrada (docs/v19/aperturas_v6.json). src/v19/areas_suelo.py: áreas urbanas (aproximación propia hasta tener el Atlas del MIVAU), demanda frente a vivienda nueva y solares, precio por área y respuesta descriptiva de la oferta; 7 cifras V19-P5-*. Con Madrid, las cinco mayores provincias reúnen el 51 % del aumento del empleo de 2019-2024; las seis mayores áreas, el 72 % del aumento de la población de 2015-2025 y el 46 % del de las viviendas, con el 10 % de los solares. Guía de revisión humana: docs/v19/revision_externa_v19.md. Descargas oficiales en curso en el PC del autor (K17).

- 2026-12-05 · V19.2, integración de las descargas (K20-K24): áreas oficiales del MIVAU (68 grandes áreas analizadas), capacidad del SIU con escenarios de densidad y ejecución, Red Natura 2000, escenarios migratorios del INE y EUROPOP2023 (P6), precio de la vivienda de hasta 5 años (P6) y verificación en Crossref (162 de 164 DOI). 55 cifras V19-* (43 + 12 P5). Zonas inundables del SNCZI integradas tras la descarga manual del autor: 5,6 % de la superficie de las seis mayores áreas a 100 años (cota inferior). Resultados: seis mayores áreas, 69 % del aumento de la población y 44 % del de las viviendas; 1,04 viviendas pendientes en el SIU por hogar nuevo (0,78-1,57); producción que cierra a 2041, 174.000-275.000 al año según la migración.

- 2026-12-05 · Verificación bibliográfica cerrada (K24-K25): 162 de 164 DOI en Crossref; 144 con cuartil Scimago (32 del año de publicación, 112 con SJR 2025 como aproximación). Zonas inundables integradas.

- 2026-12-05 · Informe ejecutivo, versión 2 (K26): 28 páginas apaisadas con hilo conductor, debate público y medidas contrastados, contraste con las instituciones y 50 fuentes numeradas con enlace. P7: 11 cifras V19-P7-* (src/v19/series_nacionales.py; en `make v19` antes de cifras_clave). PDF en output/v19/informe_ejecutivo/informe_ejecutivo.pdf.

- 2026-12-05 · K27: informe ejecutivo v3 (31 páginas): densidad reequilibrada, cinco ciclos, España frente a la UE, sección «Lo que mide la econometría» (3 páginas), titularidad y zonas tensionadas. Artifact y PDF actualizados.
- 2026-12-05 · K28: lectura independiente (tres lectores), página «Lo que cuesta entrar», movil.html; veredictos V17 corregidos como lectura de enunciados propios.
- 2026-12-05 · K29: ECP revisada del INE adoptada (V19-P8-*, src/v19/revisiones_ine.py, ERRATA); sin datos posteriores al tope de sellado.
- 2026-12-05 · K30: seis publicaciones de 2026 (BdE IEF otoño, Defensor del Pueblo, FMI WP 2026/065, Pérez García, Fedea DT 2026/02, IZA 18666) en bibliografía e informe; tres limitaciones.
- 2026-12-05 · K31: corte abierto (2026T3, 2025, 2026-09) por orden del autor; 12 pruebas selladas (V18 ×7, V15 ×5) cerradas sin evaluar. Base actualizada (paso A 324 filas, paso B 16) y V18 reestimado: 9 de 108 cifras cambian, ninguna de clase; V19-K31-* en cifras_clave e informe. MIVAU, choques BCE y Eurostat sin edición nueva. Detalle: docs/v19/reestimacion/estado.md.

- 2026-12-06 · K32: informe ejecutivo para lectores no economistas: una idea por página, glosario, épocas comparadas en llano, «de cada 100 hogares nuevos», 7 mapas (Europa, España, Madrid, barrios) y páginas de concentración del empleo, llegada de población y largo plazo. src/v19/mapas.py y svgmapa.py; 36 cifras V19-P9-*; 35 páginas.
- 2026-12-06 · K32 bis: terminología económica canónica y estructura piramidal en seis secciones con respuesta primero e índice al principio; 26 páginas más portada, sin cifras nuevas.
- 2026-12-06 · K32 ter: gráficos a todo el ancho con conclusiones numeradas; anexo técnico (págs. 22-25) reescrito; pies sin rutas ni identificadores, que pasan a trazabilidad.csv.

## Siguiente (tareas del autor o de una sesión con acceso)
- Comprobar en Crossref el DOI de De la Roca y Puga (2017) (10.1093/restud/rdw031) desde un equipo con acceso.
- Revisar el informe ejecutivo (K32) y comprobar los enlaces del anexo de fuentes desde un navegador (desde la nube no se pueden abrir).
- Lo pendiente del panel (sintesis.md, sección 3): veredictos de las partes II, VII y VIII; medidas fiscales de 2026 y coste público en la parte VII; tabla de efectos distributivos; ECV por quintil; escenarios migratorios de la AIReF.
- Leer los originales marcados como no leídos (BdE IA 2025 cap. 2 completo, Semestre Europeo 2025-2026, OCDE Brick by Brick, FMI Article IV, Defensor del Pueblo 2026).
- Coste de construcción por provincia con una fuente oficial o colegial (sustituiría la calibración K3).

## Subagentes y tokens
- V19.0: ninguno. V19.1: 14 subagentes críticos (uno por perspectiva, solo escritura en docs/v19/critica/; sin recuento de tokens disponible en la sesión).

- 2026-12-06 · K32 quinquies: ronda 1 del bucle de revisión aplicada (26 págs + portada). Siguiente: ronda 2 y página del debate con el recuento de prensa.
- 2026-12-06 · K33: revisión de coherencia en diez puntos del autor, apertura de las diez provincias v6 restantes, conciliación de 33 magnitudes con comprobación en `make check` (src/v19/conciliacion.py). Sin ERRATA (nada compartido aún). Siguiente: recuento de prensa (GDELT, 3 meses) y ronda 3 de revisión.
- 2026-12-06 · K34: 16 correcciones de la revisión independiente aplicadas (producción libres + protegidas, municipios V15/V16 abiertos para lo descriptivo, hueco de hogares 2025T4, fuentes). Conciliación 39/0, checks y pruebas en verde. Siguiente: el autor revisa el antes y después; luego publicar el artifact y el PDF; GDELT desde el PC.
- 2026-12-06 · K35: segunda revisión independiente (4 revisores) y correcciones A-K aprobadas por el autor. Conciliación 42/0; checks y 48 pruebas en verde. Siguiente: visto bueno del autor al antes y después; publicar artifact y PDF.

- K36 (2026-12-06): correcciones L-W de la tercera revisión (equipo rojo) aplicadas; conciliación 46/0, checks y pruebas en verde; PDF de 27 páginas sin desbordes. Siguiente: visto bueno del autor antes de publicar el artifact y el PDF definitivo.
- K37 (2026-12-06): reestimación con los bloques de V15/V16 abiertos; ninguna clase difundida cambia; E1-R1 y E6-R1 estimados por primera vez (asociación). Clase de E1-R4 (ASOCIACIÓN) confirmada por el autor. Siguiente: decisión del autor sobre la regla B4 no realizable; réplica I8 con la muestra nueva; publicar solo con su visto bueno.
