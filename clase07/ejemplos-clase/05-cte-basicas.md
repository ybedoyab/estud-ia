# 5. CTE básicas

Objetivo: escribir un resultado intermedio con nombre y reutilizarlo en la misma consulta.

Concepto: `WITH nombre AS (SELECT ...)` crea un resultado visible solo en esa consulta. No es una vista ni una tabla. Una subconsulta hace lo mismo, pero el nombre se lee mejor cuando el paso se usa dos veces. No afirmes que la CTE es más rápida.

Analogía: anotas el total de cada tienda en una hoja y, en la hoja de al lado, calculas el promedio de esa lista. No vuelves a sumar las facturas.

Qué decir: «La CTE se define antes del SELECT final. Fuera de esta consulta, `ventas_tienda` no existe».

Pregunta de negocio: ¿qué tiendas venden más?

```sql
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
```

Resultado: 10 tiendas, ordenadas por venta. La primera de Andalucía en el corte completo, más abajo, es RetailCo Málaga 03 con 1 434 397,44.

Líneas: el `GROUP BY` cambia el grano de transacción a tienda. `ORDER BY venta` ordena la salida, no una ventana.

Pregunta: ¿`ventas_tienda` sigue existiendo si abro otra pestaña?

Ejercicio: cambia el `LIMIT 10` por un filtro `WHERE region = 'Cataluña'`.

Error frecuente: poner la CTE después del SELECT, o usar su nombre en otra consulta.

Transición: «con esa lista ya podemos comparar cada tienda contra el promedio de su región».
