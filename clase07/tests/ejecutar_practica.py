"""Ejecuta el notebook del estudiante sin guardar salidas ni imprimir la clave."""
import csv
import os
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
REPO = ROOT.parent
fila = next(csv.DictReader((REPO / "clase02" / "student_credentials.csv").open(encoding="utf-8")))
os.environ["ESTUDIA_USUARIO"] = fila["usuario"]
os.environ["ESTUDIA_PASSWORD"] = fila["password"]
os.environ["ESTUDIA_MODO"] = "postgres"
nb = nbformat.read(ROOT / "notebooks" / "EstudIA_Clase07_PRACTICA.ipynb", as_version=4)
NotebookClient(nb, timeout=180, kernel_name="python3", resources={"metadata": {"path": str(ROOT)}}).execute()
errores = []
for i, celda in enumerate(nb.cells):
    if celda.cell_type != "code":
        continue
    for salida in celda.get("outputs", []):
        if salida.get("output_type") == "error":
            errores.append((i, salida.get("ename"), salida.get("evalue")))
print("celdas", len(nb.cells), "errores", errores)
print("ejercicio omitido", any("COMPLETA" in "".join(s.get("text", [])) for c in nb.cells for s in c.get("outputs", [])))
del os.environ["ESTUDIA_PASSWORD"]
