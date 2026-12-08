# Resumen para armar diapositivas y guion. Clase 08

No inventes cifras, columnas ni una empresa real. Si un número no está en `docs/RESULTADOS_ESPERADOS.md`, no lo pongas en una diapositiva.

## Tema

Estud-IA 2026, Análisis de Datos, capa 2. Clase 08, jueves 10 de diciembre de 2026, 18:00 a 21:00, hora de Colombia. Herramienta: Google Colab. El estudiante actúa como analista del comité de RetailCo, un escenario educativo.

Prioridad del módulo: intervalos de confianza, prueba t de Welch, Pearson, Spearman y chi-cuadrado. La descriptiva es un repaso de diez minutos.

## Cómo se razona

El almacén PostgreSQL (`34.39.202.205`, puerto 6432, base `retail_dwh`, esquema `curso`) se usa para describir. Tiene 50 000 ventas, 500 productos, 2 000 clientes, 50 tiendas y 1 096 fechas. No es una muestra de otro mercado y las transacciones repiten clientes. Por eso no hay prueba t ni chi-cuadrado inferencial sobre esas 50 000 filas.

Las pruebas viven en simulaciones con el diseño escrito antes del resultado. Semillas: 20261210 y 20261211 para las promociones, 20261212 para la encuesta, 20261213 para el comité, 20261208 para el respaldo de 4 000 filas. No se buscaron semillas para fabricar un valor p.

Columnas usadas, sin nombres ni correos: `importe_neto`, `importe_bruto`, `margen`, `cantidad`, `descuento_pct` (fracción), `canal`, `metodo_pago`, `categoria`, `segmento`, `id_cliente`.

## Lecturas que el guion debe sostener

- Ticket del almacén: media 1351,37, mediana 1007,83, desviación 1174,69, IQR 1554,16, 1357 puntos sobre el bigote de Tukey. No se borran. El dashboard usa la mediana para el ticket habitual y la media para reconstruir el total.
- Gasto por cliente: Estándar 33963, Ocasional 33495, Premium 33697. Premium no gasta más.
- Promoción simulada, costo 8 por cliente. Efecto 15,74, IC 12,24 a 19,24, p = 6,4e−18: implementar. Efecto 2,88, IC 1,51 a 4,26, p = 4,2e−5: se detecta y no paga el costo.
- Descuento y cantidad: Pearson 0,005. Descuento y neto: −0,066. El neto es, con error medio 0,001, bruto × (1 − descuento). No es un experimento. No se concluye causa.
- Canales: la tarjeta ronda el 55 % en App, Online y Tienda. Sin valor p.
- Pizarra inventada: chi-cuadrado 16,667, V 0,41, esperados 30, 30, 20 y 20.
- Encuesta simulada independiente: p 0,918, V 0,031. No rechazar no demuestra independencia.
- Comité: Welch 10,20 con IC 5,12 a 15,28; U con r −0,025; tabla con V 0,60; media 42,35 con IC 40,06 a 44,64.

## Frases que no pueden aparecer

- «Hay 95 % de probabilidad de que la media verdadera esté en este intervalo.»
- «El valor p es la probabilidad de que no haya efecto.»
- «No significativo, entonces el efecto es cero.»
- «n mayor que 30 garantiza normalidad.»
- «El descuento causó la caída del neto.»
- «Estas 50 000 filas son 50 000 clientes independientes.»

## Archivos

- Cuadernos: `notebooks/EstudIA_Clase08_PRACTICA.ipynb` y `EstudIA_Clase08_PROFESOR.ipynb`. 33 celdas. Corridos en local con nbclient, en respaldo y en PostgreSQL, sin errores. Colab no se abrió.
- Clase: `ejemplos-clase/00` a `14`.
- Teoría: `docs/FUNDAMENTACION_TEORICA.md`. Rúbrica: `docs/RUBRICA_RETO.md`.
- Gráficos: `assets/01` a `16`, PNG y SVG. El 14, el 15 y el 16 salen del almacén. El resto es ilustrativo o simulado. El script es `scripts/generar_graficos.py`.
- Plan: `PLAN_DIAPOSITIVAS.md`, 40 diapositivas.

## Cronograma

18:00 preguntas. 18:10 descriptiva. 18:20 muestreo e intervalos. 18:35 hipótesis y Welch. 18:50 correlación y chi-cuadrado. 19:00 conexión. 19:10 descanso. 19:20 misión 1. 19:40 misión 2. 20:00 misión 3. 20:20 misión 4. 20:35 comité. 20:50 cierre.

La distribución de la hora está en `ejemplos-clase/00-como-dar-la-clase.md`.
