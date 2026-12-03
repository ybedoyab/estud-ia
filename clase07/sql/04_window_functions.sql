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
