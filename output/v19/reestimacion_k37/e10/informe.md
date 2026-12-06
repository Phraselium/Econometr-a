# E10 · Grandes tenedores y alquiler municipal (asociación transversal)

*análisis V18; capa C4; pre-registro interno plan-replicacion-v18.*

## Lectura

- **E10-X1** NO ESTIMABLE (tres cortes de titularidad; tarea del autor: puntos 9, 10, 7 y 6).
- **E10-A1** (1817 municipios no sellados en v6 (V15 y V16 abiertos, V19 K37), 38 provincias): coeficiente 1.166 % del alquiler por m² por punto de viviendas de grandes tenedores (IC95 t [0.225; 2.108]; p Webb 0.014; Conley 10 km 0.269).
- **E10-A1-d** (variación 2019-2024, 1607 municipios): 0.172 (IC95 t [-0.261; 0.604]; p Webb 0.470).
- **ASOCIACIÓN** (tope): sin variación exógena y con el orden temporal invertido. El % de grandes tenedores es una cota inferior (tramo contado dentro del municipio). V17: titulares de más de 10 viviendas con el 4,2 % del parque (Catastro 2026; V17-AUD-OT-CAT-GT-PARQUE-2026) y entre el 2 y el 12 % del alquiler habitual con supuestos; no se duplica.

## Tabla de especificaciones

| id | estado | N | G | resultado | regresor | coef | se_cr1 | ic95_lo | ic95_hi | p_webb | se_conley_10km | moran_I | moran_p | q_BY | mde | clasificacion_v18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10-X1 | NO ESTIMABLE | — | — | — | — | — | — | — | — | — | — | — | — | — | — | NO ESTIMABLE |
| E10-A1 | principal | 1817 | 38 | ln_alq_2024 | pct10 | 0.0117 | 0.0046 | 0.0023 | 0.0211 | 0.0137 | 0.0027 | 0.3201 | 0.001 | 0.0408 | 0.0157 | ASOCIACIÓN |
| E10-A1-d | principal | 1607 | 38 | d_ln_alq | pct10 | 0.0017 | 0.0021 | -0.0026 | 0.006 | 0.4702 | 0.0014 | 0.0167 | 0.147 | 1 | 0.0063 | ASOCIACIÓN |
| E10-A1-v1 | variante | 1817 | 38 | ln_alq_2024 | pctpj | 0.0272 | 0.0049 | 0.0173 | 0.0371 | 0 | 0.0024 | 0.3004 | 0.001 | 0 | 0.0204 | no se clasifica |
| E10-A1-v2 | variante | 1816 | 38 | ln_alq_2024 | pct10 | 0.0117 | 0.0046 | 0.0023 | 0.0211 | 0.0143 | 0.0027 | 0.3207 | 0.001 | 0.0408 | 0.0157 | no se clasifica |
| E10-A1-v3 | variante | 1817 | 38 | ln_alq_2024 | pct10 | 0.0212 | 0.0042 | 0.0126 | 0.0297 | 0 | 0.0032 | 0.4296 | 0.001 | 0 | 0.0186 | no se clasifica |
| E10-A1-v4 | variante | 534 | 38 | ln_alq_2024 | pct10 | -0.0014 | 0.0071 | -0.0157 | 0.013 | 0.8584 | 0.0047 | 0.285 | 0.001 | 1 | 0.0205 | no se clasifica |
| E10-A1-vF | holgura | 1698 | 36 | ln_alq_2024 | pct10 | 0.0128 | 0.0046 | 0.0034 | 0.0222 | 0.0061 | 0.0027 | 0.2997 | 0.001 | — | 0.0167 | no se clasifica |
| E10-A1-d-v1 | variante | 1607 | 38 | d_ln_alq | pctpj | 0.0048 | 0.0014 | 0.0018 | 0.0077 | 0.0067 | 0.0011 | 0.0129 | 0.27 | 0.0765 | 0.0056 | no se clasifica |
| E10-A1-d-v2 | variante | 1606 | 38 | d_ln_alq | pct10 | 0.0017 | 0.0021 | -0.0026 | 0.0061 | 0.4722 | 0.0014 | 0.0165 | 0.164 | 1 | 0.0064 | no se clasifica |
| E10-A1-d-v3 | variante | 1607 | 38 | d_ln_alq | pct10 | 0.0007 | 0.0019 | -0.0031 | 0.0045 | 0.7226 | 0.0013 | 0.0194 | 0.1 | 1 | 0.0053 | no se clasifica |
| E10-A1-d-v4 | variante | 533 | 38 | d_ln_alq | pct10 | 0.0009 | 0.0016 | -0.0023 | 0.0041 | 0.599 | 0.0013 | 0.0397 | 0.058 | 1 | 0.0046 | no se clasifica |
| E10-A1-d-vF | holgura | 1488 | 36 | d_ln_alq | pct10 | 0.0018 | 0.0022 | -0.0027 | 0.0063 | 0.4722 | 0.0015 | 0.0137 | 0.244 | — | 0.0067 | no se clasifica |


