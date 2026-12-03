"""Valida la clase 07 contra PostgreSQL. No imprime la contraseña."""
import csv
import os
import sys
from pathlib import Path

import pandas as pd
import psycopg

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
CA = Path(os.environ.get("TEMP", "/tmp")) / "estudia-lab-ca.crt"


def clave():
    ruta = REPO / "clase02" / "student_credentials.csv"
    with ruta.open(encoding="utf-8", newline="") as fh:
        fila = next(csv.DictReader(fh))
    return fila["usuario"], fila["password"]


def conectar():
    if not CA.exists() or CA.stat().st_size < 100:
        import requests
        CA.write_bytes(requests.get(
            "https://34.95.210.33.sslip.io/certs/estudia-lab-ca.crt", timeout=30
        ).content)
    usuario, password = clave()
    return psycopg.connect(
        host="34.39.202.205", port=6432, dbname="retail_dwh",
        user=usuario, password=password, sslmode="verify-full",
        sslrootcert=str(CA), connect_timeout=20, prepare_threshold=None,
        autocommit=True,
    )


def q(conn, sql):
    cur = conn.execute(sql)
    cols = [c.name for c in cur.description]
    return pd.DataFrame(cur.fetchall(), columns=cols)


def exigir(condicion, mensaje):
    if not condicion:
        raise SystemExit(mensaje)


def sql_archivo():
    conn = conectar()
    conteos = q(conn, """
        SELECT 'ventas' AS vista, COUNT(*)::int AS filas FROM curso.ventas
        UNION ALL SELECT 'productos', COUNT(*)::int FROM curso.productos
        UNION ALL SELECT 'clientes', COUNT(*)::int FROM curso.clientes
        UNION ALL SELECT 'tiendas', COUNT(*)::int FROM curso.tiendas
        UNION ALL SELECT 'fechas', COUNT(*)::int FROM curso.fechas
    """)
    mapa = dict(zip(conteos.vista, conteos.filas))
    exigir(mapa == {"ventas": 50000, "productos": 500, "clientes": 2000, "tiendas": 50, "fechas": 1096},
           f"conteos inesperados: {mapa}")

    huerfanos = q(conn, """
        SELECT
            (SELECT COUNT(*) FROM curso.ventas v LEFT JOIN curso.productos p
              ON p.id_producto = v.id_producto WHERE p.id_producto IS NULL) AS sin_producto,
            (SELECT COUNT(*) FROM curso.ventas v LEFT JOIN curso.tiendas t
              ON t.id_tienda = v.id_tienda WHERE t.id_tienda IS NULL) AS sin_tienda,
            (SELECT COUNT(*) FROM curso.ventas v LEFT JOIN curso.fechas f
              ON f.id_fecha = v.id_fecha WHERE f.id_fecha IS NULL) AS sin_fecha,
            (SELECT COUNT(*) FROM curso.ventas v LEFT JOIN curso.clientes c
              ON c.id_cliente = v.id_cliente WHERE c.id_cliente IS NULL) AS sin_cliente
    """).iloc[0]
    exigir(int(huerfanos.sum()) == 0, "hay huerfanos")

    recon = q(conn, """
        SELECT
            (SELECT COUNT(*) FROM curso.ventas) AS filas_hecho,
            (SELECT COUNT(*) FROM curso.ventas v
              JOIN curso.productos p ON p.id_producto = v.id_producto
              JOIN curso.clientes c ON c.id_cliente = v.id_cliente
              JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
              JOIN curso.fechas f ON f.id_fecha = v.id_fecha) AS filas_unidas,
            (SELECT ROUND(SUM(importe_neto), 2) FROM curso.ventas) AS neto_hecho,
            (SELECT ROUND(SUM(v.importe_neto), 2) FROM curso.ventas v
              JOIN curso.productos p ON p.id_producto = v.id_producto
              JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
              JOIN curso.fechas f ON f.id_fecha = v.id_fecha) AS neto_unido
    """).iloc[0]
    exigir(int(recon.filas_hecho) == int(recon.filas_unidas) == 50000, "el join multiplico filas")
    exigir(float(recon.neto_hecho) == float(recon.neto_unido) == 67568665.10, "el neto no cuadra")

    margen = q(conn, """
        SELECT ROUND(100.0 * SUM(margen) / NULLIF(SUM(importe_neto), 0), 2) AS ponderado,
               ROUND(AVG(margen_pct), 2) AS simple
        FROM curso.ventas
    """).iloc[0]
    exigir(float(margen.ponderado) == 44.50, "margen ponderado")
    exigir(float(margen.simple) == 41.75, "promedio simple")

    encima = q(conn, """
        WITH ventas_tienda AS (
            SELECT t.nombre, t.region, ROUND(SUM(v.importe_neto), 2) AS venta
            FROM curso.ventas v
            JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
            GROUP BY t.nombre, t.region
        ),
        promedio_region AS (
            SELECT region, ROUND(AVG(venta), 2) AS promedio
            FROM ventas_tienda GROUP BY region
        )
        SELECT v.region, v.nombre, v.venta
        FROM ventas_tienda v
        JOIN promedio_region p ON p.region = v.region
        WHERE v.venta > p.promedio
    """)
    exigir(len(encima) == 22, f"tiendas sobre promedio: {len(encima)}")

    top = q(conn, """
        WITH base AS (
            SELECT p.categoria, p.id_producto, p.nombre, ROUND(SUM(v.importe_neto), 2) AS venta
            FROM curso.ventas v
            JOIN curso.productos p ON p.id_producto = v.id_producto
            GROUP BY p.categoria, p.id_producto, p.nombre
        ),
        puestos AS (
            SELECT *, ROW_NUMBER() OVER (
                PARTITION BY categoria ORDER BY venta DESC, id_producto
            ) AS puesto FROM base
        )
        SELECT categoria, nombre, venta FROM puestos WHERE puesto = 1 ORDER BY categoria
    """)
    esperado = {
        "Alimentación": ("Arroz Modelo 0168", 336189.65),
        "Deportes": ("Botella Modelo 0184", 388412.35),
        "Electrónica": ("Smartphone Modelo 0035", 347673.81),
        "Hogar": ("Almohada Modelo 0447", 319713.45),
        "Ropa": ("Pantalón Modelo 0111", 372558.21),
    }
    for _, fila in top.iterrows():
        nombre, venta = esperado[fila.categoria]
        exigir(fila.nombre == nombre and float(fila.venta) == venta, f"top {fila.categoria}")

    serie = q(conn, """
        WITH meses AS (
            SELECT DATE_TRUNC('month', f.fecha)::date AS mes,
                   ROUND(SUM(v.importe_neto), 2) AS venta
            FROM curso.ventas v
            JOIN curso.fechas f ON f.id_fecha = v.id_fecha
            GROUP BY 1
        )
        SELECT mes::text AS mes, venta,
               ROUND(100.0 * (venta - LAG(venta, 12) OVER (ORDER BY mes))
                     / NULLIF(LAG(venta, 12) OVER (ORDER BY mes), 0), 2) AS variacion_anio,
               ROUND(SUM(venta) OVER (PARTITION BY EXTRACT(YEAR FROM mes) ORDER BY mes), 2) AS acumulado
        FROM meses ORDER BY mes
    """)
    exigir(len(serie) == 36, "meses")
    enero = serie[serie.mes == "2023-01-01"].iloc[0]
    exigir(float(enero.venta) == 1987676.31 and float(enero.variacion_anio) == 6.30, "enero 2023")
    exigir(pd.isna(serie.iloc[0].variacion_anio), "enero 2022 debe ser NULL")
    acumulados = serie.groupby(serie.mes.str.slice(0, 4)).acumulado.max()
    exigir(abs(float(acumulados.sum()) - 67568665.10) < 0.02, "acumulados anuales")

    texto_caso = (ROOT / "sql" / "06_caso_negocio.sql").read_text(encoding="utf-8")
    pareto = q(conn, texto_caso[texto_caso.index("WITH base AS (\n    SELECT p.id_producto"):])
    exigir(int(pareto.iloc[0, 0]) == 272 and float(pareto.iloc[0, 1]) == 80.02, "pareto")

    lideres = q(conn, """
        WITH por_tienda AS (
            SELECT t.region, t.nombre, ROUND(SUM(v.importe_neto), 2) AS venta
            FROM curso.ventas v
            JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
            GROUP BY t.region, t.nombre
        ),
        marcada AS (
            SELECT region, nombre, venta,
                   ROW_NUMBER() OVER (PARTITION BY region ORDER BY venta DESC, nombre) AS puesto,
                   ROUND(100.0 * venta / NULLIF(SUM(venta) OVER (PARTITION BY region), 0), 2) AS participacion
            FROM por_tienda
        )
        SELECT region, nombre, venta, participacion FROM marcada WHERE puesto = 1 ORDER BY region
    """)
    print(lideres.to_string(index=False))
    plan = q(conn, """
        EXPLAIN
        SELECT t.region, SUM(v.importe_neto)
        FROM curso.ventas v
        JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
        GROUP BY t.region
    """)
    exigir(len(plan) > 0, "explain vacio")
    conn.close()
    print("sql postgresql ok")


