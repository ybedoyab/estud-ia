"""Genera los dos notebooks de la clase 07. No contiene contraseñas."""
from pathlib import Path
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks"

CONEXION = r'''
import os
from pathlib import Path
import pandas as pd
import requests

HOST = "34.39.202.205"
PORT = 6432
DBNAME = "retail_dwh"
CA_URL = "https://34.95.210.33.sslip.io/certs/estudia-lab-ca.crt"
_conn = None
_modo = None

def _certificado():
    destino = Path("/tmp/estudia-lab-ca.crt")
    if os.name == "nt":
        destino = Path(os.environ.get("TEMP", ".")) / "estudia-lab-ca.crt"
    if not destino.exists() or destino.stat().st_size < 100:
        destino.write_bytes(requests.get(CA_URL, timeout=30).content)
    return str(destino)

def _postgres():
    import psycopg
    usuario = os.environ.get("ESTUDIA_USUARIO")
    clave = os.environ.get("ESTUDIA_PASSWORD")
    if not usuario or not clave:
        import getpass
        usuario = input("Usuario PostgreSQL: ").strip()
        clave = getpass.getpass("Contraseña: ")
    conn = psycopg.connect(
        host=HOST, port=PORT, dbname=DBNAME, user=usuario, password=clave,
        sslmode="verify-full", sslrootcert=_certificado(),
        connect_timeout=20, prepare_threshold=None, autocommit=True,
    )
    return conn

def _respaldo():
    import duckdb
    con = duckdb.connect()
    con.execute("CREATE SCHEMA curso")
    con.execute("""
        CREATE TABLE curso.fechas AS
        SELECT * FROM (VALUES
            (20220115, DATE '2022-01-15'),
            (20220215, DATE '2022-02-15'),
            (20230115, DATE '2023-01-15')
        ) t(id_fecha, fecha)
    """)
    con.execute("""
        CREATE TABLE curso.productos AS
        SELECT * FROM (VALUES
            (1, 'Arroz Modelo 0001', 'Alimentación'),
            (2, 'Pantalón Modelo 0002', 'Ropa')
        ) t(id_producto, nombre, categoria)
    """)
    con.execute("""
        CREATE TABLE curso.tiendas AS
        SELECT * FROM (VALUES
            (1, 'Tienda Norte', 'Andalucía'),
            (2, 'Tienda Sur', 'Andalucía')
        ) t(id_tienda, nombre, region)
    """)
    con.execute("""
        CREATE TABLE curso.clientes AS
        SELECT * FROM (VALUES (1), (2)) t(id_cliente)
    """)
    con.execute("""
        CREATE TABLE curso.ventas AS
        SELECT * FROM (VALUES
            (1, 20220115, 1, 1, 1, 2, 100.00, 120.00, 40.00, 40.00),
            (2, 20220115, 2, 2, 2, 1, 50.00, 60.00, 10.00, 20.00),
            (3, 20220215, 1, 1, 1, 1, 80.00, 90.00, 30.00, 37.50),
            (4, 20230115, 2, 2, 2, 3, 90.00, 100.00, 20.00, 22.22)
        ) t(id_transaccion, id_fecha, id_producto, id_cliente, id_tienda,
             cantidad, importe_neto, importe_bruto, margen, margen_pct)
    """)
    print("Respaldo DuckDB. No es PostgreSQL y no tiene las 50000 ventas.")
    return con

def conectar():
    global _conn, _modo
    if _conn is not None:
        return _conn
    if os.environ.get("ESTUDIA_MODO", "postgres") == "respaldo":
        _modo = "respaldo"
        _conn = _respaldo()
    else:
        _modo = "postgres"
        _conn = _postgres()
        print("Conectado a PostgreSQL en solo lectura. La contraseña no se imprime.")
    return _conn

def sql(consulta):
    texto = consulta.strip().rstrip(";")
    inicio = texto.lstrip("(\n ").upper()
    if not inicio.startswith(("SELECT", "WITH", "EXPLAIN", "VALUES")):
        raise ValueError("Esta clase solo ejecuta SELECT, WITH o EXPLAIN.")
    if "COMPLETA" in texto:
        print("La consulta todavía contiene COMPLETA. No se envió al servidor.")
        return pd.DataFrame()
    global _conn
    conectar()
    try:
        if _modo == "postgres":
            cur = _conn.execute(texto)
            columnas = [c.name for c in cur.description] if cur.description else []
            return pd.DataFrame(cur.fetchall(), columns=columnas)
        return _conn.execute(texto).df()
    except Exception:
        try:
            _conn.close()
        except Exception:
            pass
        _conn = None
        raise

conectar()
'''