## Diagnósticos del pre-registro

```json
{
 "I5_mismo_signo_variantes": {
  "": 0.75,
  "-d": 1.0
 },
 "mde": {
  "E10-A1": {
   "mde": 0.0157,
   "sd_regresor": 2.2612
  },
  "E10-A1-d": {
   "mde": 0.0063,
   "sd_regresor": 2.213
  },
  "E10-A1-v1": {
   "mde": 0.0204,
   "sd_regresor": 2.7803
  },
  "E10-A1-v2": {
   "mde": 0.0157,
   "sd_regresor": 2.2592
  },
  "E10-A1-v3": {
   "mde": 0.0186,
   "sd_regresor": 2.2612
  },
  "E10-A1-v4": {
   "mde": 0.0205,
   "sd_regresor": 2.1844
  },
  "E10-A1-vF": {
   "mde": 0.0167,
   "sd_regresor": 2.1931
  },
  "E10-A1-d-v1": {
   "mde": 0.0056,
   "sd_regresor": 2.76
  },
  "E10-A1-d-v2": {
   "mde": 0.0064,
   "sd_regresor": 2.2107
  },
  "E10-A1-d-v3": {
   "mde": 0.0053,
   "sd_regresor": 2.213
  },
  "E10-A1-d-v4": {
   "mde": 0.0046,
   "sd_regresor": 2.1622
  },
  "E10-A1-d-vF": {
   "mde": 0.0067,
   "sd_regresor": 2.1352
  }
 },
 "moran": {
  "E10-A1": {
   "I": 0.3201,
   "p_permutacion": 0.001,
   "k_vecinos": 8,
   "esperado_bajo_nulo": -0.0006
  },
  "E10-A1-d": {
   "I": 0.0167,
   "p_permutacion": 0.147,
   "k_vecinos": 8,
   "esperado_bajo_nulo": -0.0006
  }
 },
 "conley_10km": {
  "E10-A1": {
   "se_conley": 0.002692004486179565,
   "t": 4.332681049417502,
   "vecinos_medios_en_el_corte": 4.7352779306549255,
   "var_positiva": true
  },
  "E10-A1-d": {
   "se_conley": 0.0014078522015701818,
   "t": 1.2184308172051739,
   "vecinos_medios_en_el_corte": 4.738021157436217,
   "var_positiva": true
  }
 },
 "dato_titularidad": "cota inferior: el tramo se cuenta dentro del municipio (la mediana municipal es 0)",
 "datos_parciales_v17": "V17: titulares de más de 10 viviendas con el 4,2 % del parque (Catastro 2026; V17-AUD-OT-CAT-GT-PARQUE-2026) y entre el 2 y el 12 % del alquiler habitual con supuestos; no se duplica"
}
```
