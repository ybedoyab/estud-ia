# 11. Misión 3. Descuento y resultado

Objetivo: no leer una correlación construida por la fórmula como si fuera un experimento.

Tiempo: 20 minutos. Notebook: misión 3.

Unidad descriptiva: la transacción del histórico. No hay asignación aleatoria del descuento. `descuento_pct` es fracción.

En PostgreSQL, Pearson y la lectura de negocio:

- Descuento e importe neto: Pearson −0,066 y Spearman −0,050. El neto medio pasa de 1408 sin descuento a 1143 con 20 %.
- Descuento y cantidad: Pearson 0,005 y Spearman 0,005. La cantidad media sigue cerca de 5.
- Descuento e importe bruto: Pearson 0,007 y Spearman 0,008.
- Neto y margen: Pearson 0,956. El margen está armado con el neto.
- Error medio de neto = bruto × (1 − descuento): 0,001.

Qué decir: «Si el bruto no cambia y aplicas 20 %, el neto baja por aritmética. Eso no mide si la promoción trajo gente. Tampoco mide si la espantó. Falta el mismo ticket sin descuento.»

Decisión: no se recomienda subir descuentos para «vender más unidades». Los datos no muestran ese aumento. Tampoco se concluye que el descuento destruya la demanda.

Error frecuente: decir que la correlación negativa del neto prueba un daño comercial.

El gráfico de la tercera variable, en la celda de correlación, es sintético. No lo mezcles con estas cifras.
