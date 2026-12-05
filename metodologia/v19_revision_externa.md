<!-- Generado por `make publicacion` desde docs/v19/revision_externa_v19.md. No editar a mano: se regenera y un test lo comprueba. -->

# V19 · Paquete para revisión humana externa (parte IV bis)

El panel de catorce perspectivas de docs/v19/critica/ lo formaron agentes, no evaluadores humanos. Esta guía está pensada para que dos o tres revisores con nombre y apellidos repitan el ejercicio. Así la parte IV bis puede presentarse con el nivel de control de un informe institucional. Se envía junto con revision_externa/2_0/, que cubre el resto del documento final.

## Qué se pide

Un informe de dos a cuatro páginas por revisor, con hallazgos numerados y gravedad (alta, media o baja) y, para cada uno, la prueba que lo zanjaría. La plantilla es la del panel (docs/v19/critica/ENCARGO.md). Se pide un veredicto: publicable como está, publicable con cambios o no publicable.

## Perfiles recomendados

1. **Economía urbana o de la vivienda, con publicaciones revisadas sobre oferta y precio.** Revisa el criterio de precio frente a coste mínimo, las áreas urbanas y la respuesta de la oferta.
2. **Demografía o estadística oficial.** Revisa el uso de la Proyección de Hogares del INE, el reparto municipal de los hogares y la sensibilidad migratoria.
3. **Urbanismo o derecho urbanístico, con experiencia en gestión municipal.** Revisa el apartado del suelo: límites de planeamiento, gestión, plazos, agua e inundabilidad.

Ningún revisor debe haber participado en el estudio ni tener un interés económico en sus conclusiones (promoción, banca, tasación o administración que gestione las medidas auditadas). Si lo tiene, debe declararlo.

## Qué leer

| Orden | Documento | Para qué |
|---|---|---|
| 1 | publicacion/documento_final/documento_final.md, parte IV bis | El texto que se publica |
| 2 | metodologia/v19_metodologia.md | El método, los supuestos y los límites |
| 3 | metodologia/decisiones_v19.md | Cada decisión con su motivo (K1-K19) |
| 4 | metodologia/v19_sintesis_panel_critico.md | Lo que ya se criticó y qué se hizo con ello |
| 5 | output/v19/informe.md y output/v19/*.csv | Tablas completas por provincia, municipio y área |
| 6 | docs/v19/bibliografia_autoridad.md | Fuentes con su estado de lectura y de verificación |

## Cómo reproducir

Sin red: `make v19` regenera output/v19/, las cifras V19-* de output/v5/cifras_clave.csv y el documento final. Tarda menos de un minuto. Las cifras de la parte IV bis salen todas de output/v19/hechos.json.

## Preguntas concretas para los revisores

1. ¿Es razonable el coste mínimo de producción (construcción por contrata × 1,25 × 1,17) para España, y el rango de 1.100 a 1.645 €/m²?
2. ¿Sesga la comparación usar el valor tasado medio de toda la vivienda libre, y no el de la obra nueva? ¿En qué dirección?
3. ¿Son aceptables las áreas urbanas aproximadas (núcleos de 100.000 habitantes y 25 km) mientras no se usen las del Atlas del MIVAU? ¿Cambian las conclusiones de la sección 5 bis?
4. ¿Qué sensibilidad migratoria debería ser la referencia: la rejilla de ±20 % o los escenarios de Eurostat?
5. ¿Se sostiene la lectura de que el suelo no se agota a escala nacional y sí escasea en los polos, con las fuentes citadas?
6. ¿Hay alguna frase de la parte IV bis que diga más de lo que permiten los datos o que pueda citarse sola a favor de una postura?
7. ¿Qué cambio, si solo pudiera hacerse uno, mejoraría más esta parte?

## Lo que el autor ya sabe que falta

La sección 3 de la síntesis del panel y la sección «Siguiente» de docs/v19/estado.md lo enumeran, con lo que espera datos que la nube no puede descargar.

Después de V19.2 quedan dos tareas manuales: las zonas inundables del SNCZI (descarga con verificación en la web del MITECO; luego data/raw/v19/_scripts/c2_restricciones_calculo.py) y los cuartiles Scimago en docs/v19/verificacion_referencias.csv. Preguntas añadidas para los revisores: ¿es razonable el escalado de hogares por población entre escenarios migratorios (K22)? ¿Es el SIU (viviendas pendientes) la medida adecuada de capacidad del suelo en desarrollo, y son razonables los factores 0,75 y 1,5 (K21)?
