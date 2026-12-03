# 14. Reto final

Tipo: opcional.

Objetivo: clasificar productos por concentración de la venta. Es un Pareto sencillo, no una implementación formal de ABC.

Qué decir: «Ordenamos los productos de mayor a menor venta, acumulamos y vemos cuántos hacen falta para pasar el 80 %. El id solo ordena un empate de importe».

Pregunta de negocio: ¿la venta está concentrada en pocos productos?

```sql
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
    SELECT ROUND(100.0 * acumulado / NULLIF(total, 0), 2) AS pct
    FROM ordenado
)
SELECT COUNT(*) FILTER (WHERE pct <= 80) AS productos_hasta_80,
       MIN(pct) FILTER (WHERE pct > 80) AS primer_pct_sobre_80
FROM marcado;
```

Resultado real: 272 y 80,02. Hacen falta 273 productos para pasar el 80 %. No es una concentración fuerte: el catálogo reparte la venta.

Pregunta de cierre: ¿qué diferencia hay entre `source` de ayer y un JOIN de hoy?

Cierre, cinco frases:

1. El hecho es la transacción. La dimensión describe.
2. El JOIN bueno no cambia el importe neto.
3. La CTE nombra un paso. No crea una tabla.
4. La ventana conserva filas. El GROUP BY las aplasta.
5. Un crecimiento sin periodo anterior es NULL, no cero.
