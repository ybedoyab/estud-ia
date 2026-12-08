"""Genera los gráficos de la clase 08. Los ilustrativos no salen del almacén."""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lib.estadistica import (  # noqa: E402
    ESCENARIO_PEQUENO,
    ESCENARIO_RELEVANTE,
    TABLA_PIZARRA,
    chi_cuadrado,
    correr_escenario,
    frecuencias_esperadas_manual,
    patrones_correlacion,
    simular_clt,
    simular_cobertura,
)

SALIDA = ROOT / "assets"
sns.set_theme(style="whitegrid", context="talk")
plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "font.size": 12,
    "axes.titlesize": 15,
    "axes.titleweight": "semibold",
})


def guardar(fig, nombre):
    SALIDA.mkdir(exist_ok=True)
    fig.savefig(SALIDA / f"{nombre}.png", dpi=160, bbox_inches="tight")
    fig.savefig(SALIDA / f"{nombre}.svg", bbox_inches="tight")
    plt.close(fig)


def igual_media():
    rng = np.random.default_rng(1)
    fig, ax = plt.subplots(figsize=(10, 6))
    sns.kdeplot(rng.normal(50, 4, 2000), ax=ax, label="Poca dispersión", fill=True)
    sns.kdeplot(rng.normal(50, 16, 2000), ax=ax, label="Mucha dispersión", fill=True)
    ax.axvline(50, color="black", ls="--", label="Misma media, 50")
    ax.set_title("Ilustrativo. Dos grupos con la misma media")
    ax.set_xlabel("Valor")
    ax.set_ylabel("Densidad")
    ax.legend()
    guardar(fig, "01-igual-media-distinta-dispersion")


def media_mediana():
    rng = np.random.default_rng(2)
    base = rng.normal(50, 8, 40)
    extremo = np.append(base, 500)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.boxplot([base, extremo], tick_labels=["Sin extremo", "Con un 500"], showmeans=True)
    ax.set_title("Ilustrativo. Un extremo mueve la media más que la mediana")
    ax.set_ylabel("Valor")
    guardar(fig, "02-media-mediana-atipico")


def anatomia_boxplot():
    datos = np.array([2, 4, 5, 6, 7, 8, 9, 11, 12, 18])
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.boxplot(datos, vert=False, widths=0.4)
    q1, mediana, q3 = np.percentile(datos, [25, 50, 75])
    for valor, texto in [(q1, "Q1"), (mediana, "Mediana"), (q3, "Q3")]:
        ax.annotate(texto, (valor, 1.22), ha="center")
    ax.set_yticks([])
    ax.set_title("Ilustrativo. Anatomía de un boxplot")
    ax.set_xlabel("Valor")
    guardar(fig, "03-anatomia-boxplot")


def histograma_asimétrico():
    rng = np.random.default_rng(3)
    datos = rng.lognormal(mean=6, sigma=0.7, size=4000)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(datos, bins=40, color="#4C78A8", edgecolor="white")
    ax.axvline(np.mean(datos), color="#E45756", ls="--", label=f"Media {np.mean(datos):.0f}")
    ax.axvline(np.median(datos), color="#54A24B", ls="-", label=f"Mediana {np.median(datos):.0f}")
    ax.set_title("Ilustrativo. Distribución asimétrica a la derecha")
    ax.set_xlabel("Importe simulado")
    ax.set_ylabel("Frecuencia")
    ax.legend()
    guardar(fig, "04-histograma-asimetrico")


def muestreo():
    fig, ejes = plt.subplots(1, 3, figsize=(12, 4.5), sharey=True)
    for ax, n in zip(ejes, [5, 30, 100]):
        medias = simular_clt(n, repeticiones=800, semilla=4)["medias"]
        ax.hist(medias, bins=25, color="#4C78A8", edgecolor="white")
        ax.set_title(f"n = {n}")
        ax.set_xlabel("Media muestral")
    ejes[0].set_ylabel("Frecuencia")
    fig.suptitle("Ilustrativo. Medias de una población exponencial", y=1.03)
    guardar(fig, "05-distribuciones-muestrales")


