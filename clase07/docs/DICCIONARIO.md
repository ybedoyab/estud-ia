# Diccionario de las columnas que usa la clase

## curso.ventas

| Columna | Uso en clase |
|---|---|
| id_transaccion | identificador de la fila de hecho |
| id_fecha, id_producto, id_cliente, id_tienda | claves hacia las dimensiones |
| cantidad | unidades. Aditiva |
| precio_unitario | precio de esa transacción. No se suma para obtener la venta |
| descuento_pct | fracción. 0.10 es 10 % |
| importe_bruto, importe_neto, margen | dinero. Aditivos |
| margen_pct | porcentaje de la transacción. No aditivo |
| metodo_pago, canal | atributos de la transacción |

## curso.productos

id_producto, codigo_producto, nombre, categoria, subcategoria, marca, proveedor, costo_unitario, precio_unitario, margen_pct.

`precio_unitario` aquí es del catálogo, no de la factura.

## curso.tiendas

id_tienda, nombre, ciudad, region, pais, tipo, metros_cuadrados.

## curso.fechas

id_fecha, fecha, dia_semana_num, dia_semana, dia_mes, dia_anio, semana, mes, nombre_mes, trimestre, semestre, anio, es_fin_de_semana, es_festivo.

`nombre_mes` está en español. No ordenes la serie por ese texto.

## curso.clientes

id_cliente, codigo_cliente, nombre, apellido, email, ciudad, region, segmento, cliente_desde.

La clase no selecciona nombre, apellido ni email.
