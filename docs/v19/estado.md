# V19 · Estado (ampliación a posteriori)

## Hecho
- 2026-12-05 · Preguntas del autor (decisiones K1): cuándo deja de ser construir la solución, concentración del empleo y de la demanda, cuándo terminaría, y fuentes por autoridad y nivel.
  - src/v19/umbral_concentracion.py → output/v19/ (informe.md, p1_calendario_nacional.csv, p1_umbral_provincial.csv, p1_umbral_municipal.csv, p2_*.csv, hechos.json con 30 cifras V19-*, resultado.json). Guarda de fuga v6 (K2).
  - cifras_clave admite V19-* desde output/v19/hechos.json (src/v5/cifras_clave.py, src/v13/check_v13.py, tests/test_k4a_cifras.py; render.py escribe la unidad «año natural» sin separador de millares). ERRATA del 2026-12-05. Ninguna cifra anterior cambia (comprobado con git diff: solo filas V19- añadidas).
  - Documento final: parte IV bis (docs/documento_final/plantilla/23_construir_concentracion.md), párrafo en el resumen ejecutivo y en el inglés, y anexo F (95_anexo_f_bibliografia.md). Bibliografía completa: docs/v19/bibliografia_autoridad.md (34 entradas).
  - Resultados principales: al ritmo actual (83.700/año) la brecha no se cierra antes de 2041; con el triple, en 2038 (2037-2040); con el triple y movilizando vacías, en 2032. La formación de hogares proyectada cae de 1.024.156 (2026-2030) a 463.511 (2036-2040). Precio frente a coste: solo 5 de 41 provincias superan 1,25 veces el coste central; 100 municipios grandes superan el coste. Empleo: las cinco provincias no selladas con más empleo reúnen el 35,9 % del aumento de 2019-2025 frente al 30,4 % de 2002-2007; convergencia beta positiva (divergencia) en 2014-2025.

## Siguiente (tareas del autor o de una sesión con acceso)
- Verificar en Crossref y Scimago las referencias nuevas (bibliografía, entradas 19 y 23-26) y leer los originales marcados como no leídos (BdE IA 2025 cap. 2 completo, Semestre Europeo 2025-2026, OCDE Brick by Brick, FMI Article IV, Defensor del Pueblo 2026).
- Coste de construcción por provincia con una fuente oficial o colegial (sustituiría la calibración K3).
- Decidir si se abre Madrid (muestra sellada v6) para la concentración del empleo, o si se espera a la evaluación sellada.

## Subagentes y tokens
- Ninguno (trabajo hecho en la sesión principal).
