"""Construye los dos notebooks de la clase 08. No contiene contraseñas."""
from pathlib import Path
import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
LIB = (ROOT / "lib" / "estadistica.py").read_text(encoding="utf-8")

CONEXION = r'''
import os
from pathlib import Path
import pandas as pd

HOST = "34.39.202.205"
PORT = 6432
DBNAME = "retail_dwh"
CA_URL = "https://34.95.210.33.sslip.io/certs/estudia-lab-ca.crt"

def _certificado():
    destino = Path("/tmp/estudia-lab-ca.crt")
    if os.name == "nt":
        destino = Path(os.environ.get("TEMP", ".")) / "estudia-lab-ca.crt"
    if not destino.exists() or destino.stat().st_size < 100:
        import requests
        destino.write_bytes(requests.get(CA_URL, timeout=30).content)
    return str(destino)

def cargar_datos():
    """Devuelve el DataFrame de trabajo y la procedencia. No imprime la clave."""
    if os.environ.get("ESTUDIA_MODO", "postgres") == "respaldo":
        print("PROCEDENCIA: respaldo sintético de 4000 ventas. No es PostgreSQL.")
        return generar_respaldo(), "respaldo"
    import psycopg
    usuario = os.environ.get("ESTUDIA_USUARIO")
    clave = os.environ.get("ESTUDIA_PASSWORD")
    if not usuario or not clave:
        import getpass
        usuario = input("Usuario PostgreSQL: ").strip()
        clave = getpass.getpass("Contraseña: ")
    consulta = """
        SELECT v.id_transaccion, v.id_cliente, v.id_producto, v.id_tienda,
               v.cantidad, v.descuento_pct, v.importe_bruto, v.importe_neto,
               v.margen, v.canal, v.metodo_pago,
               p.categoria, t.region, t.tipo, c.segmento
        FROM curso.ventas v
        JOIN curso.productos p ON p.id_producto = v.id_producto
        JOIN curso.tiendas t ON t.id_tienda = v.id_tienda
        JOIN curso.clientes c ON c.id_cliente = v.id_cliente
    """
    with psycopg.connect(
        host=HOST, port=PORT, dbname=DBNAME, user=usuario, password=clave,
        sslmode="verify-full", sslrootcert=_certificado(),
        connect_timeout=20, prepare_threshold=None, autocommit=True,
    ) as conn:
        cur = conn.execute(consulta)
        datos = pd.DataFrame(cur.fetchall(), columns=[c.name for c in cur.description])
    for columna in ["cantidad", "descuento_pct", "importe_bruto", "importe_neto", "margen"]:
        datos[columna] = pd.to_numeric(datos[columna])
    print("PROCEDENCIA: PostgreSQL retail_dwh, solo lectura.")
    print("Es el almacén educativo, no una empresa real. Filas:", len(datos))
    return datos, "postgres"

datos, PROCEDENCIA = cargar_datos()
datos[["importe_neto", "margen", "descuento_pct", "cantidad"]].describe().round(2)
'''

DEMOS = r'''
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_theme(style="whitegrid")

def mostrar(fig):
    fig.tight_layout()
    plt.show()
    plt.close(fig)

rng = np.random.default_rng(1)
fig, ax = plt.subplots(figsize=(8, 4))
sns.kdeplot(rng.normal(50, 4, 2000), ax=ax, fill=True, label="Poca dispersión")
sns.kdeplot(rng.normal(50, 16, 2000), ax=ax, fill=True, label="Mucha dispersión")
ax.axvline(50, color="black", ls="--")
ax.set_title("Misma media, distinta dispersión. Ejemplo sintético")
ax.legend()
mostrar(fig)

extremo = efecto_atipico()
print("Media sin extremo", round(extremo["sin_extremo"]["media"], 2),
      "con extremo", round(extremo["con_extremo"]["media"], 2))
print("Mediana sin extremo", round(extremo["sin_extremo"]["mediana"], 2),
      "con extremo", round(extremo["con_extremo"]["mediana"], 2))
print("Pearson sin extremo", round(extremo["pearson_sin"], 3),
      "con extremo", round(extremo["pearson_con"], 3))
'''

