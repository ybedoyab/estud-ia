# Fundamentación teórica. Clase 08

Nivel: análisis de datos intermedio. Las fórmulas se usan para leer una decisión, no para reemplazar el diseño.

## Fuentes

- NIST/SEMATECH e-Handbook of Statistical Methods, secciones de estadística descriptiva, intervalos y pruebas: [https://www.itl.nist.gov/div898/handbook/](https://www.itl.nist.gov/div898/handbook/)
- Wasserstein, R. L. y Lazar, N. A. (2016). The ASA Statement on p-Values. *The American Statistician*, 70(2), 129–133. [https://doi.org/10.1080/00031305.2016.1154108](https://doi.org/10.1080/00031305.2016.1154108)
- Diez, D., Çetinkaya-Rundel, M. y Barr, C. *OpenIntro Statistics*. [https://www.openintro.org/book/os/](https://www.openintro.org/book/os/)
- SciPy, `scipy.stats`: [https://docs.scipy.org/doc/scipy/reference/stats.html](https://docs.scipy.org/doc/scipy/reference/stats.html). En esta clase, SciPy 1.18.1. Funciones: `ttest_ind`, `pearsonr`, `spearmanr`, `chi2_contingency`, `fisher_exact`, `t.ppf`.

## Descriptivos

Sea x una serie de n números y x̄ su media.

- Varianza poblacional: Σ(xᵢ − x̄)² / n.
- Varianza muestral: s² = Σ(xᵢ − x̄)² / (n − 1).
- Desviación estándar muestral: s = √s².
- Error estándar de la media: s / √n. Mide la variabilidad de la media entre muestras, no la dispersión de los datos.
- IQR = Q3 − Q1. El límite de Tukey es Q1 − 1,5 IQR y Q3 + 1,5 IQR. Un punto fuera es lejano, no un error por definición.

La media de los tickets, multiplicada por n, recupera la suma. La mediana no. Por eso las dos responden preguntas distintas.

## Intervalo t para una media

Con observaciones independientes y un modelo en el que la media muestral, estandarizada con s, se aproxima a una t con n − 1 grados de libertad:

x̄ ± t_{n−1, 1−α/2} × s / √n.

Interpretación frecuentista: el 95 % no es la probabilidad de que el parámetro fijo esté dentro de un intervalo ya calculado. Es la proporción de intervalos que cubrirían el parámetro si el muestreo se repitiera bajo el mismo modelo. NIST trata el intervalo como un procedimiento de cobertura. OpenIntro lo formula igual, con la advertencia de no leerlo como probabilidad posterior.

## Welch

Para dos grupos independientes, sin exigir σ1 = σ2:

t = (x̄1 − x̄2) / √(s1²/n1 + s2²/n2).

Los grados de libertad de Welch-Satterthwaite son:

ν = (s1²/n1 + s2²/n2)² / [(s1²/n1)²/(n1−1) + (s2²/n2)²/(n2−1)].

El intervalo de la diferencia usa el mismo error estándar y el cuantil t con esos grados. En una prueba bilateral, al mismo nivel, el intervalo excluye el cero exactamente cuando el valor p queda bajo alfa, salvo empates numéricos en el borde. `scipy.stats.ttest_ind(..., equal_var=False)` implementa esta prueba.

No se elige Welch porque Shapiro haya dado un valor p alto. Shapiro, con n grande, rechaza por desviaciones irrelevantes. La elección sale del diseño: dos grupos independientes y una pregunta sobre medias. Una prueba pareada exigiría la misma unidad medida dos veces.

d de Cohen se reporta con la desviación común, como tamaño descriptivo, y no sustituye la diferencia en dinero.

## Valor p

El enunciado de la ASA pide no decir que el valor p es la probabilidad de que H0 sea verdadera, ni que es el tamaño del efecto, ni que una diferencia significativa es por sí sola una decisión. Alfa se fija antes. No rechazar H0 no la demuestra. El error tipo I es rechazarla siendo cierta. El tipo II es no rechazarla siendo falsa.

El teorema central del límite justifica, en muestras grandes y bajo independencia, que la media se comporte de forma aproximadamente normal. No normaliza los datos crudos. Un corte en n = 30 no garantiza nada.

## Correlación

Pearson es la covarianza de x e y dividida por el producto de sus desviaciones. Spearman es Pearson aplicado a los rangos. Pearson responde a una recta. Spearman, a una relación monótona. Una U puede dejar los dos cerca de cero. Una variable constante deja el coeficiente indefinido: el denominador es cero.

Ninguno de los dos identifica una causa. Una tercera variable puede producir la nube, como en el gráfico de confusión.

## Chi-cuadrado

Para una tabla de conteos de unidades independientes:

Eᵢⱼ = (total de la fila i × total de la columna j) / n.

χ² = Σ (Oᵢⱼ − Eᵢⱼ)² / Eᵢⱼ.

Grados de libertad: (filas − 1)(columnas − 1).

V de Cramér = √[ χ² / (n × min(filas−1, columnas−1)) ].

En esta clase `chi2_contingency` se llama con `correction=False` para que la pizarra coincida con la cuenta a mano. La corrección de Yates es otra convención y no se mezcla con esa cuenta. Si una tabla 2×2 tiene alguna esperada menor que 5, se muestra también la prueba exacta de Fisher y no se insiste en el chi-cuadrado.

## Qué no autorizan estos datos

El almacén educativo es un conjunto finito ya observado. Una prueba sobre todas sus filas no expresa incertidumbre de muestreo acerca de ese mismo conjunto. Además las transacciones repiten clientes, tiendas y días, así que no son independientes. Las misiones inferenciales usan simulaciones con el mecanismo escrito antes del resultado: normales independientes para el experimento, y una encuesta cuyos factores se sortean por separado.
