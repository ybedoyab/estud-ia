-- Consultas de la clase 07, en el orden de ejemplos-clase.
-- Ejecuta cada bloque por separado.

-- ===== 01_exploracion.sql =====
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

-- ===== 02_modelado_dimensional.sql =====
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

-- ===== 03_cte.sql =====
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

-- ===== 04_window_functions.sql =====
-- Clase 07. Funciones ventana.
-- GROUP BY aplasta filas. OVER conserva las filas y les añade un cálculo.

-- 1. Empates, en miniatura. No usa el Data Warehouse.
WITH notas (nombre, puntaje) AS (
    VALUES ('Ana', 90), ('Luis', 90), ('Mara', 80)
)
SELECT nombre, puntaje,
       ROW_NUMBER() OVER (ORDER BY puntaje DESC) AS fila,
       RANK()       OVER (ORDER BY puntaje DESC) AS rank,
       DENSE_RANK() OVER (ORDER BY puntaje DESC) AS dense_rank
FROM notas
ORDER BY puntaje DESC, nombre;
-- Ana y Luis empatan en 90.
-- fila: Ana 1, Luis 2, Mara 3. El desempate de ROW_NUMBER no está definido
-- si no se añade otra columna. Aquí el ORDER BY final solo ordena la salida.
-- rank: 1, 1 y 3. dense_rank: 1, 1 y 2.

-- 2. El mismo empate, con desempate explícito. Ya no hay empate de posición.
WITH notas (nombre, puntaje) AS (
    VALUES ('Ana', 90), ('Luis', 90), ('Mara', 80)
)
SELECT nombre, puntaje,
       ROW_NUMBER() OVER (ORDER BY puntaje DESC, nombre) AS fila
FROM notas
ORDER BY puntaje DESC, nombre;
-- Ana queda 1 y Luis 2 porque el nombre rompe el empate de negocio.
-- Úsalo solo cuando el reporte necesite una fila única, y dilo.

-- 3. Tres productos por categoría. El id desempató solo la posición, no el importe.
WITH base AS (
    SELECT p.categoria, p.id_producto, p.nombre,
           ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.productos p ON p.id_producto = v.id_producto
    GROUP BY p.categoria, p.id_producto, p.nombre
),
puestos AS (
    SELECT categoria, id_producto, nombre, venta,
           ROW_NUMBER() OVER (
               PARTITION BY categoria
               ORDER BY venta DESC, id_producto
           ) AS puesto,
           RANK() OVER (
               PARTITION BY categoria
               ORDER BY venta DESC
           ) AS rank_negocio
    FROM base
)
SELECT categoria, puesto, rank_negocio, id_producto, nombre, venta
FROM puestos
WHERE puesto <= 3
ORDER BY categoria, puesto;
-- Alimentación 1: Arroz Modelo 0168, 336189.65.

-- 4. Participación del producto dentro de su categoría.
WITH base AS (
    SELECT p.categoria, p.nombre, ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.productos p ON p.id_producto = v.id_producto
    GROUP BY p.categoria, p.nombre
)
SELECT categoria, nombre, venta,
       ROUND(100.0 * venta / NULLIF(SUM(venta) OVER (PARTITION BY categoria), 0), 2) AS participacion
FROM base
WHERE categoria = 'Alimentación'
ORDER BY venta DESC
LIMIT 5;
-- Arroz Modelo 0168 representa 2.33 % de Alimentación.

-- 5. La ventana no se filtra en el mismo WHERE. Esto falla si quitas el comentario.
-- SELECT categoria, puesto FROM (
--     SELECT categoria,
--            ROW_NUMBER() OVER (PARTITION BY categoria ORDER BY SUM(importe_neto) DESC) AS puesto
--     FROM curso.ventas v
--     JOIN curso.productos p ON p.id_producto = v.id_producto
--     GROUP BY categoria, p.id_producto
-- ) s
-- WHERE puesto <= 3;
-- El patrón correcto es la CTE de la consulta 3.

-- ===== 05_analisis_temporal.sql =====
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

-- ===== 06_caso_negocio.sql =====
-- Clase 07. Caso: ¿dónde se concentra la venta neta?
-- Obligatorio en clase: consultas 1 y 2. La 3 es el reto opcional.

-- 1. La tienda líder de cada región y su peso dentro de la región.
WITH por_tienda AS (
    SELECT t.region, t.nombre,
           ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
    GROUP BY t.region, t.nombre
),
marcada AS (
    SELECT region, nombre, venta,
           ROW_NUMBER() OVER (
               PARTITION BY region
               ORDER BY venta DESC, nombre
           ) AS puesto,
           ROUND(100.0 * venta / NULLIF(SUM(venta) OVER (PARTITION BY region), 0), 2) AS participacion
    FROM por_tienda
)
SELECT region, nombre, venta, participacion
FROM marcada
WHERE puesto = 1
ORDER BY venta DESC;

-- 2. Tres productos por categoría y la variación no aplica aquí:
-- este corte no es temporal. Sirve para cerrar el ranking del día.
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
               PARTITION BY categoria
               ORDER BY venta DESC, id_producto
           ) AS puesto
    FROM base
)
SELECT categoria, puesto, nombre, venta
FROM puestos
WHERE puesto <= 3
ORDER BY categoria, puesto;

-- 3. Reto. Pareto: cuántos productos hacen falta para pasar el 80 % de la venta.
WITH base AS (
    SELECT p.id_producto, ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.productos p ON p.id_producto = v.id_producto
    GROUP BY p.id_producto
),
ordenado AS (
    SELECT id_producto, venta,
           SUM(venta) OVER (ORDER BY venta DESC, id_producto) AS acumulado,
           SUM(venta) OVER () AS total
    FROM base
),
marcado AS (
    SELECT id_producto,
           ROUND(100.0 * acumulado / NULLIF(total, 0), 2) AS pct
    FROM ordenado
)
SELECT COUNT(*) FILTER (WHERE pct <= 80) AS productos_hasta_80,
       MIN(pct) FILTER (WHERE pct > 80) AS primer_pct_sobre_80
FROM marcado;
-- Esperado: 272 productos siguen en 80 o menos.
-- El siguiente deja el acumulado en 80.02. Hacen falta 273 para pasar el 80 %.

-- ===== 07_rendimiento.sql =====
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
