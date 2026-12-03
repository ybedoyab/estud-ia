# Resultados esperados

Medidos en PostgreSQL el 3 de diciembre de 2026, usuario de lectura, TLS verify-full. Los textos largos de `EXPLAIN` pueden cambiar de una versión a otra. Los importes no.

| Consulta | Resultado |
|---|---|
| Conteos | ventas 50000, productos 500, clientes 2000, tiendas 50, fechas 1096 |
| Huérfanos | 0 en las cuatro dimensiones |
| Filas y neto tras el JOIN | 50000 y 67568665.10 |
| Margen y margen ponderado | 30069416.10 y 44.50 |
| AVG(margen_pct) | 41.75. No usarlo como margen de la empresa |
| Tiendas sobre el promedio regional | 22 |
| Andalucía, primera sobre el promedio | RetailCo Málaga 03, 1434397.44, promedio 1339709.12 |
| Top 1 Alimentación | Arroz Modelo 0168, 336189.65, 2.33 % de la categoría |
| Top 1 Deportes | Botella Modelo 0184, 388412.35 |
| Top 1 Electrónica | Smartphone Modelo 0035, 347673.81 |
| Top 1 Hogar | Almohada Modelo 0447, 319713.45 |
| Top 1 Ropa | Pantalón Modelo 0111, 372558.21 |
| Empate Ana, Luis, Mara | fila 1/2/3, rank 1/1/3, dense_rank 1/1/2 |
| 2022-01 | 1869855.94, variaciones NULL, acumulado 1869855.94 |
| 2023-01 | 1987676.31, mensual 3.18, anual 6.30 |
| 2023-02 | 1673096.06, mensual -15.83, anual -5.67 |
| Acumulado dic 2022, 2023, 2024 | 22380415.90, 22571723.53, 22616525.67 |
| Suma de esos tres acumulados | 67568665.10 |
| Media de oct, nov y dic 2024 | 1908439.75 |
| Meses sin venta | 0 |
| Pareto | 272 productos con acumulado menor o igual a 80; el siguiente marca 80.02 |

El respaldo DuckDB del notebook no reproduce esta tabla.
