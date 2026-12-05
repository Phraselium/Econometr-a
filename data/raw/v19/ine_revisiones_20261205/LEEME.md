# Revisiones de la ECP (INE), descargadas el 2026-12-05

Extracto literal de dos series de la API Tempus del INE, descargadas en el PC del autor (la nube bloquea servicios.ine.es).
Solo se guardan los registros que usa V19-P8 (src/v19/revisiones_ine.py); el JSON completo queda en el PC del autor
(C:\Users\Usuario\ine_actualizacion_vivienda_20261205\raw\) con el sha256 de la columna sha256_fichero_original.

- ECP320: población residente, total nacional (tabla 56934). 1-1-2026 revisado: 49.618.622 (la edición guardada en
  data/raw/ine_ecp_nacional.csv tenía 49.596.376, provisional).
- ECP355533: hogares en viviendas familiares, total nacional (tabla 60131). 1-1-2026: 19.761.683 (antes 19.762.059).
- fk_tipodato es el código del INE tal como viene; no se ha comprobado su tabla de significados.
- Los registros posteriores al tope de sellado de V18 (1-4-2026 en adelante) se descargaron pero NO se adoptan.
