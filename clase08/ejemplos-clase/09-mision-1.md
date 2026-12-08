# 9. Misión 1. ¿La media nos engaña?

Objetivo: elegir el indicador del dashboard con la forma real del ticket.

Tiempo: 20 minutos. Notebook: misión 1.

Unidad: la transacción para el ticket; el cliente para el gasto del segmento. Población: el histórico educativo completo, no una muestra de otro mercado. No hay intervalo ni valor p en esta misión.

Qué decir: «Escriban la predicción antes de correr. Luego comparen media, mediana, desviación e IQR. El boxplot compara categorías sin borrar colas.»

Resultado en PostgreSQL, 8 de diciembre de 2026:

- Media 1351,37. Mediana 1007,83. Desviación 1174,69. IQR 1554,16.
- 1357 transacciones sobre el bigote de Tukey. Ninguna por debajo. No se eliminan.
- Gasto por cliente: Estándar 33963, Ocasional 33495, Premium 33697.

Decisión: el ticket habitual se cuenta con la mediana. El dinero total se reconstruye con la media. La frase del gerente —el típico gasta 1351 y Premium gasta más— no sale de estos números.

Pregunta: ¿por qué la media sigue sirviendo si está «engañada»?

Respuesta: porque la suma de los tickets es n por la media. Engaña como retrato de la compra típica, no como pieza del ingreso.

Error frecuente: borrar los 1357 puntos y volver a calcular la media como si el negocio no tuviera compras grandes.

Si el cuaderno está en respaldo, estas cifras no aplican. Usa las que imprime la celda y dilo.
