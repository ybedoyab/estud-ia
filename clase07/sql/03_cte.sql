-- Clase 07. CTE. Una CTE no promete ser más rápida: ordena el razonamiento.

-- 1. Ventas por tienda.
WITH ventas_tienda AS (
    SELECT t.id_tienda, t.nombre, t.region,
           ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
    GROUP BY t.id_tienda, t.nombre, t.region
)
SELECT region, nombre, venta
FROM ventas_tienda
ORDER BY venta DESC
LIMIT 10;

-- 2 y 3. Tiendas por encima del promedio de su región.
WITH ventas_tienda AS (
    SELECT t.id_tienda, t.nombre, t.region,
           ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
    GROUP BY t.id_tienda, t.nombre, t.region
),
promedio_region AS (
    SELECT region, ROUND(AVG(venta), 2) AS promedio
    FROM ventas_tienda
    GROUP BY region
)
SELECT v.region, v.nombre, v.venta, p.promedio
FROM ventas_tienda v
JOIN promedio_region p ON p.region = v.region
WHERE v.venta > p.promedio
ORDER BY v.region, v.venta DESC;
-- Hay 50 tiendas y 22 superan el promedio de su región.
-- Andalucía, primera fila: RetailCo Málaga 03, venta 1434397.44, promedio 1339709.12.

-- 4. La misma pregunta con subconsulta, para comparar la lectura.
SELECT v.region, v.nombre, v.venta, p.promedio
FROM (
    SELECT t.region, t.nombre, ROUND(SUM(ve.importe_neto), 2) AS venta
    FROM curso.ventas ve
    JOIN curso.tiendas t ON t.id_tienda = ve.id_tienda
    GROUP BY t.region, t.nombre
) v
JOIN (
    SELECT region, ROUND(AVG(venta), 2) AS promedio
    FROM (
        SELECT t.region, ROUND(SUM(ve.importe_neto), 2) AS venta
        FROM curso.ventas ve
        JOIN curso.tiendas t ON t.id_tienda = ve.id_tienda
        GROUP BY t.region, t.nombre
    ) tiendas
    GROUP BY region
) p ON p.region = v.region
WHERE v.venta > p.promedio
ORDER BY v.region, v.venta DESC;

-- 5. Reporte encadenado: categoría, su total y la tienda que más vende esa categoría.
WITH venta_cat_tienda AS (
    SELECT p.categoria, t.nombre AS tienda,
           ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.productos p ON p.id_producto = v.id_producto
    JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
    GROUP BY p.categoria, t.nombre
),
mejor AS (
    SELECT categoria, tienda, venta,
           ROW_NUMBER() OVER (
               PARTITION BY categoria
               ORDER BY venta DESC, tienda
           ) AS puesto
    FROM venta_cat_tienda
)
SELECT categoria, tienda, venta
FROM mejor
WHERE puesto = 1
ORDER BY categoria;

-- 6. Opcional. WITH RECURSIVE solo como mecanismo, no sobre las 50 000 filas.
WITH RECURSIVE conteo AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM conteo WHERE n < 5
)
SELECT n FROM conteo ORDER BY n;
-- Esperado: 1, 2, 3, 4, 5.
