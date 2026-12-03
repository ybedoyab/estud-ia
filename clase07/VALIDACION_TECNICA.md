# Validación técnica. Clase 07

Fecha de las pruebas: 3 de diciembre de 2026. Servidor existente de la clase 02. Usuario de lectura `estudiante`. Host `34.39.202.205`, puerto `6432`, base `retail_dwh`, TLS `verify-full` con el certificado `estudia-lab-ca.crt`. No se imprimió la contraseña. No hubo DDL ni DML. No se usó `EXPLAIN ANALYZE`.

El script `tests/validar_clase07.py` volvió a ejecutar las comprobaciones y, en la misma máquina, `nbclient` corrió el notebook docente. Google Colab no se abrió.

## PostgreSQL

| Comprobación | Resultado |
|---|---|
| Filas | ventas 50000, productos 500, clientes 2000, tiendas 50, fechas 1096 |
| Huérfanos producto, tienda, fecha y cliente | 0 |
| Filas del hecho y del JOIN a las cuatro dimensiones | 50000 y 50000 |
| Importe neto antes y después del JOIN | 67568665.10 y 67568665.10 |
| Margen ponderado `100 * SUM(margen) / SUM(importe_neto)` | 44.50 |
| `AVG(margen_pct)` | 41.75 |
| Tiendas sobre el promedio de su región | 22 |
| Primer producto de cada categoría | Arroz 0168 336189.65, Botella 0184 388412.35, Smartphone 0035 347673.81, Almohada 0447 319713.45, Pantalón 0111 372558.21 |
| Meses con venta | 36. Enero 2022 sin variación. Enero 2023: venta 1987676.31, variación anual 6.30 |
| Suma de los acumulados de diciembre | 67568665.10 |
| Pareto | 272 productos con acumulado menor o igual a 80. El siguiente marca 80.02 |
| `EXPLAIN` del total por región | devolvió un plan. No se midió con `ANALYZE` |

Tienda líder de cada región, misma consulta de `sql/06_caso_negocio.sql`:

| Región | Tienda | Venta | Participación |
|---|---|---:|---:|
| Andalucía | RetailCo Málaga 03 | 1434397.44 | 7.14 |
| Aragón | RetailCo Zaragoza 03 | 1457213.14 | 21.28 |
| Castilla y León | RetailCo Valladolid 05 | 1419483.10 | 20.96 |
| Cataluña | RetailCo Barcelona 05 | 1390840.30 | 20.89 |
| Comunidad de Madrid | RetailCo Madrid 03 | 1443142.78 | 21.06 |
| Comunitat Valenciana | RetailCo Alicante 04 | 1461683.26 | 10.71 |
| País Vasco | RetailCo Bilbao 04 | 1399638.34 | 20.91 |

## Notebooks

Ejecución local con `nbclient` y el intérprete de Python 3.12. No es una sesión de Google Colab.

| Notebook | Celdas | Errores | Origen |
|---|---:|---:|---|
| EstudIA_Clase07_PROFESOR.ipynb | 21 | 0 | PostgreSQL |
| EstudIA_Clase07_PRACTICA.ipynb | 21 | 0 | PostgreSQL. La celda con `COMPLETA` no se envió |
| EstudIA_Clase07_PROFESOR.ipynb | 21 | 0 | DuckDB de cuatro ventas |

El respaldo DuckDB solo demuestra que la sintaxis de los ejemplos del notebook también corre sin el servidor. Sus cifras no son las de esta tabla. `EXPLAIN` en DuckDB no es el plan de PostgreSQL.

## Qué no quedó probado

No se abrió DBeaver en esta validación. La conexión que debe usar el estudiante en DBeaver sigue documentada como SSL `require`, igual que en la clase 02. El notebook no baja a ese modo: mantiene `verify-full`.
