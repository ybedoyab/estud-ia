"""Valida la clase 08. No imprime la contraseña ni guarda el almacén."""
import csv
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
sys.path.insert(0, str(ROOT))
CA = Path(os.environ.get("TEMP", "/tmp")) / "estudia-lab-ca.crt"


def exigir(condicion, mensaje):
    if not condicion:
        raise SystemExit(mensaje)


def clave():
    ruta = REPO / "clase02" / "student_credentials.csv"
    with ruta.open(encoding="utf-8", newline="") as fh:
        return next(csv.DictReader(fh))


def cargar_almacen():
    import pandas as pd
    import psycopg
    fila = clave()
    consulta = """
        SELECT v.id_cliente, v.cantidad, v.descuento_pct, v.importe_bruto,
               v.importe_neto, v.margen, v.canal, v.metodo_pago,
               p.categoria, c.segmento
        FROM curso.ventas v
        JOIN curso.productos p ON p.id_producto = v.id_producto
        JOIN curso.clientes c ON c.id_cliente = v.id_cliente
    """
    with psycopg.connect(
        host="34.39.202.205", port=6432, dbname="retail_dwh",
        user=fila["usuario"], password=fila["password"], sslmode="verify-full",
        sslrootcert=str(CA), connect_timeout=20, prepare_threshold=None, autocommit=True,
    ) as conn:
        cur = conn.execute(consulta)
        datos = pd.DataFrame(cur.fetchall(), columns=[c.name for c in cur.description])
    for columna in ["cantidad", "descuento_pct", "importe_bruto", "importe_neto", "margen"]:
        datos[columna] = pd.to_numeric(datos[columna])
    return datos


def estadisticas_almacen(datos):
    from lib.estadistica import asociacion, resumen_numerico
    ticket = resumen_numerico(datos["importe_neto"])
    exigir(ticket["n"] == 50000, "conteo")
    exigir(abs(ticket["media"] - 1351.37) < 0.02, "media")
    exigir(abs(ticket["mediana"] - 1007.83) < 0.02, "mediana")
    pares = {
        "neto": asociacion(datos["descuento_pct"], datos["importe_neto"]),
        "cantidad": asociacion(datos["descuento_pct"], datos["cantidad"]),
        "bruto": asociacion(datos["descuento_pct"], datos["importe_bruto"]),
        "margen": asociacion(datos["descuento_pct"], datos["margen"]),
    }
    exigir(abs(pares["neto"]["pearson"] + 0.0657) < 0.01, "pearson neto")
    print("almacen", {k: (round(v["pearson"], 4), round(v["spearman"], 4)) for k, v in pares.items()})
    print("ticket", {k: round(ticket[k], 2) if isinstance(ticket[k], float) else ticket[k]
                     for k in ["media", "mediana", "desviacion_muestral", "iqr", "n_sobre_tukey"]})


def notebooks(modo):
    import nbformat
    from nbclient import NotebookClient
    entorno = os.environ.copy()
    entorno["ESTUDIA_MODO"] = modo
    if modo == "postgres":
        fila = clave()
        entorno["ESTUDIA_USUARIO"] = fila["usuario"]
        entorno["ESTUDIA_PASSWORD"] = fila["password"]
    else:
        entorno.pop("ESTUDIA_PASSWORD", None)
    os.environ.update({k: v for k, v in entorno.items() if k.startswith("ESTUDIA_") and k != "ESTUDIA_PASSWORD"})
    if modo == "postgres":
        os.environ["ESTUDIA_PASSWORD"] = entorno["ESTUDIA_PASSWORD"]
    else:
        os.environ.pop("ESTUDIA_PASSWORD", None)
    for nombre in ["EstudIA_Clase08_PROFESOR.ipynb", "EstudIA_Clase08_PRACTICA.ipynb"]:
        nb = nbformat.read(ROOT / "notebooks" / nombre, as_version=4)
        NotebookClient(
            nb, timeout=600, kernel_name="clase08",
            resources={"metadata": {"path": str(ROOT)}},
        ).execute()
        errores = []
        for i, celda in enumerate(nb.cells):
            for salida in celda.get("outputs", []):
                if salida.get("output_type") == "error":
                    errores.append((nombre, i, salida.get("ename"), str(salida.get("evalue"))[:300]))
        exigir(not errores, str(errores))
        print("ok", nombre, modo, "celdas", len(nb.cells))
    os.environ.pop("ESTUDIA_PASSWORD", None)


def main():
    import test_estadistica
    for nombre in sorted(n for n in dir(test_estadistica) if n.startswith("test_")):
        getattr(test_estadistica, nombre)()
    print("formulas ok")
    sys.path.insert(0, str(ROOT / "tests"))
    from construir_notebooks import main as construir
    construir()
    practica = (ROOT / "notebooks" / "EstudIA_Clase08_PRACTICA.ipynb").read_text(encoding="utf-8")
    profesor = (ROOT / "notebooks" / "EstudIA_Clase08_PROFESOR.ipynb").read_text(encoding="utf-8")
    exigir("verify-full" in practica and "getpass" in practica, "conexion")
    exigir("1351,37" not in practica, "el cuaderno del estudiante trae la lectura cerrada")
    exigir("1351,37" in profesor, "falta la lectura docente")
    exigir("password=" not in practica.lower().replace("password=clave", "").replace("password=fila", ""), "clave")
    datos = cargar_almacen()
    estadisticas_almacen(datos)
    sys.path.insert(0, str(ROOT / "scripts"))
    from generar_graficos import todos
    graficos = todos(datos, "Almacén educativo")
    print("png", len(graficos))
    notebooks("respaldo")
    notebooks("postgres")
    print("validacion ok")


if __name__ == "__main__":
    main()