SIMULACIONES = r'''
def demostrar_clt(n=30):
    resultado = simular_clt(int(n), repeticiones=600)
    fig, ejes = plt.subplots(1, 2, figsize=(10, 4))
    ejes[0].hist(resultado["poblacion"], bins=30, color="#4C78A8")
    ejes[0].set_title("Población exponencial, no normal")
    ejes[1].hist(resultado["medias"], bins=30, color="#54A24B")
    ejes[1].set_title(f"Distribución de medias, n = {int(n)}")
    mostrar(fig)
    return resultado["medias"].mean()

def demostrar_cobertura(n=30, confianza=0.95):
    resultado = simular_cobertura(50, 12, int(n), float(confianza), repeticiones=200)
    print(f"Cobertura observada: {resultado['cobertura']:.1%} con confianza nominal {confianza:.0%}.")
    print("No tiene que salir exactamente el porcentaje nominal: son 200 intervalos.")
    return resultado["cobertura"]

def demostrar_significancia(n=40, efecto=1.5, sigma=8.0):
    """El efecto poblacional no cambia. Solo cambia el tamaño de muestra."""
    resultado = experimento_ab(int(n), 20, 20 + efecto, sigma, semilla=20261214, umbral=5)
    print("Efecto diseñado", efecto, "efecto estimado", round(resultado["efecto_promocion_menos_control"], 2),
          "p", round(resultado["p_valor"], 4), "umbral", 5)
    return resultado["p_valor"]

print("Predicción: al subir n, la campana de medias se estrecha. La población sigue siendo asimétrica.")
demostrar_clt(5)
demostrar_clt(80)
print("Predicción: cerca del 95 % de los intervalos debería cubrir la media 50.")
demostrar_cobertura(30, 0.95)
print("Predicción: el mismo efecto pequeño se vuelve 'significativo' si n crece, sin volverse más importante.")
demostrar_significancia(40)
demostrar_significancia(800)

try:
    import ipywidgets as widgets
    widgets.interact(demostrar_clt, n=widgets.IntSlider(value=30, min=5, max=150, step=5))
    widgets.interact(demostrar_cobertura, n=widgets.IntSlider(value=30, min=10, max=120, step=10),
                     confianza=widgets.FloatSlider(value=0.95, min=0.8, max=0.99, step=0.01))
    widgets.interact(demostrar_significancia, n=widgets.IntSlider(value=40, min=20, max=1000, step=20),
                     efecto=widgets.fixed(1.5), sigma=widgets.fixed(8.0))
except Exception:
    print("Sin controles. Vuelve a llamar demostrar_clt(n), demostrar_cobertura(n, confianza) o demostrar_significancia(n).")
'''

CORRELACION = r'''
patrones = patrones_correlacion()
fig, ejes = plt.subplots(2, 3, figsize=(11, 7))
nombres = [
    ("positiva", "Positiva"), ("negativa", "Negativa"), ("sin_patron", "Sin patrón"),
    ("monotona", "Monótona"), ("forma_u", "Forma de U"), ("atipico", "Un extremo"),
]
for ax, (clave, titulo) in zip(ejes.ravel(), nombres):
    x, y = patrones[clave]
    coef = asociacion(x, y)
    ax.scatter(x, y, s=12, alpha=0.8)
    ax.set_title(f"{titulo}\nr={coef['pearson']:.2f}  rho={coef['spearman']:.2f}")
mostrar(fig)
x, y, grupo = patrones["confusion"]
fig, ax = plt.subplots(figsize=(7, 4))
for valor, color in [(0, "#4C78A8"), (1, "#E45756")]:
    ax.scatter(x[grupo == valor], y[grupo == valor], s=20, c=color, label=f"Grupo {valor}")
ax.set_title(f"Confusión. Pearson global {asociacion(x, y)['pearson']:.2f}")
ax.legend()
mostrar(fig)
print("Dentro de cada grupo la relación es ruido. El coeficiente global mezcla los dos grupos.")
'''

