-- Clase 07. Esquema estrella, cardinalidad y reconciliación.
-- No sumes precios unitarios ni promedios de porcentajes.

-- 1. Hecho con sus cuatro dimensiones. Una venta sigue siendo una fila.
SELECT v.id_transaccion, f.fecha, p.categoria, t.region, v.cantidad, v.importe_neto
FROM curso.ventas v
JOIN curso.productos p ON p.id_producto = v.id_producto
JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
JOIN curso.fechas f ON f.id_fecha = v.id_fecha
ORDER BY v.id_transaccion
LIMIT 10;

-- 2. Ventas sin dimensión. Las cuatro deben ser 0.
SELECT
    (SELECT COUNT(*) FROM curso.ventas v
      LEFT JOIN curso.productos p ON p.id_producto = v.id_producto
      WHERE p.id_producto IS NULL) AS sin_producto,
    (SELECT COUNT(*) FROM curso.ventas v
      LEFT JOIN curso.clientes c ON c.id_cliente = v.id_cliente
      WHERE c.id_cliente IS NULL) AS sin_cliente,
    (SELECT COUNT(*) FROM curso.ventas v
      LEFT JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
      WHERE t.id_tienda IS NULL) AS sin_tienda,
    (SELECT COUNT(*) FROM curso.ventas v
      LEFT JOIN curso.fechas f ON f.id_fecha = v.id_fecha
      WHERE f.id_fecha IS NULL) AS sin_fecha;

-- 3. El JOIN no multiplica. Filas e importe neto coinciden.
SELECT
    (SELECT COUNT(*) FROM curso.ventas) AS filas_hecho,
    (SELECT COUNT(*)
       FROM curso.ventas v
       JOIN curso.productos p ON p.id_producto = v.id_producto
       JOIN curso.clientes c ON c.id_cliente = v.id_cliente
       JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
       JOIN curso.fechas f ON f.id_fecha = v.id_fecha) AS filas_unidas,
    (SELECT ROUND(SUM(importe_neto), 2) FROM curso.ventas) AS neto_hecho,
    (SELECT ROUND(SUM(v.importe_neto), 2)
       FROM curso.ventas v
       JOIN curso.productos p ON p.id_producto = v.id_producto
       JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
       JOIN curso.fechas f ON f.id_fecha = v.id_fecha) AS neto_unido;
-- Esperado: 50000, 50000, 67568665.10, 67568665.10.

-- 4. Medidas. El margen ponderado no es el promedio de los porcentajes.
SELECT
    ROUND(SUM(importe_bruto), 2) AS importe_bruto,
    ROUND(SUM(importe_neto), 2) AS importe_neto,
    ROUND(SUM(cantidad), 2) AS unidades,
    ROUND(SUM(margen), 2) AS margen,
    ROUND(100.0 * SUM(margen) / NULLIF(SUM(importe_neto), 0), 2) AS margen_ponderado,
    ROUND(AVG(margen_pct), 2) AS promedio_simple_de_porcentajes
FROM curso.ventas;
-- Esperado: bruto 70712703.10, neto 67568665.10, unidades 249600.00,
-- margen 30069416.10, ponderado 44.50, promedio simple 41.75.

-- 5. Por qué no se suma el precio de catálogo.
SELECT
    ROUND(SUM(v.importe_neto), 2) AS venta_neta,
    ROUND(SUM(p.precio_unitario), 2) AS suma_de_precios_de_catalogo
FROM curso.ventas v
JOIN curso.productos p ON p.id_producto = v.id_producto;
-- La segunda cifra repite el precio de cada producto una vez por venta.
-- No es una venta.
