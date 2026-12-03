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
