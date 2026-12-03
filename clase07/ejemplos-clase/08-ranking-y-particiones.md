# 8. Ranking y particiones

Objetivo: numerar productos dentro de cada categoría sin mezclar las categorías.

Concepto: `PARTITION BY categoria` reinicia el puesto. El `ORDER BY` de la ventana decide quién es el primero. `id_producto` al final solo desempató la posición para que el top 3 tenga tres filas estables. `RANK` se deja sin ese desempate para respetar un empate de importe, si lo hay.

Qué decir: «No puedo escribir WHERE puesto <= 3 al lado del ROW_NUMBER. Primero calculo el puesto. Después filtro».

Pregunta de negocio: ¿cuáles son los tres productos con mayor venta neta de cada categoría?

```sql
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
           ) AS puesto
    FROM base
)
SELECT categoria, puesto, id_producto, nombre, venta
FROM puestos
WHERE puesto <= 3
ORDER BY categoria, puesto;
```

Resultado real, primer puesto de cada categoría:

| Categoría | Producto | Venta |
|---|---|---|
| Alimentación | Arroz Modelo 0168 | 336 189,65 |
| Deportes | Botella Modelo 0184 | 388 412,35 |
| Electrónica | Smartphone Modelo 0035 | 347 673,81 |
| Hogar | Almohada Modelo 0447 | 319 713,45 |
| Ropa | Pantalón Modelo 0111 | 372 558,21 |

Son 15 filas. En este catálogo cada categoría tiene una sola subcategoría: los nombres se parecen y no es un fallo.

Diagrama: `assets/partition-by.mmd`.

Pregunta: ¿qué cambia si quitas `id_producto` del `ORDER BY` de la ventana y dos productos empatan en importe?

Ejercicio: súbelo a puesto <= 1 y cuenta las filas. Deben ser 5, una por categoría.

Error frecuente: `PARTITION BY` por subcategoría creyendo que separa más. Aquí no separa nada, porque cada categoría tiene una subcategoría.

Transición: «el puesto no dice si enero vendió más que diciembre. Para eso miramos la fila anterior».