def cobertura():
    resultado = simular_cobertura(50, 12, 30, 0.95, repeticiones=80, semilla=5)
    fig, ax = plt.subplots(figsize=(10, 6))
    for i, (inf, sup, cubre) in enumerate(zip(resultado["inferior"], resultado["superior"], resultado["cubre"])):
        ax.plot([inf, sup], [i, i], color="#54A24B" if cubre else "#E45756", lw=1.4)
    ax.axvline(50, color="black", ls="--", label="Media conocida, 50")
    ax.set_yticks([])
    ax.set_title("Ilustrativo. Intervalos del 95 %. En rojo, los que no cubren")
    ax.set_xlabel("Intervalo")
    ax.legend()
    guardar(fig, "06-cobertura-intervalos")


def intervalos_ancho():
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot([46, 54], [2, 2], lw=6, color="#4C78A8", label="n grande, intervalo estrecho")
    ax.plot([38, 62], [1, 1], lw=6, color="#F58518", label="n pequeño, intervalo amplio")
    ax.plot(50, 2, "o", color="black")
    ax.plot(50, 1, "o", color="black")
    ax.set_yticks([1, 2])
    ax.set_yticklabels(["n = 15", "n = 200"])
    ax.set_title("Ilustrativo. Misma media estimada, distinta precisión")
    ax.set_xlabel("Intervalo para la media")
    ax.legend()
    guardar(fig, "07-intervalos-estrechos-y-amplios")


def hipotesis():
    x = np.linspace(-4, 4, 400)
    densidad = stats_norm(x)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(x, densidad, color="#4C78A8")
    ax.fill_between(x, densidad, where=(x <= -1.96) | (x >= 1.96), color="#E45756", alpha=0.45, label="Región de rechazo, alfa 5 %")
    ax.axvline(2.4, color="#F58518", lw=2, label="Estadístico observado, 2,4")
    ax.set_title("Ilustrativo. Distribución bajo H0 y cola bilateral")
    ax.set_xlabel("Estadístico estandarizado")
    ax.set_ylabel("Densidad")
    ax.legend()
    guardar(fig, "08-h0-regiones-rechazo")


def stats_norm(x):
    from scipy.stats import norm
    return norm.pdf(x)


def ab_y_relevancia():
    relevante = correr_escenario(ESCENARIO_RELEVANTE)
    pequeno = correr_escenario(ESCENARIO_PEQUENO)
    fig, ax = plt.subplots(figsize=(10, 6))
    for i, (nombre, res) in enumerate([("Efecto de 16, n = 400", relevante), ("Efecto de 3, n = 2500", pequeno)]):
        ax.plot([res["inferior"], res["superior"]], [i, i], lw=6, color="#4C78A8")
        ax.plot(res["efecto_promocion_menos_control"], i, "o", color="black")
    ax.axvline(0, color="#E45756", ls="--", label="Cero, sin diferencia")
    ax.axvline(8, color="#54A24B", ls=":", label="Umbral de negocio, 8")
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["Diseñado en +16", "Diseñado en +3"])
    ax.set_title("Simulado. Significancia y umbral de 8 por cliente")
    ax.set_xlabel("Efecto estimado de la promoción")
    ax.legend()
    guardar(fig, "09-significancia-y-relevancia")


def correlaciones():
    patrones = patrones_correlacion()
    fig, ejes = plt.subplots(2, 3, figsize=(12, 8))
    claves = ["positiva", "negativa", "sin_patron", "monotona", "forma_u", "atipico"]
    titulos = ["Positiva", "Negativa", "Sin patrón lineal", "Monótona", "Forma de U", "Un extremo"]
    for ax, clave, titulo in zip(ejes.ravel(), claves, titulos):
        x, y = patrones[clave]
        ax.scatter(x, y, s=16, alpha=0.75, color="#4C78A8")
        ax.set_title(titulo)
    fig.suptitle("Ilustrativo. Mire el gráfico antes del coeficiente", y=1.02)
    guardar(fig, "10-patrones-correlacion")
    x, y, grupo = patrones["confusion"]
    fig, ax = plt.subplots(figsize=(10, 6))
    for valor, color, nombre in [(0, "#4C78A8", "Grupo 0"), (1, "#E45756", "Grupo 1")]:
        ax.scatter(x[grupo == valor], y[grupo == valor], s=28, color=color, label=nombre)
    ax.set_title("Ilustrativo. La asociación aparece por una tercera variable")
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.legend()
    guardar(fig, "11-variable-de-confusion")


