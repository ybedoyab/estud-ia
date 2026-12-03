# 13. Rendimiento

Tipo: opcional. Si son las 20:50, sáltalo.

Objetivo: leer un plan sin ejecutarlo dos veces.

Concepto: `EXPLAIN` muestra el plan estimado. `EXPLAIN ANALYZE` ejecuta la consulta y mide tiempos. En el servidor compartido usa solo `EXPLAIN`.

Qué decir: «El plan entra por `fact_sales`, une la tienda y agrega por región. La vista añade un brazo que PostgreSQL descarta con `One-Time Filter: false`. Es el `UNION ALL WHERE false` que impide escribir en `curso`. No suma filas».

Pregunta de negocio: ¿hace falta un índice para esta pregunta de hoy? No lo vamos a crear. Solo miramos el plan.

```sql
EXPLAIN
SELECT t.region, ROUND(SUM(v.importe_neto), 2) AS venta
FROM curso.ventas v
JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
GROUP BY t.region;
```

Resultado observado el 3 de diciembre de 2026: HashAggregate por región, Hash Join, Seq Scan de `fact_sales` con 50 000 filas y costo 0.00..1200.00. El costo es una estimación del planificador, no milisegundos.

Pregunta: ¿por qué no lanzamos `ANALYZE` con 45 personas a la vez?

Ejercicio: ninguno. No pidas que creen índices.

Error frecuente: leer el costo como si fuera el tiempo de respuesta.

Transición: «el reto, si queda un minuto, es el 80 % de la venta».
