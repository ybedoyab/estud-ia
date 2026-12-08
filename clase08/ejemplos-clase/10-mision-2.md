# 10. Misión 2. ¿Funcionó la promoción?

Objetivo: separar un efecto detectable de un efecto que paga el costo.

Tiempo: 20 minutos. Notebook: misión 2.

Esto es una simulación. No está en PostgreSQL. Cada cliente es independiente y cae al azar en A o en B. La métrica es el gasto de la semana; si sale negativo en la normal, se corta en cero. Alfa = 0,05, bilateral, declarado antes. El costo de la promoción es 8 por cliente.

Diseño, no rebuscado:

- Escenario relevante: n = 400 por grupo, medias poblacionales 80 y 96, sigma 25, semilla 20261210.
- Escenario pequeño: n = 2500 por grupo, medias 80 y 83, sigma 25, semilla 20261211.

Resultado de esas semillas:

- Efecto estimado 15,74. Intervalo 12,24 a 19,24. El intervalo queda sobre 8. Implementar.
- Efecto estimado 2,88. Intervalo 1,51 a 4,26. El cero queda fuera y el 8 no se alcanza. No implementar.

Qué decir: «Los dos pueden tener un valor p diminuto. Solo uno paga los 8. H0 es igualdad de medias. No rechazarla no probaría que la promoción no hace nada; aquí sí rechazamos en los dos, y aun así la decisión cambia.»

Error frecuente: recomendar la segunda porque «es significativa».

Actividad: que cada equipo escriba una frase de recomendación antes de ver la del docente.
