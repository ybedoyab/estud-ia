# 8. Chi-cuadrado

Objetivo: leer una tabla de categorías con unidades independientes y con frecuencias esperadas visibles.

Tiempo: 5 minutos. Notebook: misión 4 y la tabla de pizarra.

Concepto: H0 dice que las dos clasificaciones son independientes. Lo esperado en una celda es (total de la fila × total de la columna) / total. El estadístico suma (O − E)² / E. Los grados de libertad son (filas − 1) × (columnas − 1). V de Cramér es √(chi² / (n × el menor entre filas−1 y columnas−1)).

Qué decir: «En la pizarra los esperados son 30, 30, 20 y 20. Chi-cuadrado da 16,667 y V da 0,41. Esa tabla es un ejemplo inventado. La encuesta de 480 clientes es otra cosa: se generó independiente y una muestra puede, por azar, no rechazar. No rechazar no demuestra independencia.»

Pregunta: ¿por qué no sacamos el valor p de canal contra método de pago en las 50 000 ventas?

Respuesta: el mismo cliente aparece muchas veces y el histórico educativo ya está completo. Esa tabla se describe con proporciones. En el almacén, la tarjeta ronda el 55 % en los tres canales.

Error frecuente: aplicar chi-cuadrado con esperados menores de 5 y no decirlo. En 2×2 el cuaderno muestra Fisher.

Actividad: calcular una celda esperada en voz alta antes de mirar SciPy.
