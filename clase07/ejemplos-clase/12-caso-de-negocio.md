# 12. Caso de negocio

Objetivo: cerrar con una pregunta que usa JOIN, CTE, ventana y participación.

Concepto: el grano de esta respuesta es una tienda, no una transacción. El puesto 1 de cada región es la tienda líder. La participación dice cuánto de la región concentra.

Qué decir: «El nombre desempató el puesto, no el dinero. Si dos tiendas empatan en venta, el nombre decide quién aparece. Dilo si el reporte exige una sola fila».

Pregunta de negocio: ¿qué tienda lidera cada región y qué parte de la región representa?

```sql
WITH por_tienda AS (
    SELECT t.region, t.nombre, ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
    GROUP BY t.region, t.nombre
),
marcada AS (
    SELECT region, nombre, venta,
           ROW_NUMBER() OVER (PARTITION BY region ORDER BY venta DESC, nombre) AS puesto,
           ROUND(100.0 * venta / NULLIF(SUM(venta) OVER (PARTITION BY region), 0), 2) AS participacion
    FROM por_tienda
)
SELECT region, nombre, venta, participacion
FROM marcada
WHERE puesto = 1
ORDER BY venta DESC;
```

Resultado real, una tienda por región:

| Región | Tienda | Venta | Participación |
|---|---|---:|---:|
| Andalucía | RetailCo Málaga 03 | 1 434 397,44 | 7,14 |
| Aragón | RetailCo Zaragoza 03 | 1 457 213,14 | 21,28 |
| Castilla y León | RetailCo Valladolid 05 | 1 419 483,10 | 20,96 |
| Cataluña | RetailCo Barcelona 05 | 1 390 840,30 | 20,89 |
| Comunidad de Madrid | RetailCo Madrid 03 | 1 443 142,78 | 21,06 |
| Comunitat Valenciana | RetailCo Alicante 04 | 1 461 683,26 | 10,71 |
| País Vasco | RetailCo Bilbao 04 | 1 399 638,34 | 20,91 |

Andalucía y Comunitat Valenciana tienen más tiendas, por eso su líder pesa menos dentro de la región.

Pregunta: ¿la tienda líder de una región pequeña puede vender menos que una tienda que no lidera Andalucía?

Ejercicio: cambia el filtro a `puesto <= 2`.

Error frecuente: agrupar solo por región y perder el nombre de la tienda.

Transición: si hay tiempo, EXPLAIN. Si no, el reto de Pareto y el cierre.
