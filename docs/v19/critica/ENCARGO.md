# V19 · Encargo del panel crítico (2026-12-05)

El autor (Borja Romero, economista) pide «llegar a la verdad, no pasar nada por alto»: un panel de críticos con funciones distintas revisa el
estudio de vivienda de España del repositorio. Cada crítico trabaja solo, sin ver a los demás, y escribe un único fichero
`docs/v19/critica/<rol>.md`.

## Qué leer (en este orden; lee lo necesario para tu función)
1. `publicacion/documento_final/documento_final.md`: resumen ejecutivo, partes I a IX, parte IV bis (V19: cuándo deja de ser construir
   la solución, concentración del empleo y de la demanda) y anexos que te afecten.
2. `output/v19/informe.md` (tabla por provincia) y `docs/v19/decisiones.md` (supuestos K1-K6), `docs/v19/bibliografia_autoridad.md`.
3. `metodologia/capas.md` (capas C1-C4) y, si te sirve, `docs/literatura.md`, `docs/v18/bib/`, `output/v17/auditoria/`.
4. Pregunta nueva del autor: «¿No hay un límite en el que se agota el suelo?». Tenla en cuenta si te toca.

## Reglas
- Español. Neutralidad: evalúas afirmaciones, supuestos y métodos, nunca personas ni partidos; sin lenguaje partidista ni valorativo.
- Critica también lo que parece favorable a cualquier postura. Si algo está bien, dilo en una línea y sigue.
- No inventes cifras. Si citas un informe externo, da título, organismo, fecha y URL, y marca «no leído en el original» si solo viste un resumen.
  Citas literales de 15 palabras como máximo.
- No modifiques ningún fichero salvo el tuyo. No ejecutes `make` ni scripts que escriban en el repositorio. No leas `data/sealed`.
- Extensión: 800-1.500 palabras.

## Formato del fichero
```
# Crítica · <rol>
Veredicto en una frase.
## Hallazgos
1. [ALTA|MEDIA|BAJA] Título corto.
   - Qué dice el estudio (con la sección o el fichero).
   - Por qué falla, falta o puede engañar.
   - Qué dato, prueba o lectura lo zanjaría.
   - Propuesta concreta (qué cambiar en el texto o qué análisis añadir).
...
## Lo que el estudio no ve desde mi función
## Qué está bien (máximo 5 líneas)
```
Al terminar, devuelve solo: la ruta del fichero y un resumen de 200 palabras como máximo con los hallazgos de gravedad ALTA.