def contingencia():
    esperado = frecuencias_esperadas_manual(TABLA_PIZARRA)
    resultado = chi_cuadrado(TABLA_PIZARRA)
    fig, ejes = plt.subplots(1, 2, figsize=(11, 4.5))
    sns.heatmap(TABLA_PIZARRA, annot=True, fmt=".0f", cmap="Blues", cbar=False, ax=ejes[0],
                xticklabels=["Tienda", "Online"], yticklabels=["Estándar", "Premium"])
    ejes[0].set_title("Observados, ejemplo de pizarra")
    sns.heatmap(esperado, annot=True, fmt=".0f", cmap="Oranges", cbar=False, ax=ejes[1],
                xticklabels=["Tienda", "Online"], yticklabels=["Estándar", "Premium"])
    ejes[1].set_title("Esperados si fueran independientes")
    guardar(fig, "12-tabla-observados-esperados")
    residuos = TABLA_PIZARRA - esperado
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.heatmap(residuos, annot=True, fmt=".1f", center=0, cmap="RdBu_r", ax=ax,
                xticklabels=["Tienda", "Online"], yticklabels=["Estándar", "Premium"])
    ax.set_title(f"Ilustrativo. Observado menos esperado. V de Cramér {resultado['v_cramer']:.2f}")
    guardar(fig, "13-residuos-chi-cuadrado")


def misiones(datos: pd.DataFrame, procedencia: str):
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(datos["importe_neto"], bins=40, color="#4C78A8", edgecolor="white")
    ax.axvline(datos["importe_neto"].mean(), color="#E45756", ls="--", label="Media")
    ax.axvline(datos["importe_neto"].median(), color="#54A24B", label="Mediana")
    ax.set_title(f"{procedencia}. Importe neto por transacción")
    ax.set_xlabel("Importe neto")
    ax.set_ylabel("Transacciones")
    ax.legend()
    guardar(fig, "14-mision1-histograma")
    resumen = datos.groupby("descuento_pct", as_index=False).agg(
        media_neto=("importe_neto", "mean"), media_cantidad=("cantidad", "mean")
    )
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(resumen["descuento_pct"] * 100, resumen["media_neto"], marker="o", label="Importe neto medio")
    ax.set_title(f"{procedencia}. Neto medio según el descuento")
    ax.set_xlabel("Descuento, %")
    ax.set_ylabel("Importe neto medio")
    ax.legend()
    guardar(fig, "15-mision3-descuento-neto")
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(resumen["descuento_pct"] * 100, resumen["media_cantidad"], marker="o", color="#F58518")
    ax.set_title(f"{procedencia}. Cantidad media según el descuento")
    ax.set_xlabel("Descuento, %")
    ax.set_ylabel("Unidades medias")
    guardar(fig, "16-mision3-descuento-cantidad")


def todos(datos=None, procedencia="Respaldo sintético, no es el almacén"):
    igual_media()
    media_mediana()
    anatomia_boxplot()
    histograma_asimétrico()
    muestreo()
    cobertura()
    intervalos_ancho()
    hipotesis()
    ab_y_relevancia()
    correlaciones()
    contingencia()
    if datos is None:
        from lib.estadistica import generar_respaldo
        datos = generar_respaldo()
    misiones(datos, procedencia)
    return sorted(p.name for p in SALIDA.glob("*.png"))


def main():
    print("graficos", len(todos()))


if __name__ == "__main__":
    main()
