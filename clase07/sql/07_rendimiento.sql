-- Clase 07. Opcional. EXPLAIN no ejecuta la consulta. ANALYZE sí la ejecuta.
-- En el servidor compartido usa solo EXPLAIN.

EXPLAIN
SELECT t.region, ROUND(SUM(v.importe_neto), 2) AS venta
FROM curso.ventas v
JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
GROUP BY t.region;

-- Lo que vimos el 3 de diciembre de 2026, sin ANALYZE:
-- HashAggregate sobre dim_store.region.
-- Hash Join de fact_sales con dim_store.
-- Seq Scan de fact_sales, cost 0.00..1200.00, 50000 filas.
-- La vista añade un Append con un brazo "One-Time Filter: false".
-- Ese brazo es el UNION ALL WHERE false que impide escribir en la vista.
-- No aporta filas.

-- Buenas prácticas que sí cambian esta clase:
-- selecciona columnas, no SELECT * sobre 50 000 filas, cuando solo necesitas el neto;
-- filtra en WHERE antes de la ventana cuando el filtro no depende de la ventana;
-- no filtres el alias de ROW_NUMBER en el mismo nivel;
-- cierra los ORDER BY de un ranking con una clave estable si el reporte no puede empatar;
-- no promedies porcentajes para obtener el margen de la empresa.
