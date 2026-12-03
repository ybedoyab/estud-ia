# Cómo dar la clase 07

Fecha: jueves 3 de diciembre de 2026, 18:00 a 21:00. Herramienta principal: DBeaver. Alternativa: el notebook de `notebooks/`.

Conéctate como `estudiante`, solo lectura. La contraseña no va en este archivo. TLS en DBeaver: Use SSL, modo `require`, como en la clase 02. No hace falta certificado de cliente.

Abre los archivos de esta carpeta en orden. Cada uno trae qué decir, la consulta para copiar y el resultado ya medido en PostgreSQL.

| Hora | Archivo | Tipo |
|---|---|---|
| 18:00 | `01-data-warehouse.md` | Obligatorio, teoría |
| 18:15 | `02-modelado-dimensional.md` | Obligatorio, teoría |
| 18:40 | `03-explorar-esquema-estrella.md` | Obligatorio |
| 18:52 | `04-granularidad-y-cardinalidad.md` | Obligatorio |
| 19:05 | Descanso | |
| 19:15 | `05-cte-basicas.md` | Obligatorio |
| 19:28 | `06-cte-encadenadas.md` | Obligatorio |
| 19:40 | `07-introduccion-window-functions.md` | Obligatorio |
| 19:55 | `08-ranking-y-particiones.md` | Obligatorio |
| 20:10 | `09-lag-lead-y-crecimiento.md` | Obligatorio |
| 20:25 | `10-acumulados-y-promedios-moviles.md` | Obligatorio |
| 20:35 | `11-participacion-porcentual.md` | Obligatorio |
| 20:40 | `12-caso-de-negocio.md` | Obligatorio |
| 20:50 | `13-rendimiento.md` | Opcional |
| 20:55 | `14-reto-final.md` | Opcional |

Si vas tarde, no cortes el ranking ni el LAG. Corta el reto y el EXPLAIN.

## Qué no repetir como si fuera nuevo

En las clases 02 y 03 ya aparecieron `WITH`, subconsultas, `ROW_NUMBER`, `RANK`, `LAG` y `SUM() OVER`. Hoy se usan sobre el esquema estrella, con empates, marcos de ventana y variación interanual.

## Tres avisos, léelos al empezar

- Una fila de `curso.ventas` es una transacción. Hay 50 000.
- `descuento_pct` es una fracción. `0.10` es 10 %.
- Cada categoría tiene una sola subcategoría: Alimentación es Arroz, Ropa es Pantalón, Hogar es Almohada, Deportes es Botella, Electrónica es Smartphone. No es un error del GROUP BY.

## Números de control

| Comprobación | Resultado |
|---|---|
| Ventas, productos, clientes, tiendas, fechas | 50 000, 500, 2 000, 50, 1 096 |
| Fechas | 2022-01-01 a 2024-12-31, 36 meses, todos con venta |
| Filas después del JOIN a las cuatro dimensiones | 50 000 |
| Importe neto | 67 568 665,10 |
| Margen ponderado | 44,50 % |
| Promedio simple de `margen_pct` | 41,75 %. No es el margen de la empresa |
| Tiendas sobre el promedio de su región | 22 de 50 |
| Productos para pasar el 80 % de la venta | 273 |

No hagas INSERT. Si alguien lo prueba sobre `curso.productos`, debe fallar. No lo dejes como ejercicio.
