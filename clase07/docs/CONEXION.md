# Conexión de la clase 07

La base es la de la clase 02. No hay servidor nuevo ni permisos nuevos.

| Dato | Valor |
|---|---|
| Host | 34.39.202.205 |
| Puerto | 6432 |
| Base | retail_dwh |
| Esquema | curso |
| Usuario de clase | estudiante |
| Usuarios individuales | estudiante01 a estudiante45 |

La contraseña no está en este repositorio público. Cada quien usa la que recibió. No la pegues en el chat ni en el notebook.

## DBeaver

Igual que `clase02/docs/CONEXION_ESTUDIANTES.md`:

1. PostgreSQL.
2. Host, puerto, base y usuario de la tabla.
3. SSL: Use SSL, modo `require`.
4. Prueba con `SELECT COUNT(*) FROM curso.ventas;`. Debe devolver 50 000.

No hace falta certificado de cliente. No cambies el modo SSL a `disable`.

## Google Colab

Abre `notebooks/EstudIA_Clase07_PRACTICA.ipynb`. El runtime es CPU. La primera celda instala `psycopg` y `pandas`, pide usuario y contraseña sin mostrarlos, descarga el certificado de `https://34.95.210.33.sslip.io/certs/estudia-lab-ca.crt` y conecta con `sslmode=verify-full`.

Esa verificación es más estricta que el `require` de DBeaver. No la bajes.

Si no hay red hacia el servidor, la misma celda puede activar un respaldo local. Ese respaldo es DuckDB, no PostgreSQL. Sirve para practicar la forma de las consultas. Los 50 000 y el importe 67 568 665,10 solo salen del servidor.

## Solo lectura

`curso.ventas`, `curso.productos`, `curso.clientes`, `curso.tiendas` y `curso.fechas` se leen. Un `INSERT` debe fallar. No se crean tablas en esta clase.
