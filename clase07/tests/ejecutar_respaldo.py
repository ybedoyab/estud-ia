"""Ejecuta el notebook docente en DuckDB. No valida las cifras del almacén."""
import os
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
os.environ["ESTUDIA_MODO"] = "respaldo"
os.environ.pop("ESTUDIA_PASSWORD", None)
nb = nbformat.read(ROOT / "notebooks" / "EstudIA_Clase07_PROFESOR.ipynb", as_version=4)
NotebookClient(nb, timeout=180, kernel_name="python3", resources={"metadata": {"path": str(ROOT)}}).execute()
errores = []
for i, celda in enumerate(nb.cells):
    if celda.cell_type != "code":
        continue
    for salida in celda.get("outputs", []):
        if salida.get("output_type") == "error":
            errores.append((i, salida.get("ename"), str(salida.get("evalue"))[:240]))
print("errores", errores)
