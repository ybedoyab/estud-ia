# 6. CTE encadenadas

Objetivo: usar dos pasos con nombre y ver la misma lógica escrita como subconsulta.

Concepto: la segunda CTE puede leer la primera. El orden es el del texto. En dbt, cada CTE de este estilo suele terminar siendo un modelo y un `ref`.

Qué decir: «Primero la venta de cada tienda. Después el promedio de esa venta dentro de la región. Al final me quedo con las que superan ese promedio. Una CTE no guarda el dato en disco».

Pregunta de negocio: ¿qué tiendas están por encima del promedio de su región?

```sql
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
```

Resultado real: 22 tiendas de 50. Andalucía, primera fila: RetailCo Málaga 03, venta 1 434 397,44, promedio regional 1 339 709,12.

La versión con subconsultas está en `sql/03_cte.sql`. Es la misma pregunta, más difícil de leer. No digas que una es más rápida sin un plan.

Opcional, si sobran dos minutos. No usa las ventas:

```sql
WITH RECURSIVE conteo AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM conteo WHERE n < 5
)
SELECT n FROM conteo ORDER BY n;
```

Resultado: 1, 2, 3, 4, 5. Qué decir: «esto repite un paso. No lo usen sobre 50 000 filas para practicar».

Pregunta: ¿por qué el promedio se calcula sobre tiendas y no sobre transacciones?

Ejercicio: cuenta las filas del resultado. Tiene que dar 22.

Error frecuente: promediar las transacciones de la región en vez de promediar la venta ya agregada por tienda. La pregunta cambia.

Transición: «GROUP BY aplasta. Ahora queremos conservar cada producto y además ponerle un puesto».
