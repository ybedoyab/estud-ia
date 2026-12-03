# Plan de diapositivas. Clase 07

180 minutos. No inventes cifras: usa `docs/RESULTADOS_ESPERADOS.md`. Los diagramas están en `assets/` y son Mermaid. El copo de nieve está marcado como ilustrativo. La estrella usa las vistas reales.

| Min | Título | Objetivo | Qué debe decir | Analogía | Diagrama | Ejemplo | Consulta y resultado |
|---|---|---|---|---|---|---|---|
| 8 | De la caja al informe | Distinguir OLTP y OLAP | Esta base se lee. No registra el ticket | La caja contra el informe del lunes | `oltp-olap.mmd` | `01-data-warehouse.md` | Sin SQL |
| 6 | Almacén, lago y lakehouse | Situar la base real | Hoy hay un almacén en PostgreSQL. No hay lago ni lakehouse desplegados | Bodega de facturas | ninguno | `01` | Sin SQL |
| 8 | Hecho y dimensiones | Nombrar grano y medidas | Una fila de ventas es una transacción. Categoría, región y mes viven fuera | Factura, catálogo, tiendas, calendario | `estrella-real.mmd` | `02-modelado-dimensional.md` | Sin SQL |
| 6 | Estrella, copo y constelación | Decir qué existe aquí | Categoría y subcategoría están dentro del producto. No hay segundo hecho ni SCD tipo 2 | El catálogo no se parte en cinco ficheros | `estrella-vs-copo.mmd` | `02` | Sin SQL |
| 5 | Medidas que no se promedian | Separar dinero y porcentaje | El margen de la empresa es 44,50. El promedio de porcentajes es 41,75 | No se promedia el descuento de cada ticket para saber el descuento del mes | ninguno | `04-granularidad-y-cardinalidad.md` | `02_modelado_dimensional.sql`. Neto 67568665.10, ponderado 44.50, simple 41.75 |
| 8 | Contar antes de creer | Ver el tamaño real | 50000, 500, 2000, 50, 1096 | Contar las cajas antes de sumar | `estrella-real.mmd` | `03-explorar-esquema-estrella.md` | `01_exploracion.sql` |
| 8 | El JOIN no duplica | Reconciliar | Cero huérfanos. 50000 filas y el mismo neto después de unir | Si la suma sube, uniste mal | ninguno | `04` | Cuatro ceros y 67568665.10 dos veces |
| 10 | Descanso | | | | | | |
| 8 | Una CTE es un paso con nombre | Ventas por tienda | La CTE no se guarda y no promete ir más rápido | La hoja donde anotas el total de cada tienda | `flujo-cte.mmd` | `05-cte-basicas.md` | `03_cte.sql`, primer bloque |
| 8 | Dos pasos | Tiendas sobre su región | 22 de 50. Málaga 03 vende 1434397.44 y el promedio de Andalucía es 1339709.12 | Comparar la tienda con las de su zona | `flujo-cte.mmd` | `06-cte-encadenadas.md` | Segunda consulta de `03_cte.sql` |
| 8 | El empate de Ana y Luis | ROW_NUMBER, RANK, DENSE_RANK | 1/1/1, 2/1/1, 3/3/2 | Dos estudiantes con la misma nota | `rank-empates.mmd` | `07-introduccion-window-functions.md` | `VALUES` de `04_window_functions.sql` |
| 10 | Top 3 por categoría | PARTITION BY | El puesto se reinicia. El id solo desempató | El podio de cada pasillo, no de todo el súper | `partition-by.mmd` y `group-by-vs-ventana.mmd` | `08-ranking-y-particiones.md` | Arroz 0168, Botella 0184, Smartphone 0035, Almohada 0447, Pantalón 0111 |
| 10 | Mes anterior y hace un año | LAG y NULLIF | Enero 2022 queda NULL. Enero 2023 crece 6,30 % interanual y 3,18 % contra diciembre | Mirar el ticket del mes pasado, no inventar un cero | `lag-lead.mmd` | `09-lag-lead-y-crecimiento.md` | `05_analisis_temporal.sql` |
| 8 | Acumulado y media de tres meses | Marcos ROWS | Diciembre acumula solo su año. Los tres diciembres suman el neto | La caja registradora que vuelve a cero en enero | `marco-movil.mmd` | `10-acumulados-y-promedios-moviles.md` | Acumulados 22380415.90, 22571723.53, 22616525.67. Media oct-dic 2024: 1908439.75 |
| 6 | El líder pesa poco | Participación | Arroz 0168 es el 2,33 % de Alimentación | Ser el primero de cien no es ser la mitad | `group-by-vs-ventana.mmd` | `11-participacion-porcentual.md` | 2.33, 2.27, 2.21 |
| 10 | Una tienda por región | Caso integrado | Siete líderes. Alicante 04 es la venta más alta, 1461683.26, y pesa 10,71 % | Quién gana su zona y cuánto de la zona se lleva | `estrella-real.mmd` | `12-caso-de-negocio.md` | Tabla de `VALIDACION_TECNICA.md` |
| 4 | El plan no es el tiempo | EXPLAIN, opcional | No lanzar ANALYZE con toda la clase | Mirar el mapa sin recorrer la carretera | ninguno | `13-rendimiento.md` | `07_rendimiento.sql` |
| 4 | Cierre y Pareto | Cinco ideas y el reto | 272 productos no pasan de 80. Hacen falta 273 | Pocos productos no se llevan casi toda la venta | ninguno | `14-reto-final.md` | 272 y 80.02 |

Cada categoría tiene una sola subcategoría. Dilo cuando salgan cinco nombres de producto muy parecidos. `descuento_pct` es una fracción. No muestres correos.
