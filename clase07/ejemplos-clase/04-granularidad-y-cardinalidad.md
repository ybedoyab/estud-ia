# 4. Granularidad y cardinalidad

Objetivo: demostrar que el JOIN no multiplica las 50 000 ventas y que el margen global no es un promedio de porcentajes.

Concepto: granularidad es lo que vale una fila. Cardinalidad es cuántas filas del otro lado corresponden. Si la dimensión repite la clave, el hecho se duplica.

Qué decir: «Si después de unir sigo teniendo 50 000 filas y el mismo importe, el catálogo no duplicó ventas. Si el importe sube, uní mal».

Pregunta de negocio: ¿el informe de categoría usa el mismo dinero que la tabla de hechos?

```sql
SELECT
    (SELECT COUNT(*) FROM curso.ventas v
      LEFT JOIN curso.productos p ON p.id_producto = v.id_producto
      WHERE p.id_producto IS NULL) AS sin_producto,
    (SELECT COUNT(*) FROM curso.ventas v
      LEFT JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
      WHERE t.id_tienda IS NULL) AS sin_tienda,
    (SELECT COUNT(*) FROM curso.ventas v
      LEFT JOIN curso.fechas f ON f.id_fecha = v.id_fecha
      WHERE f.id_fecha IS NULL) AS sin_fecha,
    (SELECT COUNT(*) FROM curso.ventas v
      LEFT JOIN curso.clientes c ON c.id_cliente = v.id_cliente
      WHERE c.id_cliente IS NULL) AS sin_cliente;
```

Resultado real: 0, 0, 0, 0.

```sql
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
```

Resultado real: 50 000, 50 000, 67 568 665,10 y 67 568 665,10.

```sql
SELECT
    ROUND(SUM(importe_neto), 2) AS importe_neto,
    ROUND(SUM(margen), 2) AS margen,
    ROUND(100.0 * SUM(margen) / NULLIF(SUM(importe_neto), 0), 2) AS margen_ponderado,
    ROUND(AVG(margen_pct), 2) AS promedio_simple
FROM curso.ventas;
```

Resultado real: neto 67 568 665,10, margen 30 069 416,10, ponderado 44,50, promedio simple 41,75.

Qué decir: «`NULLIF` evita dividir entre cero. El 44,50 sale de sumar dinero y luego dividir. El 41,75 promedia porcentajes de transacciones distintas y no es el margen de la empresa».

Pregunta: ¿se puede sumar `precio_unitario` del catálogo para saber cuánto vendimos?

Ejercicio: quita una dimensión del JOIN y vuelve a contar. El número de filas no debe cambiar.

Error frecuente: usar `AVG(margen_pct)` en el informe de dirección.

Transición: «la siguiente pregunta necesita dos pasos. Los escribimos con WITH».