def notebooks():
    practica = (ROOT / "notebooks" / "EstudIA_Clase07_PRACTICA.ipynb").read_text(encoding="utf-8")
    profesor = (ROOT / "notebooks" / "EstudIA_Clase07_PROFESOR.ipynb").read_text(encoding="utf-8")
    exigir("PARTITION BY COMPLETA" in practica, "falta el ejercicio")
    exigir("PARTITION BY COMPLETA" not in profesor, "el notebook docente quedó incompleto")
    exigir("PARTITION BY categoria" in profesor, "falta la solucion")
    exigir("verify-full" in profesor and "prepare_threshold" in profesor, "conexion")
    usuario, password = clave()
    os.environ["ESTUDIA_USUARIO"] = usuario
    os.environ["ESTUDIA_PASSWORD"] = password
    os.environ["ESTUDIA_MODO"] = "postgres"
    import nbformat
    from nbclient import NotebookClient
    nb = nbformat.read(ROOT / "notebooks" / "EstudIA_Clase07_PROFESOR.ipynb", as_version=4)
    cliente = NotebookClient(nb, timeout=180, kernel_name="python3",
                             resources={"metadata": {"path": str(ROOT)}})
    cliente.execute()
    errores = [c for c in nb.cells if c.cell_type == "code" and c.get("outputs")
               and any(o.get("output_type") == "error" for o in c.outputs)]
    exigir(not errores, "el notebook docente tuvo errores")
    texto = "\n".join("".join(o.get("text", [])) for c in nb.cells for o in c.get("outputs", [])
                      if o.get("output_type") == "stream")
    exigir("50000" in str(nb), "el notebook no mostró 50000")
    print("notebook docente ok", "celdas", len(nb.cells))
    del os.environ["ESTUDIA_PASSWORD"]


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "tests"))
    from construir_notebooks import main
    main()
    sql_archivo()
    notebooks()