MISION_1 = r'''
ticket = resumen_numerico(datos["importe_neto"])
print("Unidad: una transacción del conjunto cargado. No es una muestra aleatoria de otra población.")
for clave in ["n", "media", "mediana", "desviacion_muestral", "q1", "q3", "iqr", "n_sobre_tukey", "n_bajo_tukey"]:
    print(f"{clave}: {ticket[clave]:.2f}" if isinstance(ticket[clave], float) else f"{clave}: {ticket[clave]}")
fig, ejes = plt.subplots(1, 2, figsize=(11, 4))
ejes[0].hist(datos["importe_neto"], bins=40, color="#4C78A8", edgecolor="white")
ejes[0].axvline(ticket["media"], color="#E45756", ls="--", label="Media")
ejes[0].axvline(ticket["mediana"], color="#54A24B", label="Mediana")
ejes[0].legend()
ejes[0].set_title("Importe neto por transacción")
sns.boxplot(data=datos, x="categoria", y="importe_neto", ax=ejes[1])
ejes[1].tick_params(axis="x", rotation=30)
ejes[1].set_title("Misma escala, categorías distintas")
mostrar(fig)
gasto = datos.groupby(["segmento", "id_cliente"], as_index=False)["importe_neto"].sum()
print("Gasto total por cliente, una fila por cliente:")
print(gasto.groupby("segmento")["importe_neto"].agg(["count", "mean", "median"]).round(2))
print("Afirmación para cuestionar: el ticket típico es la media, y Premium gasta claramente más.")
'''

MISION_2 = r'''
print("Diseño declarado antes de mirar el resultado.")
print(ESCENARIO_RELEVANTE)
print(ESCENARIO_PEQUENO)
print("Población: clientes ficticios e independientes. Asignación aleatoria. Métrica: gasto de la semana, en cero si no compra.")
print("H0: la media de gasto es igual. H1: es distinta. Alfa = 0.05, bilateral. Umbral de negocio = 8 por cliente.")
relevante = correr_escenario(ESCENARIO_RELEVANTE)
pequeno = correr_escenario(ESCENARIO_PEQUENO)
for nombre, resultado in [("Relevante, efecto diseñado 16", relevante), ("Pequeño, efecto diseñado 3", pequeno)]:
    print("---", nombre)
    print("efecto estimado", round(resultado["efecto_promocion_menos_control"], 2))
    print("IC 95 %", round(resultado["inferior"], 2), round(resultado["superior"], 2))
    print("p", f"{resultado['p_valor']:.4f}", "supera umbral", resultado["supera_umbral"])
fig, ax = plt.subplots(figsize=(8, 3.5))
for i, resultado in enumerate([relevante, pequeno]):
    ax.plot([resultado["inferior"], resultado["superior"]], [i, i], lw=5)
    ax.plot(resultado["efecto_promocion_menos_control"], i, "o", color="black")
ax.axvline(0, color="#E45756", ls="--", label="Cero")
ax.axvline(8, color="#54A24B", ls=":", label="Umbral 8")
ax.set_yticks([0, 1])
ax.set_yticklabels(["Efecto 16, n=400", "Efecto 3, n=2500"])
ax.legend()
ax.set_title("Experimentos simulados, no son el almacén")
mostrar(fig)
'''

MISION_3 = r'''
print("Predicción ya escrita arriba. Ahora los coeficientes del conjunto cargado.")
pares = {
    "descuento e importe neto": ("descuento_pct", "importe_neto"),
    "descuento y margen": ("descuento_pct", "margen"),
    "descuento y cantidad": ("descuento_pct", "cantidad"),
    "descuento e importe bruto": ("descuento_pct", "importe_bruto"),
    "neto y margen": ("importe_neto", "margen"),
}
for nombre, (x, y) in pares.items():
    coef = asociacion(datos[x], datos[y])
    print(f"{nombre}: Pearson {coef['pearson']:.3f}, Spearman {coef['spearman']:.3f}, n {coef['n']}")
error = (datos["importe_neto"] - datos["importe_bruto"] * (1 - datos["descuento_pct"])).abs().mean()
print("Error medio de neto = bruto * (1 - descuento):", round(float(error), 4))
resumen = datos.groupby("descuento_pct")[["importe_neto", "cantidad", "margen"]].mean().round(2)
print(resumen)
fig, ejes = plt.subplots(1, 2, figsize=(10, 4))
ejes[0].plot(resumen.index * 100, resumen["importe_neto"], marker="o")
ejes[0].set_title("Neto medio")
ejes[0].set_xlabel("Descuento %")
ejes[1].plot(resumen.index * 100, resumen["cantidad"], marker="o", color="#F58518")
ejes[1].set_title("Cantidad media")
ejes[1].set_xlabel("Descuento %")
mostrar(fig)
print("El neto está definido a partir del bruto y del descuento. Una correlación negativa no demuestra que el descuento haga vender menos.")
'''

