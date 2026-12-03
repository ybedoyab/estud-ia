# 1. Data Warehouse

Objetivo: decir qué es un almacén analítico y qué no es esta base.

Concepto: un Data Warehouse guarda historia integrada para preguntar, no para cobrar el ticket. OLTP registra la operación, una fila a la vez, con muchas actualizaciones. OLAP lee muchas filas y las resume.

Analogía: la caja del supermercado es OLTP. El informe del lunes, con ventas por categoría y tienda, es OLAP. El almacén es la bodega donde se ordenan las facturas para ese informe.

Qué decir: «Hoy no vamos a crear tablas. El almacén ya está. Nosotros leemos el esquema `curso`. Ayer, con dbt, cada quien transformaba en su DuckDB. Hoy la transformación ya ocurrió y la pregunta se hace en PostgreSQL».

Esta base es un Data Warehouse de retail, modelo estrella, en PostgreSQL. No es un data lake: no guardamos archivos crudos aquí. Un lakehouse no está desplegado. Un data mart sería un recorte, por ejemplo solo Alimentación. No lo separamos: las cinco categorías viven en el mismo esquema.

Pregunta de negocio: ¿este servidor sirve para registrar una venta nueva o para explicar las que ya ocurrieron?

No hay consulta en este bloque. El siguiente archivo entra al modelo.

Pregunta: ¿Airflow carga el dato o responde la pregunta de la categoría?

Respuesta que buscas: lo carga o lo programa. La pregunta analítica es SQL sobre el almacén.

Error frecuente: llamar Data Warehouse a cualquier base. Esta se usa en solo lectura y está organizada por hechos y dimensiones.

Transición: «si el informe necesita la categoría, la categoría no debería repetirse dentro de cada línea de la factura. Vive en un catálogo».
