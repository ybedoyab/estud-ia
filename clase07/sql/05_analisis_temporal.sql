-- Clase 07. Serie mensual. Hay 36 meses con venta, uno por mes del calendario.
-- LAG de una fila es el mes anterior solo porque la serie no tiene huecos.

WITH meses AS (
    SELECT DATE_TRUNC('month', f.fecha)::date AS mes,
           ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.fechas f ON f.id_fecha = v.id_fecha
    GROUP BY 1
),
serie AS (
    SELECT mes,
           venta,
           LAG(venta) OVER (ORDER BY mes) AS mes_anterior,
           LAG(venta, 12) OVER (ORDER BY mes) AS hace_un_anio,
           LEAD(venta) OVER (ORDER BY mes) AS mes_siguiente,
           ROUND(SUM(venta) OVER (
               PARTITION BY EXTRACT(YEAR FROM mes)
               ORDER BY mes
           ), 2) AS acumulado_anio,
           ROUND(AVG(venta) OVER (
               ORDER BY mes
               ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
           ), 2) AS media_3_meses,
           ROUND(100.0 * (venta - LAG(venta) OVER (ORDER BY mes))
                 / NULLIF(LAG(venta) OVER (ORDER BY mes), 0), 2) AS variacion_mes,
           ROUND(100.0 * (venta - LAG(venta, 12) OVER (ORDER BY mes))
                 / NULLIF(LAG(venta, 12) OVER (ORDER BY mes), 0), 2) AS variacion_anio
    FROM meses
)
SELECT mes, venta, mes_anterior, hace_un_anio, mes_siguiente,
       acumulado_anio, media_3_meses, variacion_mes, variacion_anio
FROM serie
ORDER BY mes;
-- 36 filas.
-- 2022-01-01: venta 1869855.94, mes_anterior NULL, variacion_mes NULL.
-- 2023-01-01: venta 1987676.31, variacion_mes 3.18, variacion_anio 6.30.
-- 2023-02-01: venta 1673096.06, variacion_mes -15.83, variacion_anio -5.67.
-- 2024-12-01: venta 1924540.99, acumulado_anio 22616525.67,
--             variacion_mes 0.51, variacion_anio 1.36.
-- Los tres años suman 67568665.10, el mismo neto de la tabla de hechos.

-- Meses del calendario sin venta. Debe devolver 0 filas.
WITH calendario AS (
    SELECT DISTINCT DATE_TRUNC('month', fecha)::date AS mes
    FROM curso.fechas
),
con_venta AS (
    SELECT DISTINCT DATE_TRUNC('month', f.fecha)::date AS mes
    FROM curso.ventas v
    JOIN curso.fechas f ON f.id_fecha = v.id_fecha
)
SELECT c.mes
FROM calendario c
LEFT JOIN con_venta v ON v.mes = c.mes
WHERE v.mes IS NULL
ORDER BY c.mes;