MISION_4 = r'''
proporciones = pd.crosstab(datos["canal"], datos["metodo_pago"], normalize="index").round(3)
print("Proporción de métodos de pago dentro de cada canal. Descripción del conjunto completo.")
print(proporciones)
print("No calculamos un valor p sobre estas filas: se repiten clientes y este archivo es el histórico educativo entero.")
print("Ejemplo de pizarra, frecuencias elegidas para hacer la cuenta a mano:")
print("Esperados")
print(np.round(frecuencias_esperadas_manual(TABLA_PIZARRA), 2))
pizarra = chi_cuadrado(TABLA_PIZARRA)
print("chi2", round(pizarra["chi2"], 3), "gl", pizarra["gl"], "V", round(pizarra["v_cramer"], 3),
      "mínimo esperado", pizarra["minimo_esperado"])
encuesta = encuesta_independiente()
print("Encuesta simulada: 480 clientes independientes. Segmento y canal se generaron por separado.")
tabla = pd.crosstab(encuesta["segmento"], encuesta["canal"])
print(tabla)
inferencia = chi_cuadrado(tabla)
print("chi2", round(inferencia["chi2"], 3), "p", round(inferencia["p_valor"], 3),
      "V", round(inferencia["v_cramer"], 3), "mínimo esperado", round(inferencia["minimo_esperado"], 2))
print("No rechazar H0 no demuestra que las variables sean independientes.")
'''

RETO = r'''
casos = solicitudes_comite()
print("Caso 1. Dos grupos independientes. Umbral de negocio: 5.")
caso1 = welch(casos["comparar_medias"]["a"], casos["comparar_medias"]["b"])
print("B menos A", round(-caso1["diferencia_a_menos_b"], 2), "p", round(caso1["p_valor"], 4),
      "IC", round(-caso1["superior"], 2), round(-caso1["inferior"], 2))
print("Caso 2. Mire el gráfico antes del coeficiente.")
fig, ax = plt.subplots(figsize=(5, 4))
ax.scatter(casos["relacion_u"]["x"], casos["relacion_u"]["y"], s=16)
mostrar(fig)
caso2 = asociacion(casos["relacion_u"]["x"], casos["relacion_u"]["y"])
print("Pearson", round(caso2["pearson"], 3), "Spearman", round(caso2["spearman"], 3))
print("Caso 3. Tabla 2x2 simulada.")
caso3 = chi_cuadrado(casos["contingencia"])
print(casos["contingencia"])
print("p", round(caso3["p_valor"], 4), "V", round(caso3["v_cramer"], 3), "mínimo esperado", round(caso3["minimo_esperado"], 2))
print("Caso 4. Intervalo para la media de una muestra simulada. Mínimo aceptable: 40.")
caso4 = intervalo_media(casos["intervalo"]["muestra"])
print("media", round(caso4["media"], 2), "IC", round(caso4["inferior"], 2), round(caso4["superior"], 2))
'''


def md(texto):
    return nbf.v4.new_markdown_cell(texto)


def code(texto):
    return nbf.v4.new_code_cell(texto)


def conclusion(docente, titulo, respuesta):
    if docente:
        return md(f"### {titulo}\n\n{respuesta}")
    return md(
        f"### {titulo}\n\n"
        "Escribe aquí tu lectura antes de seguir. Esta celda no se ejecuta y no detiene el notebook.\n\n"
        "- Qué viste:\n- Qué decidirías:\n- Qué no puedes afirmar:\n"
    )


