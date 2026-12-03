# 2. Modelado dimensional

Objetivo: nombrar hecho, dimensión, medida, atributo, grano y esquema estrella con las vistas reales.

Concepto: `curso.ventas` es la tabla de hechos. Una fila es una transacción. Las medidas están ahí: `cantidad`, `importe_bruto`, `importe_neto`, `margen`. `curso.productos`, `curso.clientes`, `curso.tiendas` y `curso.fechas` son dimensiones. Sus columnas son atributos: categoría, región, mes.

Analogía: la factura es el hecho. El catálogo, el directorio de tiendas y el calendario son las dimensiones. La estrella se dibuja con la factura en el centro.

Qué decir: «`id_producto` en la venta es clave foránea. `id_producto` en el catálogo es la clave de esa dimensión. En el físico son surrogate keys, `product_sk`. El código de negocio, `codigo_producto`, es la clave natural. Nosotros unimos por el id sustituto, que es el que viaja en la venta».

Relación: una categoría tiene muchos productos y un producto tiene muchas ventas. Uno a muchos. Un copo de nieve separaría categoría y subcategoría en otras tablas. Aquí la subcategoría está dentro de `curso.productos`: es estrella, no copo. Una constelación tendría otro hecho, por ejemplo inventario, compartiendo dimensiones. No hay ese segundo hecho.

Medidas: `importe_neto` y `cantidad` son aditivas: se pueden sumar. Un saldo de inventario sería semiaditivo: se suma entre tiendas, no entre meses. `margen_pct` es no aditivo: no se suma y tampoco se promedia para obtener el margen de la empresa.

SCD, una frase: el tipo 1 pisa el atributo viejo. El tipo 2 guarda una fila nueva cuando el cliente cambia de segmento. Este curso no trae vigencia ni versión. No lo busquen en DBeaver.

dbt y Medallion: el hecho y las dimensiones son la capa Gold. dbt pudo haberlas construido. Hoy ya están y las consultamos.

Pregunta de negocio: ¿dónde vive la categoría de un arroz, en la venta o en el catálogo?

Consulta: ninguna todavía. El diagrama está en `assets/estrella-real.mmd`. El copo de nieve de `assets/estrella-vs-copo.mmd` está marcado como ilustrativo.

Pregunta: ¿por qué no unimos por el nombre del producto?

Error frecuente: tratar `precio_unitario` del catálogo como si fuera la venta.

Transición: «vamos a contar las filas y a comprobar que el JOIN no las duplica».
