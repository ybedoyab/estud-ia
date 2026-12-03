# 7. Introducción a las funciones ventana

Objetivo: ver un empate con tres filas antes de tocar las 50 000.

Concepto: `OVER` define la ventana. Sin `PARTITION BY`, la ventana es el resultado entero. `ORDER BY` dentro de `OVER` ordena esa ventana. El `ORDER BY` final solo ordena lo que se ve. No son el mismo orden.

Qué decir: «Ana y Luis tienen 90. `RANK` les deja el puesto 1 a los dos y el siguiente puesto es 3. `DENSE_RANK` no se salta el 2. `ROW_NUMBER` necesita un único puesto y, si no le das otro criterio, el empate lo rompe el motor».

Pregunta de negocio: si dos productos venden exactamente lo mismo, ¿el top 3 debe repetir el puesto o forzar una fila?

```sql
WITH notas (nombre, puntaje) AS (
    VALUES ('Ana', 90), ('Luis', 90), ('Mara', 80)
)
SELECT nombre, puntaje,
       ROW_NUMBER() OVER (ORDER BY puntaje DESC) AS fila,
       RANK()       OVER (ORDER BY puntaje DESC) AS rank,
       DENSE_RANK() OVER (ORDER BY puntaje DESC) AS dense_rank
FROM notas
ORDER BY puntaje DESC, nombre;
```

Resultado real: Ana 1/1/1, Luis 2/1/1, Mara 3/3/2. Esas tres cifras son fila, rank y dense_rank.

Diagrama: `assets/rank-empates.mmd`.

Pregunta: ¿el `ORDER BY` final cambió el rank de Ana?

Ejercicio: añade `, nombre` dentro del `OVER` de `ROW_NUMBER`. Ana queda 1 y Luis 2. Advierte que eso rompe el empate de negocio.

Error frecuente: filtrar `fila <= 3` en el mismo SELECT donde se calcula la ventana. PostgreSQL dice que la columna no existe. Hay que envolver en una CTE.

Transición: «ahora la ventana se parte por categoría».