def armar(docente):
    nb = nbf.v4.new_notebook()
    nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
    rol = "Guía del docente, con la lectura ya desarrollada." if docente else "Cuaderno del analista. Las conclusiones se escriben en Markdown."
    celdas = [
        md(
            "# Estud-IA clase 08. Estadística para decidir en RetailCo\n\n"
            f"{rol}\n\n"
            "Jueves 10 de diciembre de 2026, 18:00 a 21:00. Eres analista del comité de RetailCo, "
            "un escenario educativo. El almacén de PostgreSQL no es una empresa real.\n\n"
            "Hoy la pregunta manda. El código de apoyo ya está escrito. Tu trabajo es predecir, "
            "leer el gráfico, elegir el método y sostener una decisión.\n\n"
            "Objetivos: comparar medias con la prueba t de Welch, leer correlaciones de Pearson y Spearman, "
            "y construir un intervalo de confianza sin convertir un valor p en una verdad de negocio."
        ),
        md(
            "## Cómo se usa\n\n"
            "Ejecuta las celdas en orden. `ESTUDIA_MODO=respaldo` trabaja sin contraseña, con 4 000 ventas sintéticas. "
            "Esas cifras no son las del almacén. En Colab, deja el modo en `postgres` y escribe la clave cuando la pida. "
            "No aparece en pantalla.\n\n"
            "Una transacción no es un cliente independiente. No haremos una prueba t sobre las 50 000 filas "
            "para hablar de incertidumbre muestral: ese archivo, cuando viene de PostgreSQL, es el histórico completo del curso."
        ),
        code("import sys\n!{sys.executable} -m pip install -q 'psycopg[binary]==3.2.13' pandas numpy scipy matplotlib seaborn ipywidgets requests"),
        code("%matplotlib inline\nimport numpy as np\nfrom scipy import stats\nimport pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns"),
        code(LIB),
        code(CONEXION),
        md(
            "## Repaso, en diez minutos\n\n"
            "La media suma y reparte. La mediana parte la lista por la mitad. En un ticket asimétrico, la media "
            "se va hacia las compras grandes y la mediana describe mejor la compra habitual. "
            "La desviación estándar mide dispersión de los datos. El error estándar mide incertidumbre de una media muestral. No son lo mismo.\n\n"
            "Un punto fuera del bigote de Tukey es una observación lejana, no un error automático."
        ),
        code(DEMOS),
        md(
            "## Muestreo e intervalos\n\n"
            "El teorema central del límite habla de la distribución de las medias, no convierte el histograma original en una campana. "
            "n = 30 no es una garantía.\n\n"
            "Un intervalo del 95 % se construye con un método que, bajo el modelo y ante repeticiones, cubre el parámetro en el 95 % de las muestras. "
            "Ya calculado, el intervalo cubre o no cubre. No queda una probabilidad del 95 % sobre ese parámetro fijo.\n\n"
            "Predice qué pasa si aumentas n antes de mover el control."
        ),
        code(SIMULACIONES),
        md(
            "## Hipótesis, sin recetas mágicas\n\n"
            "H0 es la afirmación de referencia. El valor p es la probabilidad, si H0 y el modelo fueran ciertos, "
            "de un resultado al menos tan extremo como el observado. No es la probabilidad de que H0 sea verdadera. "
            "No rechazar H0 no la demuestra. Alfa se fija antes, aquí en 0,05 cuando hay prueba.\n\n"
            "Welch compara dos medias sin exigir varianzas iguales. El estadístico es la diferencia de medias "
            "dividida por la raíz de s1²/n1 + s2²/n2. Los grados de libertad salen de esa combinación. "
            "Usamos `ttest_ind(..., equal_var=False)`. Independencia se justifica por el diseño, no por un test de normalidad."
        ),
        code(CORRELACION),
        md(
            "## Pizarra de chi-cuadrado\n\n"
            "La frecuencia esperada de una celda es el total de su fila por el total de su columna, dividido por el total de la tabla. "
            "El estadístico suma (observado − esperado)² / esperado. V de Cramér escala esa distancia entre 0 y 1. "
            "Si alguna esperada queda bajo 5 en una tabla 2×2, el cuaderno muestra también Fisher."
        ),
        md("## Misión 1. ¿La media del ticket nos está engañando?\n\nUnidad: la transacción, para la forma del ticket. El cliente, para el gasto del segmento.\n\nPredicción: ¿la media quedará cerca de la mediana? ¿Premium gastará más que Estándar?"),
        conclusion(docente, "Predicción de la misión 1",
                   "Esperaba una cola derecha: pocas compras grandes jalan la media por encima de la mediana. "
                   "No esperaba una diferencia grande de gasto entre segmentos, porque el generador del curso no está construido como un programa de lealtad."),
        code(MISION_1),
        conclusion(docente, "Decisión de la misión 1",
                   "En PostgreSQL, verificado el 8 de diciembre de 2026, la media del ticket es 1351,37 y la mediana 1007,83. "
                   "La desviación es 1174,69 y el rango intercuartílico 1554,16. Hay 1357 transacciones sobre el bigote superior de Tukey y ninguna por debajo. "
                   "No se borran: son compras grandes, no fallos demostrados.\n\n"
                   "El gasto por cliente es 33963 en Estándar, 33495 en Ocasional y 33697 en Premium. "
                   "La frase «el cliente típico gasta 1351 y Premium gasta más» no se sostiene. "
                   "Para el ingreso total, la media sigue siendo útil porque n por la media recupera la suma. "
                   "Para el ticket habitual, el dashboard debe mostrar la mediana. "
                   "Si la procedencia de esta ejecución es el respaldo, las cifras de este párrafo no aplican: usa las que imprimió la celda."),
        md(
            "## Misión 2. ¿Implementamos la promoción?\n\n"
            "Esto no está en el almacén. Son clientes ficticios, asignados al azar. "
            "El grupo A sigue como siempre. El grupo B recibe la promoción. "
            "La métrica es el gasto de la semana, con cero si la persona no compra. "
            "El costo de activarla es 8 por cliente. Alfa queda en 0,05 antes de ver los números.\n\n"
            "Hay dos escenarios con parámetros escritos en el código: uno diseñado con diferencia 16 y otro con diferencia 3. "
            "No se buscaron semillas para fabricar un valor p."
        ),
        conclusion(docente, "Hipótesis de la misión 2",
                   "H0: el gasto medio de A y de B es el mismo. H1: es distinto. Prueba bilateral. "
                   "Implementar exige evidencia de diferencia y un efecto estimado de al menos 8, porque ese es el costo. "
                   "Un intervalo por encima de cero y por debajo de 8 se detecta y no paga el costo."),
        code(MISION_2),
        conclusion(docente, "Decisión de la misión 2",
                   "Con la semilla 20261210, el escenario de +16 produce un efecto estimado cerca de 16, un intervalo entero por encima de 8 y un valor p muy pequeño. Recomendación: implementar en este escenario ficticio.\n\n"
                   "Con la semilla 20261211, el escenario de +3 también da un valor p bajo y un intervalo que excluye el cero, pero el efecto estimado y el extremo superior del intervalo quedan por debajo de 8. "
                   "Recomendación: no implementar. Detectar una diferencia no alcanza para pagar el costo.\n\n"
                   "Las cifras exactas son las que imprime la celda. Si una ejecución futura cambiara la semilla, la decisión se vuelve a leer; el diseño no se rebusca."),
        md(
            "## Misión 3. ¿Más descuento, mejor resultado?\n\n"
            "`descuento_pct` es una fracción: 0,10 es 10 %. Hay cinco niveles, de 0 a 0,20. "
            "Predice si quien recibe más descuento compra más unidades, o si el importe neto baja solo porque la fórmula lo resta."
        ),
        conclusion(docente, "Predicción de la misión 3",
                   "Si el neto se calcula como bruto por uno menos el descuento, y el bruto no depende del descuento, "
                   "el neto tiene que bajar aunque la gente no cambie su comportamiento. La cantidad puede quedarse quieta."),
        code(MISION_3),
        conclusion(docente, "Decisión de la misión 3",
                   "En PostgreSQL, Pearson entre descuento e importe neto es −0,066 y Spearman va en el mismo sentido. "
                   "Entre descuento y cantidad es 0,005. Entre descuento y bruto es 0,007. Entre neto y margen es 0,956, "
                   "porque el margen está construido con el neto. El error medio de la fórmula neto = bruto × (1 − descuento) es 0,001.\n\n"
                   "La cantidad media se mantiene cerca de 5 unidades en todos los niveles. El neto medio baja de 1408 sin descuento a 1143 con 20 %. "
                   "Eso describe el histórico. No autoriza a decir que el descuento causa menos ventas ni que causa más. "
                   "Falta el contrafactual: los mismos tickets sin ese descuento. El ejemplo sintético de la tercera variable muestra cómo una correlación puede venir de otro lado."),
        md(
            "## Misión 4. ¿Canal y segmento son independientes?\n\n"
            "Primero mira la mezcla de pago dentro de cada canal del almacén, como descripción. "
            "Después haz la cuenta a mano con la tabla de pizarra. "
            "La encuesta de 480 personas es otra fuente: clientes independientes simulados, con segmento y canal generados por separado."
        ),
        conclusion(docente, "Hipótesis de la misión 4",
                   "En la encuesta, H0 dice que segmento y canal son independientes. H1 dice que no. "
                   "La generación usa probabilidades separadas, así que H0 es cierta por construcción. "
                   "Aun así, una muestra puede rechazarla por azar, y no rechazarla no la demuestra."),
        code(MISION_4),
        conclusion(docente, "Decisión de la misión 4",
                   "En el almacén, la tarjeta ronda el 55 % en App, Online y Tienda. Las demás formas de pago tampoco se separan más de un punto porcentual. "
                   "No hay una mezcla que justifique una política distinta por canal. Un valor p sobre las 50 000 transacciones sobra: no son observaciones independientes y el histórico ya está completo.\n\n"
                   "En la pizarra, los esperados son 30, 30, 20 y 20. Chi-cuadrado queda en 16,667, con 1 grado de libertad y V de Cramér 0,41. "
                   "Ese ejemplo sí muestra una asociación, y es un ejemplo inventado para la cuenta.\n\n"
                   "En la encuesta simulada, el mínimo esperado debe revisarse en la salida. Si el valor p es alto, la decisión es no afirmar dependencia. "
                   "No se redacta «quedó demostrado que son independientes»."),
        md(
            "## Comité, 15 minutos\n\n"
            "Equipos de dos o tres. Elijan un caso. En la sustentación caben la pregunta, el método, un número, "
            "la incertidumbre, la limitación y la recomendación. La rúbrica está en `docs/RUBRICA_RETO.md`.\n\n"
            "1. ¿El grupo B supera al A por al menos 5?\n"
            "2. ¿El gráfico en U se resume con Pearson?\n"
            "3. ¿Las dos categorías de la tabla son independientes?\n"
            "4. ¿La media de la muestra queda, con su intervalo, por encima de 40?"
        ),
        code(RETO),
        conclusion(docente, "Orientación de evaluación",
                   "Caso 1: Welch, porque son dos grupos independientes y la pregunta es de medias. "
                   "La recomendación exige mirar el intervalo contra el umbral 5, no solo el valor p.\n\n"
                   "Caso 2: Pearson y Spearman cerca de cero no autorizan a decir que no hay relación. El gráfico es una U. "
                   "Una conclusión que cite solo r = 0 está incompleta.\n\n"
                   "Caso 3: chi-cuadrado si todas las esperadas son al menos 5. Si no, Fisher. V de Cramér dice el tamaño, el valor p no.\n\n"
                   "Caso 4: intervalo t para una media. Si el intervalo entero queda sobre 40, la muestra es compatible con superar el mínimo. "
                   "Si el 40 cae adentro, no se afirma ni se niega con esta precisión.\n\n"
                   "Una respuesta que solo pega el valor p, sin unidad de análisis ni limitación, no pasa de la mitad de la rúbrica."),
        md(
            "## Cierre\n\n"
            "La media describe el reparto del dinero. La mediana describe el ticket habitual. "
            "Un intervalo habla del método, no de una probabilidad posterior. "
            "Welch compara medias cuando el diseño da observaciones independientes. "
            "Pearson no ve una U. Spearman tampoco, si la U no es monótona. "
            "Chi-cuadrado necesita una tabla de unidades independientes y frecuencias esperadas decentes. "
            "Ningún coeficiente de este cuaderno convierte una asociación del histórico en una causa."
        ),
    ]
    nb.cells = celdas
    return nb


def main():
    salida = ROOT / "notebooks"
    salida.mkdir(exist_ok=True)
    nbf.write(armar(False), salida / "EstudIA_Clase08_PRACTICA.ipynb")
    nbf.write(armar(True), salida / "EstudIA_Clase08_PROFESOR.ipynb")
    print("notebooks", len(armar(True).cells))


if __name__ == "__main__":
    main()
