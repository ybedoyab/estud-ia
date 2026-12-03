-- Ejercicios de la clase 07.
-- Están comentados a propósito. Si ejecutas este archivo entero, no falla
-- y no cambia nada. Copia un ejercicio a una pestaña nueva, sustituye COMPLETA
-- y ejecuta solo esa consulta.

/*
-- E1. Cuenta las filas de la tabla de hechos.
SELECT COUNT(*) AS filas
FROM curso.COMPLETA;
-- Esperado: 50000.
*/

/*
-- E2. Une la venta con el producto por la clave correcta.
SELECT v.id_transaccion, p.categoria, v.importe_neto
FROM curso.ventas v
JOIN curso.productos p ON p.COMPLETA = v.COMPLETA
ORDER BY v.id_transaccion
LIMIT 10;
*/

/*
-- E3. Tiendas por encima del promedio de su región.
WITH ventas_tienda AS (
    SELECT t.region, t.nombre, ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
    GROUP BY t.region, t.nombre
),
promedio_region AS (
    SELECT region, ROUND(COMPLETA(venta), 2) AS promedio
    FROM ventas_tienda
    GROUP BY region
)
SELECT v.region, v.nombre, v.venta, p.promedio
FROM ventas_tienda v
JOIN promedio_region p ON p.region = v.region
WHERE v.venta > p.promedio
ORDER BY v.region, v.venta DESC;
*/

/*
-- E4. Tres primeros productos de cada categoría.
WITH base AS (
    SELECT p.categoria, p.id_producto, p.nombre,
           ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.productos p ON p.id_producto = v.id_producto
    GROUP BY p.categoria, p.id_producto, p.nombre
),
puestos AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY COMPLETA
               ORDER BY venta DESC, id_producto
           ) AS puesto
    FROM base
)
SELECT categoria, puesto, nombre, venta
FROM puestos
WHERE puesto <= 3
ORDER BY categoria, puesto;
*/

/*
-- E5. Variación contra el mismo mes del año anterior.
WITH meses AS (
    SELECT DATE_TRUNC('month', f.fecha)::date AS mes,
           ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.fechas f ON f.id_fecha = v.id_fecha
    GROUP BY 1
)
SELECT mes, venta,
       ROUND(100.0 * (venta - LAG(venta, COMPLETA) OVER (ORDER BY mes))
             / NULLIF(LAG(venta, 12) OVER (ORDER BY mes), 0), 2) AS variacion_anio
FROM meses
ORDER BY mes;
-- Enero de 2023 debe dar 6.30.
*/

/*
-- E6. Participación del producto dentro de su categoría.
WITH base AS (
    SELECT p.categoria, p.nombre, ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.productos p ON p.id_producto = v.id_producto
    GROUP BY p.categoria, p.nombre
)
SELECT categoria, nombre, venta,
       ROUND(100.0 * venta / NULLIF(SUM(venta) OVER (PARTITION BY COMPLETA), 0), 2) AS participacion
FROM base
ORDER BY categoria, venta DESC;
*/