def md(texto):
    return nbf.v4.new_markdown_cell(texto)

def code(texto):
    return nbf.v4.new_code_cell(texto)

def armar(profesor):
    nb = nbf.v4.new_notebook()
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    celdas = []
    celdas.append(md(
        "# Estud-IA clase 07. Data Warehouse y SQL analítico\n\n"
        "Misma práctica que DBeaver. Las consultas salen de `ejemplos-clase/`.\n\n"
        "Elige el origen con la variable de entorno `ESTUDIA_MODO`: `postgres` o `respaldo`. "
        "El respaldo es DuckDB, con cuatro ventas de ejemplo. No uses sus cifras como resultado del almacén.\n\n"
        "DBeaver sigue pidiendo SSL `require`. Este notebook usa `verify-full` y el certificado del laboratorio."
    ))
    celdas.append(code("import sys\n!{sys.executable} -m pip install -q 'psycopg[binary]==3.2.13' pandas requests duckdb"))
    celdas.append(code(CONEXION))
    bloques = [
        ("## 3. Exploración\n\n¿Cuántas filas tiene cada vista?",
         """sql('''
SELECT 'ventas' AS vista, COUNT(*) AS filas FROM curso.ventas
UNION ALL SELECT 'productos', COUNT(*) FROM curso.productos
UNION ALL SELECT 'clientes', COUNT(*) FROM curso.clientes
UNION ALL SELECT 'tiendas', COUNT(*) FROM curso.tiendas
UNION ALL SELECT 'fechas', COUNT(*) FROM curso.fechas
ORDER BY vista
''')"""),
        ("## 4. Huérfanos y reconciliación\n\nUn JOIN correcto no cambia el número de transacciones ni el importe neto.",
         """sql('''
SELECT
    (SELECT COUNT(*) FROM curso.ventas v
      LEFT JOIN curso.productos p ON p.id_producto = v.id_producto
      WHERE p.id_producto IS NULL) AS sin_producto,
    (SELECT COUNT(*) FROM curso.ventas) AS filas_hecho,
    (SELECT ROUND(SUM(importe_neto), 2) FROM curso.ventas) AS neto
''')"""),
        ("## 4. Margen ponderado\n\nEl porcentaje de la empresa es dinero sobre dinero. `AVG(margen_pct)` no lo es.",
         """sql('''
SELECT ROUND(SUM(importe_neto), 2) AS importe_neto,
       ROUND(SUM(margen), 2) AS margen,
       ROUND(100.0 * SUM(margen) / NULLIF(SUM(importe_neto), 0), 2) AS margen_ponderado,
       ROUND(AVG(margen_pct), 2) AS promedio_simple
FROM curso.ventas
''')"""),
        ("## 6. Tiendas sobre el promedio de su región\n\nLa CTE nombra el paso. No afirma nada sobre la velocidad.",
         """sql('''
WITH ventas_tienda AS (
    SELECT t.nombre, t.region, ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
    GROUP BY t.nombre, t.region
),
promedio_region AS (
    SELECT region, ROUND(AVG(venta), 2) AS promedio
    FROM ventas_tienda
    GROUP BY region
)
SELECT v.region, v.nombre, v.venta, p.promedio
FROM ventas_tienda v
JOIN promedio_region p ON p.region = v.region
WHERE v.venta > p.promedio
ORDER BY v.region, v.venta DESC
''')"""),
        ("## 7. Empates\n\nAna y Luis tienen el mismo puntaje. `RANK` no se salta solo un puesto: salta al siguiente número libre. `DENSE_RANK` no deja hueco.",
         """sql('''
WITH notas (nombre, puntaje) AS (
    VALUES ('Ana', 90), ('Luis', 90), ('Mara', 80)
)
SELECT nombre, puntaje,
       ROW_NUMBER() OVER (ORDER BY puntaje DESC) AS fila,
       RANK() OVER (ORDER BY puntaje DESC) AS rank,
       DENSE_RANK() OVER (ORDER BY puntaje DESC) AS dense_rank
FROM notas
ORDER BY puntaje DESC, nombre
''')"""),
        ("## 9 y 10. Serie mensual\n\n`LAG` de 12 filas es el año anterior porque no faltan meses. El primer valor queda NULL.",
         """sql('''
WITH meses AS (
    SELECT DATE_TRUNC('month', f.fecha)::date AS mes,
           ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.fechas f ON f.id_fecha = v.id_fecha
    GROUP BY 1
),
serie AS (
    SELECT mes, venta,
           LAG(venta) OVER (ORDER BY mes) AS mes_anterior,
           LAG(venta, 12) OVER (ORDER BY mes) AS hace_un_anio,
           SUM(venta) OVER (
               PARTITION BY EXTRACT(YEAR FROM mes) ORDER BY mes
           ) AS acumulado_anio,
           ROUND(AVG(venta) OVER (
               ORDER BY mes ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
           ), 2) AS media_3_meses
    FROM meses
)
SELECT mes, venta, mes_anterior, hace_un_anio, acumulado_anio, media_3_meses,
       ROUND(100.0 * (venta - mes_anterior) / NULLIF(mes_anterior, 0), 2) AS variacion_mes,
       ROUND(100.0 * (venta - hace_un_anio) / NULLIF(hace_un_anio, 0), 2) AS variacion_anio
FROM serie
ORDER BY mes
''')"""),
        ("## 11. Participación de Alimentación",
         """sql('''
WITH base AS (
    SELECT p.nombre, ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.productos p ON p.id_producto = v.id_producto
    WHERE p.categoria = 'Alimentación'
    GROUP BY p.nombre
)
SELECT nombre, venta,
       ROUND(100.0 * venta / NULLIF(SUM(venta) OVER (), 0), 2) AS participacion
FROM base
ORDER BY venta DESC
LIMIT 5
''')"""),
        ("## 13. Plan, sin ejecutarlo dos veces\n\n`EXPLAIN` no mide el tiempo. No uses `ANALYZE` en el servidor compartido.",
         """sql('''
EXPLAIN
SELECT t.region, ROUND(SUM(v.importe_neto), 2) AS venta
FROM curso.ventas v
JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
GROUP BY t.region
''')"""),
    ]
    for titulo, consulta in bloques:
        celdas.append(md(titulo))
        celdas.append(code(consulta))

    celdas.append(md(
        "## 8. Ejercicio. Tres productos por categoría\n\n"
        "Completa la partición. En PostgreSQL, Alimentación debe empezar por Arroz Modelo 0168 y 336189.65. "
        "En el respaldo los nombres y las cifras son otros."
    ))
    if profesor:
        consulta_e = """sql('''
WITH base AS (
    SELECT p.categoria, p.id_producto, p.nombre, ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.productos p ON p.id_producto = v.id_producto
    GROUP BY p.categoria, p.id_producto, p.nombre
),
puestos AS (
    SELECT *, ROW_NUMBER() OVER (
        PARTITION BY categoria
        ORDER BY venta DESC, id_producto
    ) AS puesto
    FROM base
)
SELECT categoria, puesto, nombre, venta
FROM puestos
WHERE puesto <= 3
ORDER BY categoria, puesto
''')"""
    else:
        consulta_e = """sql('''
WITH base AS (
    SELECT p.categoria, p.id_producto, p.nombre, ROUND(SUM(v.importe_neto), 2) AS venta
    FROM curso.ventas v
    JOIN curso.productos p ON p.id_producto = v.id_producto
    GROUP BY p.categoria, p.id_producto, p.nombre
),
puestos AS (
    SELECT *, ROW_NUMBER() OVER (
        PARTITION BY COMPLETA
        ORDER BY venta DESC, id_producto
    ) AS puesto
    FROM base
)
SELECT categoria, puesto, nombre, venta
FROM puestos
WHERE puesto <= 3
ORDER BY categoria, puesto
''')"""
    celdas.append(code(consulta_e))
    nb.cells = celdas
    return nb

def main():
    OUT.mkdir(exist_ok=True)
    nbf.write(armar(False), OUT / "EstudIA_Clase07_PRACTICA.ipynb")
    nbf.write(armar(True), OUT / "EstudIA_Clase07_PROFESOR.ipynb")
    partes = ["01_exploracion.sql", "02_modelado_dimensional.sql", "03_cte.sql",
              "04_window_functions.sql", "05_analisis_temporal.sql", "06_caso_negocio.sql",
              "07_rendimiento.sql"]
    destino = ROOT / "sql" / "CONSULTAS_CLASE07.sql"
    trozos = ["-- Consultas de la clase 07, en el orden de ejemplos-clase.\n-- Ejecuta cada bloque por separado.\n"]
    for nombre in partes:
        trozos.append(f"\n-- ===== {nombre} =====\n")
        trozos.append((ROOT / "sql" / nombre).read_text(encoding="utf-8"))
    destino.write_text("".join(trozos), encoding="utf-8")
    print("notebooks y consultas consolidadas")

if __name__ == "__main__":
    main()
