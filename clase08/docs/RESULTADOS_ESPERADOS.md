# Resultados verificados. Clase 08

Fecha de las cuentas: 8 de diciembre de 2026. SciPy 1.18.1, NumPy 2.5.5. El almacén se leyó con TLS `verify-full`. Las simulaciones usan las semillas declaradas abajo y no se rebuscaron.

## Almacén educativo, descripción

No es una muestra de otra población. No se reporta un valor p sobre estas filas.

| Indicador | Valor |
|---|---:|
| Transacciones | 50000 |
| Media del importe neto | 1351.37 |
| Mediana | 1007.83 |
| Desviación estándar muestral | 1174.69 |
| Q1 | 426.72 |
| Q3 | 1980.88 |
| IQR | 1554.16 |
| Sobre el bigote superior de Tukey | 1357 |
| Bajo el bigote inferior | 0 |
| Mínimo y máximo | 4.91 y 6370.56 |
| Gasto medio por cliente, Estándar | 33963.43, n = 1105 |
| Ocasional | 33494.60, n = 591 |
| Premium | 33696.59, n = 304 |

| Relación | Pearson | Spearman |
|---|---:|---:|
| Descuento e importe neto | −0.0657 | −0.0501 |
| Descuento y margen | −0.1323 | −0.1284 |
| Descuento y cantidad | 0.0053 | 0.0050 |
| Descuento e importe bruto | 0.0068 | 0.0076 |
| Importe neto y margen | 0.9555 | |

El error medio absoluto de `importe_neto − importe_bruto × (1 − descuento_pct)` es 0,0011. Hay cinco descuentos: 0, 0,05, 0,10, 0,15 y 0,20. El neto medio en esos niveles es 1408,36, 1343,20, 1278,01, 1221,71 y 1143,37. La cantidad media permanece entre 4,97 y 5,06.

Tarjeta sobre el total del canal: App 54,8 %, Online 55,0 %, Tienda 54,9 %.

## Experimento simulado

Métrica: gasto semanal, normal cortada en cero. Alfa 0,05 bilateral. Umbral de negocio: 8.

| Escenario | Semilla | n por grupo | Efecto diseñado | Efecto estimado | IC 95 % | Valor p |
|---|---:|---:|---:|---:|---|---:|
| Relevante | 20261210 | 400 | 16 | 15.74 | 12.24 a 19.24 | 6.4e−18 |
| Insuficiente | 20261211 | 2500 | 3 | 2.88 | 1.51 a 4.26 | 4.2e−5 |

El primero queda por encima de 8. El segundo excluye el cero y no llega a 8.

## Pizarra y encuesta

Tabla inventada [[40, 20], [10, 30]]. Esperados 30, 30, 20, 20. Chi-cuadrado sin Yates: 16.667. V de Cramér: 0.408. Mínimo esperado: 20.

Encuesta de 480 clientes, semilla 20261212, factores independientes por construcción. Chi-cuadrado 0.948, valor p 0.918, V 0.031, mínimo esperado 9.4.

## Comité, semilla 20261213

| Caso | Resultado |
|---|---|
| Welch, B menos A, umbral 5 | Efecto 10.20. IC 5.12 a 15.28. p = 0.00011 |
| U | Pearson −0.025. Spearman −0.035 |
| Tabla 2×2 | p ≈ 0. V 0.599. Mínimo esperado 44.2 |
| Intervalo de una media, piso 40 | Media 42.35. IC 40.06 a 44.64 |

## Respaldo

`generar_respaldo` crea 4 000 filas con semilla 20261208. Su suma no es 67 568 665,10. No se usan sus cifras en esta tabla.
