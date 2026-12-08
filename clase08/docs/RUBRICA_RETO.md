# Rúbrica del comité. 100 puntos

La sustentación dura entre uno y dos minutos. El número correcto, solo, no aprueba.

| Criterio | Puntos | Qué se mira |
|---|---:|---|
| Formulación del problema | 15 | Hay una decisión, una unidad y una métrica. No empieza por el nombre de la función. |
| Método | 20 | El método responde a esa pregunta. Welch para dos medias independientes, intervalo t para una media, gráfico más Pearson y Spearman para una relación, chi-cuadrado o Fisher para una tabla de unidades independientes. |
| Interpretación | 25 | Lee el valor p sin convertirlo en la probabilidad de H0. Lee el intervalo como cobertura del método. Separa significancia y umbral de negocio. |
| Evidencia | 15 | Muestra el gráfico o la tabla que usa, con la procedencia: almacén educativo o simulación. |
| Decisión | 15 | Recomienda implementar, no implementar o seguir, y lo ata al umbral. |
| Supuestos y límites | 10 | Dice independencia, qué no es causal y qué haría con un punto lejano o una esperada pequeña. |

Debajo de 60 no sostiene la recomendación. Entre 60 y 79 la decisión está, pero falta el límite o se confunde el valor p. Desde 80 se puede llevar al comité.

Errores que bajan de inmediato el criterio de interpretación, aunque el código esté bien:

- «El valor p es la probabilidad de que no haya efecto.»
- «No salió significativo, entonces el efecto es cero.»
- «La U no tiene relación porque r es 0,03.»
- «Las 50 000 ventas prueban que el descuento causa la caída del neto.»
