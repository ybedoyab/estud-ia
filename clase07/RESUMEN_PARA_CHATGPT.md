# Resumen para armar diapositivas y guion. Clase 07

No inventes host, columnas, relaciones ni cifras. Si un dato no está aquí ni en `docs/RESULTADOS_ESPERADOS.md`, no lo pongas en una diapositiva. No pidas ni escribas contraseñas.

## Tema y objetivos

Curso Análisis de Datos, Estud-IA 2026, capa 2. Clase 07, jueves 3 de diciembre de 2026, 18:00 a 21:00, hora de Colombia. Herramienta de clase: DBeaver. Alternativa equivalente: `notebooks/EstudIA_Clase07_PRACTICA.ipynb`.

Al terminar, el estudiante distingue un almacén analítico de la caja, lee el esquema estrella real, reconcilia un JOIN, escribe CTE encadenadas y usa ventanas para ranking, variación, acumulado, media móvil y participación.

Las clases 02 y 03 ya mostraron `WITH`, subconsultas, `ROW_NUMBER`, `RANK`, `LAG` y `SUM() OVER`. Esta clase no los presenta como novedad aislada: los aplica al estrella, añade `DENSE_RANK`, `LEAD`, marcos `ROWS BETWEEN`, variación interanual, margen ponderado, huérfanos y Pareto.

## Arquitectura real

No se creó nada para esta clase.

- Host `34.39.202.205`, puerto PgBouncer `6432`, base `retail_dwh`.
- Esquema de clase: `curso`. Usuario compartido `estudiante`. También existen `estudiante01` a `estudiante45`. Solo lectura.
- Físico, no se consulta en clase: `public.fact_sales`, `public.dim_product`, `public.dim_customer`, `public.dim_store`, `public.dim_date`.
- Vistas: `curso.ventas`, `curso.productos`, `curso.clientes`, `curso.tiendas`, `curso.fechas`. Definidas en `clase02/sql/03_spanish_views.sql` con `UNION ALL ... WHERE false`, por eso DBeaver no dibuja las llaves y un `INSERT` falla.
- Uniones: `ventas.id_producto = productos.id_producto`, y lo mismo con `id_cliente`, `id_tienda` e `id_fecha`.
- DBeaver de estudiantes: SSL modo `require`, como `clase02/docs/CONEXION_ESTUDIANTES.md`.
- Notebook: `sslmode=verify-full`, certificado `https://34.95.210.33.sslip.io/certs/estudia-lab-ca.crt`, `prepare_threshold=None`, autocommit. No bajes esa verificación para igualarla a DBeaver.
- Certificado de cliente: no hace falta.

Medidas aditivas en el hecho: `cantidad`, `importe_bruto`, `importe_neto`, `margen`. `margen_pct` y `descuento_pct` no se suman. `descuento_pct` es fracción: 0.10 es 10 %. El margen global correcto es `100 * SUM(margen) / NULLIF(SUM(importe_neto), 0)`.

No existen en este dataset: data lake, lakehouse, data mart separado, copo de nieve, constelación, SCD tipo 2. Mencionarlos como contraste y seguir.

Cada categoría tiene una subcategoría por el generador: Alimentación/Arroz, Deportes/Botella, Electrónica/Smartphone, Hogar/Almohada, Ropa/Pantalón. No lo presentes como un error del `GROUP BY`.

No uses nombre, apellido ni email de `curso.clientes`.

## Cifras para proyectar

Todas salen de PostgreSQL el 3 de diciembre de 2026.

