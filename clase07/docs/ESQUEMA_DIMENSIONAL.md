# Esquema dimensional

El físico, que el estudiante no consulta, es `public.fact_sales`, `public.dim_product`, `public.dim_customer`, `public.dim_store` y `public.dim_date`.

La clase usa las vistas de `clase02/sql/03_spanish_views.sql`. DBeaver no muestra las llaves foráneas de esas vistas. El diagrama de clase es `assets/estrella-real.mmd`.

| Vista | Grano | Clave de unión |
|---|---|---|
| curso.ventas | una transacción | id_producto, id_cliente, id_tienda, id_fecha |
| curso.productos | un producto | id_producto |
| curso.clientes | un cliente | id_cliente |
| curso.tiendas | una tienda | id_tienda |
| curso.fechas | un día | id_fecha, formato YYYYMMDD |

`id_*` es clave sustituta. `codigo_producto` y `codigo_cliente` son claves naturales. Se une por el id.

No hay copo de nieve: categoría y subcategoría están dentro del producto. No hay segundo hecho: no es una constelación. No hay columnas de vigencia: no hay SCD tipo 2.

Medido el 3 de diciembre de 2026: 50 000 ventas, 500 productos, 2 000 clientes, 50 tiendas, 1 096 días, del 1 de enero de 2022 al 31 de diciembre de 2024. Cero huérfanos. El JOIN a las cuatro dimensiones sigue en 50 000 filas y el mismo importe neto, 67 568 665,10.

Cada categoría tiene una subcategoría: Alimentación/Arroz, Deportes/Botella, Electrónica/Smartphone, Hogar/Almohada, Ropa/Pantalón. Es el generador, no un error de la consulta.

No hace falta el nombre ni el correo del cliente para estas preguntas.
