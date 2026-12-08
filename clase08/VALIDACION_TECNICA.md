# Validación técnica. Clase 08

Fecha: 8 de diciembre de 2026. Ejecución local con el entorno `clase08/.venv`. Google Colab no se abrió.

## Qué se ejecutó

| Prueba | Resultado |
|---|---|
| `tests/test_estadistica.py` | 11 pruebas, todas en verde. Welch coincide con `ttest_ind(equal_var=False)`. El intervalo bilateral excluye el cero cuando el valor p queda bajo 0,05. La pizarra da 16,667 a mano |
| Lectura PostgreSQL, TLS verify-full, solo SELECT | 50 000 filas. Media 1351,37. Mediana 1007,83. Pearson descuento-neto −0,0657. Spearman −0,0501 |
| Gráficos | 16 PNG y 16 SVG en `assets/`. Los de misión salen del almacén. El resto está marcado como ilustrativo o simulado |
| `EstudIA_Clase08_PROFESOR.ipynb` | 33 celdas, 0 errores, modo respaldo y modo PostgreSQL |
| `EstudIA_Clase08_PRACTICA.ipynb` | 33 celdas, 0 errores, los dos modos. No trae la lectura cerrada de 1351,37 |

Los cuadernos se corrieron con `nbclient` y el kernel `clase08`. Las salidas no se guardaron dentro del ipynb. La contraseña no se imprime ni queda en los archivos.

## Qué queda fuera

No se abrió Google Colab ni DBeaver. Los controles de `ipywidgets` están en un `try`: si el navegador no los dibuja, las funciones `demostrar_clt`, `demostrar_cobertura` y `demostrar_significancia` ya se ejecutaron con parámetros fijos. El corte en cero de la normal del experimento mueve un poco la media realizada respecto de la media diseñada: 15,74 frente a 16, y 2,88 frente a 3. Esa diferencia es del generador, no un ajuste de semilla.