- Conteos: 50000, 500, 2000, 50, 1096. Calendario del 2022-01-01 al 2024-12-31. 36 meses, ninguno sin venta.
- Huérfanos: 0. JOIN a las cuatro dimensiones: 50000 filas y neto 67568665.10, igual que el hecho.
- Margen 30069416.10. Ponderado 44.50. Promedio simple de `margen_pct` 41.75.
- 22 tiendas superan el promedio de su región. Andalucía: promedio 1339709.12. RetailCo Málaga 03: 1434397.44.
- Empate de juguete: Ana 90 fila 1 rank 1 dense 1. Luis 90 fila 2 rank 1 dense 1. Mara 80 fila 3 rank 3 dense 2.
- Primeros por categoría: Arroz Modelo 0168, 336189.65, 2.33 % de Alimentación. Botella Modelo 0184, 388412.35. Smartphone Modelo 0035, 347673.81. Almohada Modelo 0447, 319713.45. Pantalón Modelo 0111, 372558.21. Los dos siguientes de Alimentación pesan 2.27 y 2.21.
- Serie: 2022-01 venta 1869855.94 y variaciones NULL. 2023-01 venta 1987676.31, variación mensual 3.18, anual 6.30. 2023-02 venta 1673096.06, mensual -15.83, anual -5.67. 2024-12 venta 1924540.99, mensual 0.51, anual 1.36, acumulado 22616525.67, media de tres meses 1908439.75.
- Acumulado a diciembre: 2022 es 22380415.90, 2023 es 22571723.53, 2024 es 22616525.67. Sumados dan 67568665.10.
- Líderes: Málaga 03 (7.14 %), Zaragoza 03 (21.28 %), Valladolid 05 (20.96 %), Barcelona 05 (20.89 %), Madrid 03 (21.06 %), Alicante 04 (10.71 %), Bilbao 04 (20.91 %). La venta más alta entre líderes es Alicante 04, 1461683.26.
- Pareto: 272 productos siguen en 80 % o menos. El siguiente acumulado es 80.02. Hacen falta 273 para pasar el 80 %. La venta no está concentrada en un puñado de productos.

`LAG` de una fila es el mes anterior solo porque no hay huecos. `NULLIF` evita dividir entre cero. El primer periodo queda NULL, no cero. Una ventana no se filtra con `WHERE` en el mismo `SELECT`: se envuelve en CTE. El segundo criterio de `ORDER BY` hace estable el top 3 y, si hay empate de dinero, lo rompe. No digas que una CTE es más rápida.

## Cronograma que cabe en tres horas

18:00 teoría, archivos 01 y 02. 18:40 exploración y cardinalidad, archivos 03 y 04. 19:05 descanso. 19:15 CTE, archivos 05 y 06. 19:40 ventanas y ranking, archivos 07 y 08. 20:10 tiempo, acumulado y participación, archivos 09, 10 y 11. 20:40 caso, archivo 12. 20:55 cierre. Los archivos 13 y 14 son opcionales. El detalle está en `PLAN_DIAPOSITIVAS.md` y en `ejemplos-clase/00-como-dar-la-clase.md`.

## Archivos que puedes leer

- Guion de pizarra: `clase07/ejemplos-clase/00` a `14`.
- SQL: `clase07/sql/01_exploracion.sql` a `07_rendimiento.sql`, más `CONSULTAS_CLASE07.sql`.
- Ejercicios comentados y solucionario: `EJERCICIOS_ESTUDIANTES.sql`, `SOLUCIONARIO_DOCENTE.sql`. Seis ejercicios: conteo, JOIN, promedio regional, top 3, `LAG` de 12, participación. En el notebook del estudiante el único hueco ejecutable es `PARTITION BY COMPLETA`. El docente ya trae `PARTITION BY categoria`.
- Diagramas: `assets/estrella-real.mmd`, `estrella-vs-copo.mmd`, `oltp-olap.mmd`, `flujo-cte.mmd`, `group-by-vs-ventana.mmd`, `partition-by.mmd`, `rank-empates.mmd`, `lag-lead.mmd`, `marco-movil.mmd`.
- Conexión, diccionario y cifras: `docs/`.
- Prueba: `VALIDACION_TECNICA.md`.

## Estado de los notebooks y límites

Los dos notebooks tienen 21 celdas. Se ejecutaron en local con `nbclient`, no en Google Colab. El docente contra PostgreSQL terminó sin errores. El de práctica también: la celda incompleta no se envió al servidor. El docente, otra vez, corrió en el DuckDB de respaldo sin errores. Ese respaldo tiene cuatro ventas inventadas y no confirma ninguna cifra de este resumen.

`EXPLAIN` se ejecutó. `EXPLAIN ANALYZE` no. DBeaver no se abrió durante la validación. No hay diapositivas ni guion de Google Docs: eso te toca a ti, con este paquete.

Analogías que sí usó la clase: la caja y el informe del lunes, la factura y el catálogo, la hoja de totales por tienda, el podio de cada pasillo, el ticket del mes pasado y la caja que vuelve a cero en enero.
