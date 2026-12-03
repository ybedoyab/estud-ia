# 11. Participación porcentual

Objetivo: ver qué parte de la categoría representa un producto, sin salir de las filas del producto.

Concepto: `SUM(venta) OVER (PARTITION BY categoria)` es el total del grupo, repetido en cada fila. Dividir la venta de la fila entre ese total da la participación. `NULLIF` protege el caso de un total cero. No se promedian los porcentajes para reconstruir el total.

Qué decir: «Ser el número uno no significa ser la mitad de la categoría. En Alimentación el primero pesa cerca del 2 % porque hay 100 arroces».

Pregunta de negocio: ¿qué porcentaje de Alimentación es el arroz que más vende?

```sql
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
```

Resultado real: Arroz Modelo 0168, venta 336 189,65, participación 2,33. El segundo, 2,27. El tercero, 2,21.

Pregunta: si sumas la columna `participacion` de los 100 arroces, ¿qué tiene que dar?

Ejercicio: quita el filtro de Alimentación y mira la participación de Botella Modelo 0184 dentro de Deportes.

Error frecuente: dividir entre `SUM(venta)` sin `OVER`. Eso aplasta las filas y ya no ves el producto.

Transición: «juntamos la tienda líder de cada región y su peso».
