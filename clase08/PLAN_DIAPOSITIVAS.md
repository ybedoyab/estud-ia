# Plan de diapositivas. Clase 08

Unas 44 diapositivas, 180 minutos. Las cifras salen de `docs/RESULTADOS_ESPERADOS.md`. No conviertas el almacén en una empresa real. No digas que el valor p es la probabilidad de que H0 sea cierta.

| # | Min | Título | Objetivo | Qué debe verse | Visual | Notebook |
|---|---:|---|---|---|---|---|
| 1 | 2 | Comité de RetailCo | Situar el rol | Escenario educativo, 10 de diciembre, 18:00 | ninguno | apertura |
| 2 | 2 | Tres preguntas | Abrir sin fórmulas | Media o mediana, qué es un valor p, si correlación es causa | ninguno | `01-preguntas-iniciales` |
| 3 | 2 | De dónde salen los números | Separar fuentes | PostgreSQL describe. Las pruebas viven en simulaciones con semilla declarada | ninguno | procedencia |
| 4 | 3 | La media reparte | Elegir el centro | Media, mediana, moda. La media por n recupera la suma | `assets/04-histograma-asimetrico.png` | repaso |
| 5 | 3 | Misma media, otro riesgo | Ver la dispersión | Dos grupos con media 50 y distinta desviación | `assets/01-igual-media-distinta-dispersion.png` | `efecto_atipico` y densidades |
| 6 | 3 | Un punto no es un error | Leer Tukey | El 500 mueve la media y casi no mueve la mediana | `assets/02-media-mediana-atipico.png` | repaso |
| 7 | 2 | Anatomía del boxplot | Nombrar Q1, mediana, Q3 e IQR | Bigotes como distancia, no como culpa | `assets/03-anatomia-boxplot.png` | misión 1 |
| 8 | 3 | Dispersión y error estándar | No mezclar s y s/√n | s describe los datos. s/√n describe la media muestral | `assets/05-distribuciones-muestrales.png` | `demostrar_clt` |
| 9 | 3 | El límite no normaliza los datos | Leer el TCL | La población exponencial sigue asimétrica. Las medias se ordenan. n=30 no alcanza como regla | mismo gráfico | `demostrar_clt(5)` y `demostrar_clt(80)` |
| 10 | 4 | Intervalo t | Escribir la fórmula | x̄ ± t × s/√n. Símbolos: n, s, cuantil t con n−1 | `assets/07-intervalos-estrechos-y-amplios.png` | `intervalo_media` |
| 11 | 4 | Qué significa 95 % | Evitar la lectura posterior | El método cubre en el 95 % de las repeticiones. Este intervalo ya cubre o no | `assets/06-cobertura-intervalos.png` | `demostrar_cobertura` |
| 12 | 3 | H0, H1 y alfa | Fijar la regla antes | Alfa 0,05 bilateral en las misiones inferenciales | `assets/08-h0-regiones-rechazo.png` | hipótesis |
| 13 | 4 | El valor p | Usar el enunciado de la ASA | Probabilidad del dato bajo H0 y el modelo. No es P(H0). No rechazar no demuestra H0 | mismo gráfico | hipótesis |
| 14 | 3 | Tipo I, tipo II y potencia | Nombrar los errores | Rechazar en falso, no detectar, y la chance de detectar si el efecto existe | ninguno | hipótesis |
| 15 | 3 | Significativo y diminuto | Ver el efecto del n | El efecto diseñado sigue en 1,5. El valor p baja si n crece | ninguno, sale del control | `demostrar_significancia` |
| 16 | 4 | Welch | Leer el cociente | (media1−media2) / √(s1²/n1+s2²/n2). `equal_var=False`. Independencia por diseño | ninguno | `welch` |
| 17 | 3 | No es una prueba pareada | Distinguir diseños | Dos grupos distintos, no el mismo cliente dos veces. No se elige la prueba con Shapiro | ninguno | misión 2 |
| 18 | 4 | El costo es 8 | Declarar el umbral | Métrica: gasto semanal, ceros incluidos. A habitual, B promoción. Simulado | `assets/09-significancia-y-relevancia.png` | misión 2 |
| 19 | 4 | Dos decisiones | Separar p y dinero | +16: IC 12,24 a 19,24, implementar. +3: IC 1,51 a 4,26, p=4,2e−5, no implementar | mismo gráfico | misión 2 |
| 20 | 3 | Pearson | Definir la recta | Covarianza partida por las dos desviaciones. Cero no es «no hay relación» | `assets/10-patrones-correlacion.png` | correlación |
| 21 | 3 | Spearman | Definir el rango | Pearson sobre rangos. Sirve si la curva no cambia de dirección | mismo gráfico | correlación |
| 22 | 3 | La U y el extremo | Mirar antes de calcular | La U deja r y rho cerca de cero. Un punto puede torcer Pearson | gráficos 10 y 02 | correlación |
| 23 | 3 | La tercera variable | No saltar a la causa | Dos grupos alineados fabrican una recta global | `assets/11-variable-de-confusion.png` | correlación |
| 24 | 4 | Misión 1, el ticket | Describir sin inferir | Media 1351,37, mediana 1007,83, 1357 puntos lejanos que no se borran | `assets/14-mision1-histograma.png` | misión 1 |
| 25 | 3 | Premium no gasta más | Cerrar el dashboard | Gasto por cliente: 33963, 33495 y 33697. Mediana para lo habitual, media para el total | boxplot de la misión | misión 1 |
| 26 | 4 | El neto ya trae el descuento | Ver la fórmula | neto ≈ bruto × (1−descuento), error 0,0011. Pearson con el bruto 0,007 | `assets/15-mision3-descuento-neto.png` | misión 3 |
| 27 | 3 | La cantidad no se movió | Negar la causa | Pearson descuento-cantidad 0,005. No se recomienda subir descuentos para vender más unidades | `assets/16-mision3-descuento-cantidad.png` | misión 3 |
| 28 | 4 | Esperado de una celda | Hacer la cuenta | E = fila × columna / n. χ² suma (O−E)²/E | `assets/12-tabla-observados-esperados.png` | misión 4 |
| 29 | 3 | V de Cramér | Medir el tamaño | √(χ² / (n × min(filas−1, columnas−1))). Pizarra: 16,667 y V 0,41 | `assets/13-residuos-chi-cuadrado.png` | misión 4 |
| 30 | 3 | La encuesta | No probar H0 | 480 clientes, p 0,918, V 0,031. No se afirma dependencia ni se demuestra independencia | ninguno | misión 4 |
| 31 | 3 | Por qué no hay p en los canales | Respetar la unidad | Tarjeta ≈ 55 % en los tres canales. Las 50 000 filas repiten clientes | ninguno | misión 4 |
| 32 | 3 | Fisher si la esperada es chica | Nombrar la alternativa | En 2×2 con esperada < 5 no se insiste en chi-cuadrado | ninguno | `chi_cuadrado` |
| 33 | 4 | Cuatro casos del comité | Elegir método por la pregunta | Welch, U, tabla, intervalo. Semilla 20261213 | ninguno | reto |
| 34 | 3 | Cómo se califica | Mostrar la rúbrica | 15, 20, 25, 15, 15 y 10. El número solo no alcanza | `docs/RUBRICA_RETO.md` | reto |
| 35 | 3 | Caso 1 del comité | Leer intervalo y umbral | Efecto 10,20. IC 5,12 a 15,28. Supera el umbral 5 | ninguno | reto |
| 36 | 2 | Caso 2 del comité | No decir que no hay relación | Pearson −0,025 y el gráfico es una U | ninguno | reto |
| 37 | 2 | Caso 3 del comité | Tamaño y valor p | V 0,60 con esperadas holgadas. El valor p diminuto no es el tamaño | ninguno | reto |
| 38 | 2 | Caso 4 del comité | El 40 queda fuera | Media 42,35. IC 40,06 a 44,64 | ninguno | reto |
| 39 | 3 | Cinco frases | Cerrar | Mediana y media. Intervalo. Valor p. Costo. U y descuento | ninguno | cierre |
| 40 | 2 | Dónde leer más | Dejar fuentes | NIST, ASA 2016, OpenIntro, SciPy `ttest_ind` | `docs/FUNDAMENTACION_TEORICA.md` | cierre |

Pregunta para las diapositivas 5, 11, 15 y 22, antes de mostrar el gráfico: «¿qué creen que va a pasar?». El detalle de cada misión está en `ejemplos-clase/`.
