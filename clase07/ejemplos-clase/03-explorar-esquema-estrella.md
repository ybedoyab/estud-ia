# 3. Explorar el esquema estrella

Objetivo: ver filas, columnas y el grano antes de agregar.

Concepto: la vista `curso.*` es lo que el estudiante puede leer. DBeaver no va a dibujar las llaves foráneas de esas vistas. El diagrama está en `assets/estrella-real.mmd`.

Qué decir: «Cuenten antes de creer el informe. Una fila de ventas es una transacción. Una fila de productos es un producto».

Pregunta de negocio: ¿de qué tamaño es el almacén que vamos a resumir?

```sql
SELECT 'ventas' AS vista, COUNT(*) AS filas FROM curso.ventas
UNION ALL SELECT 'productos', COUNT(*) FROM curso.productos
UNION ALL SELECT 'clientes', COUNT(*) FROM curso.clientes
UNION ALL SELECT 'tiendas', COUNT(*) FROM curso.tiendas
UNION ALL SELECT 'fechas', COUNT(*) FROM curso.fechas
ORDER BY vista;
```

Resultado real: fechas 1 096, clientes 2 000, productos 500, tiendas 50, ventas 50 000.

Líneas: `UNION ALL` apila conteos. `ORDER BY vista` ordena el resultado, no cambia las cuentas.

```sql
SELECT id_transaccion, id_fecha, id_producto, id_cliente, id_tienda, cantidad, importe_neto
FROM curso.ventas
ORDER BY id_transaccion
LIMIT 5;
```

Resultado: cinco transacciones distintas. No muestres el correo del cliente.

Pregunta: ¿qué representa `id_fecha` si todavía no vimos el calendario?

Ejercicio: añade `importe_bruto` y `margen` a esa consulta.

Error frecuente: `SELECT *` de clientes y dejar correos en la pantalla compartida.

Transición: «ahora comprobamos que cada id de la venta existe en su dimensión».
