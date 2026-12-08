# 12. Misión 4. Independencia

Objetivo: describir la mezcla del almacén y reservar el chi-cuadrado para unidades independientes.

Tiempo: 15 minutos. Notebook: misión 4.

En el almacén, la proporción de tarjeta es 54,8 % en App, 55,0 % en Online y 54,9 % en Tienda. Bizum, efectivo y PayPal tampoco se separan más de un punto. No hay una política de caja distinta por canal que estos datos justifiquen. No se reporta un valor p: las filas repiten clientes y el archivo es el histórico completo.

Pizarra, ejemplo inventado:

| | Tienda | Online |
|---|---:|---:|
| Estándar | 40 | 20 |
| Premium | 10 | 30 |

Esperados: 30, 30, 20, 20. Chi-cuadrado 16,667. V de Cramér 0,41. Mínimo esperado 20.

Encuesta simulada: 480 clientes, semilla 20261212, segmento y canal generados por separado. Chi-cuadrado 0,95, valor p 0,918, V 0,031, mínimo esperado 9,4. Decisión: no se afirma dependencia. Tampoco se afirma que quedó demostrada la independencia.

Qué decir: «H0 de la encuesta es independencia. El generador la hizo cierta. La muestra no la rechaza. Eso es compatible con H0, no es una prueba de H0.»

Error frecuente: copiar el valor p de la pizarra y aplicarlo a los canales reales.
