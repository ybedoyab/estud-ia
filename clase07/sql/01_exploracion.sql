-- Clase 07. Exploración. Solo SELECT.
-- Cada bloque se puede ejecutar solo. Resultados medidos el 3 de diciembre de 2026
-- contra retail_dwh, usuario de lectura, TLS verify-full.

-- 1. Cuántas filas hay en cada vista.
SELECT 'ventas' AS vista, COUNT(*) AS filas FROM curso.ventas
UNION ALL SELECT 'productos', COUNT(*) FROM curso.productos
UNION ALL SELECT 'clientes', COUNT(*) FROM curso.clientes
UNION ALL SELECT 'tiendas', COUNT(*) FROM curso.tiendas
UNION ALL SELECT 'fechas', COUNT(*) FROM curso.fechas
ORDER BY vista;
-- Esperado: fechas 1096, clientes 2000, productos 500, tiendas 50, ventas 50000.

-- 2. Columnas reales. DBeaver no muestra PK/FK sobre estas vistas.
SELECT table_name AS vista, column_name AS columna, data_type AS tipo
FROM information_schema.columns
WHERE table_schema = 'curso'
ORDER BY table_name, ordinal_position;

-- 3. Una fila de la tabla de hechos es una transacción.
SELECT id_transaccion, id_fecha, id_producto, id_cliente, id_tienda,
       cantidad, importe_neto
FROM curso.ventas
ORDER BY id_transaccion
LIMIT 5;

-- 4. Una fila de cada dimensión.
SELECT id_producto, nombre, categoria, subcategoria, precio_unitario
FROM curso.productos ORDER BY id_producto LIMIT 5;

SELECT id_tienda, nombre, ciudad, region, tipo
FROM curso.tiendas ORDER BY id_tienda LIMIT 5;

SELECT id_fecha, fecha, nombre_mes, anio, trimestre
FROM curso.fechas ORDER BY fecha LIMIT 5;

-- 5. Las claves de la venta no se repiten. Debe devolver 0 filas.
SELECT id_transaccion, COUNT(*) AS veces
FROM curso.ventas
GROUP BY id_transaccion
HAVING COUNT(*) > 1;

-- 6. Calendario completo: 1 de enero de 2022 a 31 de diciembre de 2024.
SELECT MIN(fecha) AS desde, MAX(fecha) AS hasta,
       COUNT(DISTINCT DATE_TRUNC('month', fecha)) AS meses
FROM curso.fechas;
-- Esperado: 2022-01-01, 2024-12-31, 36 meses.
