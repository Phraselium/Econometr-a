# E12 · Vivienda protegida y obra libre (estilo Chapelle)

*análisis V18; capa C4; pre-registro interno plan-replicacion-v18.*

## Lectura

- **E12-A1** (38 provincias × 24 años): 2SLS 6.452 viviendas libres iniciadas por vivienda protegida calificada; F efectivo 7.89; AR 95 % [-1.17; 169.65]; p Webb del AR en 0 = 0.111; MDE(β) 11.59 frente a |Chapelle| = 1.604. Clase provisional **NO ESTIMABLE** (estimación informativa, fuera de clasificación y de la familia de Holm: el MDE supera el umbral de la adenda 1.3).
- **E12-A2** (valor tasado real): 2SLS 22.789 % por 100 protegidas por 100 del parque; F efectivo 4.37; AR toda la recta salvo (-70.88; 9.47): no acotado; p Webb 0.000. Clase provisional **ASOCIACIÓN**.
- Mide la vivienda **protegida** (calificaciones definitivas), no la pública (E12-X1 NO ESTIMABLE por falta de promociones públicas por municipio y año: tarea del autor, punto 11).
- Tope SUGESTIVO. Las variantes heredan la clase de su principal; E12-A1-v3 (libres terminadas) no se estima por falta de la clave de sellado.

## Tabla de especificaciones

| id | estado | muestra | N | G | beta_2sls | se_cr1 | F_efectivo | ar_tipo | ar_lo | ar_hi | p_webb | p_holm | q_BY_variantes | mde_beta | umbral_mde | estimable | clasificacion_v18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12-X1 | NO ESTIMABLE | — | — | — | — | — | — | — | — | — | — | — | — | — | — | False | NO ESTIMABLE |
| E12-A1-v3 | variante | — | — | — | — | — | — | — | — | — | — | — | — | — | — | False | no se clasifica |
| E12-A1 | principal | 2002-2025 | 912 | 38 | 6.452 | 5.6424 | 7.8918 | intervalo | -1.1654 | 169.6476 | 0.1109 | — | — | 11.593 | 1.604 | False | NO ESTIMABLE |
| E12-A1-v1 | variante | 2002-2025 | 912 | 38 | 4.4394 | 5.3005 | 6.3871 | complemento | -93.8691 | -2.6256 | 0.3214 | — | 0.5893 | 11.261 | 1.604 | False | NO ESTIMABLE |
| E12-A1-v2 | variante | 2002-2025 | 888 | 37 | 6.7404 | 6.342 | 6.4895 | complemento | -452.8639 | -1.5634 | 0.149 | — | 0.4098 | 12.736 | 1.604 | False | NO ESTIMABLE |
| E12-A1-v4 | variante | 2002-2013 | 456 | 38 | 94.0749 | 351.7178 | 0.0888 | complemento | -15.4988 | -2.8648 | 0.0399 | — | 0.2195 | 153.811 | 1.604 | False | NO ESTIMABLE |
| E12-A1-sin-atipicos | diagnóstico | 2002-2025 | 864 | 36 | 12.2551 | 11.0225 | 3.2532 | complemento | -100.2694 | -0.4273 | 0.0258 | — | — | 18.623 | 1.604 | False | no se clasifica |
| E12-A2 | principal | 2003-2025 | 759 | 33 | 22.789 | 12.7709 | 4.3672 | complemento | -70.8784 | 9.4684 | 0.0002 | 0.0002 | — | 19.543 | — | True | ASOCIACIÓN |
| E12-A2-v1 | variante | 2003-2025 | 736 | 32 | 22.9342 | 14.9852 | 3.2279 | complemento | -44.4302 | 8.5328 | 0.0002 | — | 0.0006 | 19.836 | — | True | ASOCIACIÓN |
| E12-A2-v2 | variante | 2003-2013 | 363 | 33 | 147.2348 | 419.4471 | 0.1416 | recta | — | — | 0.0782 | — | 0.1173 | 231.032 | — | True | ASOCIACIÓN |


## Diagnósticos del pre-registro

```json
{
 "pretendencias_y_exclusion": {
  "pretendencia_instrumento_2002_2007_sobre_variacion_libre_1996_2001": {
   "coef": -0.4327,
   "se_hc1": 0.7278,
   "p": 0.5559,
   "N": 38,
   "unidad": "variación de la obra libre iniciada 1996-2001 frente a 1991-95 por 100 viviendas del parque de 2001, por unidad del instrumento medio"
  },
  "exclusion_cuota_sobre_pib_1995_2001": {
   "p": null,
   "nota": "NO VERIFICABLE: el PIB provincial (data/raw/ine_v2_cre.csv) empieza en 2000; solo habría el crecimiento 2000-2001. Tope SUGESTIVO (ya es el tope de la especificación)."
  }
 },
 "I5_signo": {
  "A1": 1.0,
  "A1_sin_atipicos_mismo_signo": true,
  "A2": 1.0
 },
 "atipicos_excluidos": "A1 sin atípicos (02, 29)",
 "holm": {
  "m": 1,
  "valores": {
   "E12-A2": 0.00020002000200020003
  }
 },
 "BY_variantes": {
  "E12-A1-v1": 0.5893,
  "E12-A1-v2": 0.4098,
  "E12-A1-v4": 0.2195,
  "E12-A2-v1": 0.0006,
  "E12-A2-v2": 0.1173
 },
 "cd_pesaran_A1": {
  "CD": 1.9026,
  "p": 0.0571,
  "rho_medio": 0.0146
 },
 "mde": {
  "E12-A1": {
   "mde_beta": 11.593,
   "umbral": 1.604,
   "estimable": false,
   "R": 2000
  },
  "E12-A1-v1": {
   "mde_beta": 11.261,
   "umbral": 1.604,
   "estimable": false,
   "R": 2000
  },
  "E12-A1-v2": {
   "mde_beta": 12.736,
   "umbral": 1.604,
   "estimable": false,
   "R": 2000
  },
  "E12-A1-v4": {
   "mde_beta": 153.811,
   "umbral": 1.604,
   "estimable": false,
   "R": 2000
  },
  "E12-A1-sin-atipicos": {
   "mde_beta": 18.623,
   "umbral": 1.604,
   "estimable": false,
   "R": 2000
  },
  "E12-A2": {
   "mde_beta": 19.543,
   "umbral": null,
   "estimable": true,
   "R": 2000
  },
  "E12-A2-v1": {
   "mde_beta": 19.836,
   "umbral": null,
   "estimable": true,
   "R": 2000
  },
  "E12-A2-v2": {
   "mde_beta": 231.032,
   "umbral": null,
   "estimable": true,
   "R": 2000
  }
 },
 "driscoll_kraay": "NO APTO con T <= 30 (V18 montecarlo/driscoll_kraay): solo etiqueta",
 "instrumento": "cuota de protegida 1991-95 × calificaciones de las demás provincias no selladas; 1/HHI no aplica (un solo choque nacional)"
}
```
