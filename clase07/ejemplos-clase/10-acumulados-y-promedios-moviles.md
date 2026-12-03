# 10. Acumulados y promedios móviles

Objetivo: leer el acumulado del año y la media de tres meses en la misma serie.

Concepto: `SUM() OVER (PARTITION BY año ORDER BY mes)` acumula dentro del año y, por el orden, arranca de nuevo en enero. `AVG() OVER (ORDER BY mes ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)` mira la fila actual y las dos anteriores. `ROWS` cuenta filas, no meses civiles. Como no faltan meses, aquí una fila es un mes. En enero y febrero la media usa las filas que existen: el marco no inventa meses.

Qué decir: «El acumulado de diciembre de 2024 no es el total de tres años. Es el total de 2024, porque la partición es el año. Los tres diciembres, sumados, sí dan el neto de la empresa».

Pregunta de negocio: ¿cómo cierra 2024 y cuál es la media de los últimos tres meses?

Usa la misma consulta de `sql/05_analisis_temporal.sql`.

Resultados reales:

- Diciembre de 2022 acumula 22 380 415,90.
- Diciembre de 2023 acumula 22 571 723,53.
- Diciembre de 2024 acumula 22 616 525,67. Venta del mes 1 924 540,99. Media de octubre, noviembre y diciembre: 1 908 439,75.
- 22 380 415,90 + 22 571 723,53 + 22 616 525,67 = 67 568 665,10.

Diagrama del marco: `assets/marco-movil.mmd`.

Pregunta: ¿qué pasaría con la media de tres filas si faltara un mes?

Ejercicio: cambia el marco a `ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` dentro del año y compáralo con el acumulado.

Error frecuente: acumular sin `PARTITION BY` año y presentar diciembre como si fuera solo el año en curso.

Transición: «un producto puede ser el primero y aun así pesar poco dentro de su categoría».
