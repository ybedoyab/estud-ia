# 9. LAG, LEAD y crecimiento

Objetivo: comparar cada mes con el anterior y con el mismo mes del año pasado, sin inventar un crecimiento cuando no hay base.

Concepto: `LAG(venta)` es la fila anterior en el orden de la ventana. `LAG(venta, 12)` es doce filas atrás. Eso es el mes anterior y el año anterior solo porque la serie tiene los 36 meses, sin huecos. `LEAD` mira hacia adelante. `NULLIF` convierte un cero en NULL antes de dividir. El primer mes debe quedar en NULL, no en cero.

Qué decir: «Si faltara febrero, el LAG de marzo apuntaría a enero y yo lo llamaría mes anterior. Por eso primero compruebo el calendario».

Pregunta de negocio: ¿enero de 2023 creció respecto a enero de 2022, y febrero de 2023 respecto a enero de 2023?

La consulta completa está en `sql/05_analisis_temporal.sql`. Cópiala entera. Devuelve 36 filas.

Resultados reales para leer en voz alta:

| Mes | Venta | Variación mensual | Variación anual |
|---|---:|---:|---:|
| 2022-01-01 | 1 869 855,94 | NULL | NULL |
| 2023-01-01 | 1 987 676,31 | 3,18 | 6,30 |
| 2023-02-01 | 1 673 096,06 | −15,83 | −5,67 |
| 2024-12-01 | 1 924 540,99 | 0,51 | 1,36 |

La comprobación de huecos, en el mismo archivo, devuelve 0 filas.

Diagrama: `assets/lag-lead.mmd`.

Pregunta: ¿por qué la variación de enero de 2022 no es 0 %?

Ejercicio: cambia `LAG(venta, 12)` por `LAG(venta, 1)` y explica por qué esa columna ya no es interanual.

Error frecuente: ordenar la ventana por el nombre del mes (`enero`, `febrero`) en vez de por la fecha. El texto no respeta el calendario.

Transición: «además de mirar atrás, podemos ir sumando el año y promediando tres meses».
