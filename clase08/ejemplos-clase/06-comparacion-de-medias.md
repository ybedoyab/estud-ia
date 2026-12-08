# 6. Comparación de medias

Objetivo: usar Welch cuando la pregunta es una diferencia de medias y el diseño da dos grupos independientes.

Tiempo: 6 minutos de explicación; la cuenta vive en la misión 2. Notebook: fórmula en la sección de hipótesis y `welch`.

Concepto: el estadístico es (media1 − media2) / √(s1²/n1 + s2²/n2). No supone varianzas iguales. SciPy lo hace con `ttest_ind(..., equal_var=False)`. Una prueba pareada sería otra cosa: el mismo cliente antes y después. Aquí no hay parejas.

Analogía: comparar el peso medio de dos cursos distintos, no el peso de las mismas personas en enero y en junio.

Qué decir: «La independencia no la regala el tamaño. La regala el diseño. Por eso el experimento es simulado y aleatorizado, y por eso no comparo Alimentación contra Ropa con una t sobre diez mil tickets del mismo cliente repetido.»

Pregunta: ¿un valor p de 0,001 y un intervalo de 1,5 a 4,3 justifican una promoción que cuesta 8?

Respuesta: no. Se detecta una diferencia y no alcanza el costo. Es el segundo escenario.

Error frecuente: elegir la prueba mirando el valor p de Shapiro y callar el diseño.

Actividad: leer en voz alta H0, H1 y alfa antes de ejecutar la misión 2.
