"""Cálculos verificables de la clase 08.

Las fórmulas usan la varianza muestral (divisor n - 1), salvo que el nombre
diga poblacional. No eligen semillas para obtener un valor p.
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy import stats

SEMILLA_CURSO = 20261210


def _serie(valores) -> np.ndarray:
    arreglo = np.asarray(pd.Series(valores).dropna(), dtype=float)
    if arreglo.size == 0:
        raise ValueError("La serie quedó vacía después de quitar nulos.")
    return arreglo


def resumen_numerico(valores) -> dict:
    """Media, mediana, dispersión y cuartiles de una serie."""
    x = _serie(valores)
    media = float(np.mean(x))
    varianza_poblacional = float(np.mean((x - media) ** 2))
    varianza_muestral = float(np.var(x, ddof=1)) if x.size > 1 else np.nan
    desviacion = float(np.sqrt(varianza_muestral)) if x.size > 1 else np.nan
    q1, mediana, q3 = np.percentile(x, [25, 50, 75])
    iqr = float(q3 - q1)
    redondeado = np.round(x, 2)
    valores_unicos, cuentas = np.unique(redondeado, return_counts=True)
    moda = float(valores_unicos[np.argmax(cuentas)])
    repeticiones = int(cuentas.max())
    return {
        "n": int(x.size),
        "media": media,
        "mediana": float(mediana),
        "moda_redondeada": moda,
        "repeticiones_moda": repeticiones,
        "varianza_poblacional": varianza_poblacional,
        "varianza_muestral": varianza_muestral,
        "desviacion_muestral": desviacion,
        "error_estandar": float(desviacion / np.sqrt(x.size)) if x.size > 1 else np.nan,
        "q1": float(q1),
        "q3": float(q3),
        "iqr": iqr,
        "bigote_inferior": float(q1 - 1.5 * iqr),
        "bigote_superior": float(q3 + 1.5 * iqr),
        "n_sobre_tukey": int(np.sum(x > q3 + 1.5 * iqr)),
        "n_bajo_tukey": int(np.sum(x < q1 - 1.5 * iqr)),
        "minimo": float(np.min(x)),
        "maximo": float(np.max(x)),
    }


def intervalo_media(valores, confianza: float = 0.95) -> dict:
    """Intervalo t de Student para una media. Exige desviación muestral positiva."""
    x = _serie(valores)
    n = x.size
    if n < 2:
        raise ValueError("El intervalo t necesita al menos dos observaciones.")
    media = float(np.mean(x))
    desviacion = float(np.std(x, ddof=1))
    if desviacion == 0:
        return {
            "n": int(n),
            "media": media,
            "error_estandar": 0.0,
            "margen": 0.0,
            "inferior": media,
            "superior": media,
            "confianza": confianza,
            "gl": int(n - 1),
            "constante": True,
        }
    error = desviacion / np.sqrt(n)
    critico = float(stats.t.ppf(0.5 + confianza / 2, n - 1))
    margen = critico * error
    return {
        "n": int(n),
        "media": media,
        "error_estandar": float(error),
        "margen": float(margen),
        "inferior": float(media - margen),
        "superior": float(media + margen),
        "confianza": confianza,
        "gl": int(n - 1),
        "constante": False,
    }


def welch(grupo_a, grupo_b, confianza: float = 0.95) -> dict:
    """Prueba t de Welch para dos medias, bilateral, con su intervalo."""
    a = _serie(grupo_a)
    b = _serie(grupo_b)
    if a.size < 2 or b.size < 2:
        raise ValueError("Cada grupo necesita al menos dos observaciones.")
    media_a, media_b = float(np.mean(a)), float(np.mean(b))
    var_a = float(np.var(a, ddof=1))
    var_b = float(np.var(b, ddof=1))
    se2 = var_a / a.size + var_b / b.size
    if se2 == 0:
        raise ValueError("Las dos muestras son constantes: el error estándar es cero.")
    diferencia = media_a - media_b
    error = float(np.sqrt(se2))
    estadistico = diferencia / error
    grados = se2 ** 2 / ((var_a / a.size) ** 2 / (a.size - 1) + (var_b / b.size) ** 2 / (b.size - 1))
    p_valor = float(2 * stats.t.sf(abs(estadistico), grados))
    critico = float(stats.t.ppf(0.5 + confianza / 2, grados))
    scipy_res = stats.ttest_ind(a, b, equal_var=False, alternative="two-sided")
    varianza_comun = ((a.size - 1) * var_a + (b.size - 1) * var_b) / (a.size + b.size - 2)
    d_cohen = diferencia / np.sqrt(varianza_comun) if varianza_comun > 0 else np.nan
    return {
        "n_a": int(a.size),
        "n_b": int(b.size),
        "media_a": media_a,
        "media_b": media_b,
        "diferencia_a_menos_b": float(diferencia),
        "diferencia_relativa": float(diferencia / media_b) if media_b != 0 else np.nan,
        "error_estandar": error,
        "t": float(estadistico),
        "gl": float(grados),
        "p_valor": p_valor,
        "p_scipy": float(scipy_res.pvalue),
        "inferior": float(diferencia - critico * error),
        "superior": float(diferencia + critico * error),
        "confianza": confianza,
        "d_cohen": float(d_cohen),
    }


def asociacion(x, y) -> dict:
    """Pearson y Spearman. Si una variable es constante, el coeficiente no existe."""
    fx = np.asarray(pd.Series(x).astype(float))
    fy = np.asarray(pd.Series(y).astype(float))
    mascara = np.isfinite(fx) & np.isfinite(fy)
    fx, fy = fx[mascara], fy[mascara]
    if fx.size < 3:
        raise ValueError("Hacen falta al menos tres pares completos.")
    if np.unique(fx).size < 2 or np.unique(fy).size < 2:
        return {
            "n": int(fx.size),
            "definido": False,
            "pearson": np.nan,
            "p_pearson": np.nan,
            "spearman": np.nan,
            "p_spearman": np.nan,
        }
    r, p_r = stats.pearsonr(fx, fy)
    rho, p_rho = stats.spearmanr(fx, fy)
    return {
        "n": int(fx.size),
        "definido": True,
        "pearson": float(r),
        "p_pearson": float(p_r),
        "spearman": float(rho),
        "p_spearman": float(p_rho),
    }


def chi_cuadrado(tabla) -> dict:
    """Chi-cuadrado de independencia, sin corrección de Yates, y V de Cramér."""
    observado = np.asarray(tabla, dtype=float)
    if observado.ndim != 2 or observado.shape[0] < 2 or observado.shape[1] < 2:
        raise ValueError("La tabla necesita al menos dos filas y dos columnas.")
    if np.any(observado < 0):
        raise ValueError("Las frecuencias no pueden ser negativas.")
    chi2, p, gl, esperado = stats.chi2_contingency(observado, correction=False)
    n = float(observado.sum())
    limite = min(observado.shape[0] - 1, observado.shape[1] - 1)
    v = float(np.sqrt(chi2 / (n * limite))) if n and limite else np.nan
    minimo = float(esperado.min())
    fisher = None
    if observado.shape == (2, 2) and minimo < 5:
        razon, p_fisher = stats.fisher_exact(observado)
        fisher = {"razon_odds": float(razon), "p_valor": float(p_fisher)}
    return {
        "chi2": float(chi2),
        "p_valor": float(p),
        "gl": int(gl),
        "esperado": esperado,
        "v_cramer": v,
        "minimo_esperado": minimo,
        "supuesto_frecuencias": minimo >= 5,
        "fisher": fisher,
        "n": int(n),
    }


def frecuencias_esperadas_manual(tabla) -> np.ndarray:
    """E_ij = (total de la fila i * total de la columna j) / total general."""
    observado = np.asarray(tabla, dtype=float)
    total = observado.sum()
    if total == 0:
        raise ValueError("La tabla suma cero.")
    return np.outer(observado.sum(axis=1), observado.sum(axis=0)) / total


def simular_cobertura(media, sigma, n, confianza=0.95, repeticiones=200, semilla=SEMILLA_CURSO):
    """Cuántos intervalos t cubren una media conocida. El proceso es normal."""
    rng = np.random.default_rng(semilla)
    muestras = rng.normal(media, sigma, size=(repeticiones, n))
    medias = muestras.mean(axis=1)
    desviaciones = muestras.std(axis=1, ddof=1)
    error = desviaciones / np.sqrt(n)
    critico = stats.t.ppf(0.5 + confianza / 2, n - 1)
    inferior = medias - critico * error
    superior = medias + critico * error
    cubre = (inferior <= media) & (superior >= media)
    return {
        "cobertura": float(np.mean(cubre)),
        "repeticiones": int(repeticiones),
        "n": int(n),
        "confianza": confianza,
        "inferior": inferior,
        "superior": superior,
        "cubre": cubre,
    }


def simular_clt(n, repeticiones=500, semilla=SEMILLA_CURSO):
    """Medias de una población exponencial. La población no es normal."""
    rng = np.random.default_rng(semilla)
    poblacion = rng.exponential(scale=20, size=200_000)
    indices = rng.integers(0, poblacion.size, size=(repeticiones, n))
    medias = poblacion[indices].mean(axis=1)
    return {"poblacion": poblacion[:4000], "medias": medias, "n": int(n)}


def experimento_ab(n, media_a, media_b, sigma, semilla, umbral) -> dict:
    """Gasto por cliente, simulado e independiente. Los valores negativos se cortan en cero."""
    rng = np.random.default_rng(semilla)
    grupo_a = np.clip(rng.normal(media_a, sigma, n), 0, None)
    grupo_b = np.clip(rng.normal(media_b, sigma, n), 0, None)
    base = welch(grupo_a, grupo_b)
    resultado = {
        "media_control": base["media_a"],
        "media_promocion": base["media_b"],
        "efecto_promocion_menos_control": -base["diferencia_a_menos_b"],
        "error_estandar": base["error_estandar"],
        "t": -base["t"],
        "gl": base["gl"],
        "p_valor": base["p_valor"],
        "inferior": -base["superior"],
        "superior": -base["inferior"],
        "d_cohen": -base["d_cohen"],
    }
    resultado.update({
        "semilla": int(semilla),
        "media_poblacional_a": float(media_a),
        "media_poblacional_b": float(media_b),
        "sigma_poblacional": float(sigma),
        "umbral": float(umbral),
        "efecto_disenado": float(media_b - media_a),
        "supera_umbral": bool(resultado["efecto_promocion_menos_control"] >= umbral),
        "intervalo_supera_cero": bool(resultado["inferior"] > 0),
    })
    return resultado


def patrones_correlacion(semilla=SEMILLA_CURSO) -> dict:
    """Siete relaciones sintéticas. No provienen del almacén."""
    rng = np.random.default_rng(semilla)
    n = 120
    x = np.linspace(-3, 3, n)
    ruido = rng.normal(0, 0.6, n)
    positivo_x = rng.normal(0, 1, n)
    positivo_y = 1.4 * positivo_x + rng.normal(0, 0.7, n)
    negativo_x = rng.normal(0, 1, n)
    negativo_y = -1.3 * negativo_x + rng.normal(0, 0.7, n)
    plano_x = rng.normal(0, 1, n)
    plano_y = rng.normal(0, 1, n)
    mono_x = np.linspace(0.2, 6, n)
    mono_y = np.log(mono_x) + rng.normal(0, 0.08, n)
    u_x = x
    u_y = x ** 2 + ruido
    base_x = rng.normal(0, 1, n)
    base_y = 1.2 * base_x + rng.normal(0, 0.5, n)
    atipico_x = np.append(base_x, 8)
    atipico_y = np.append(base_y, -8)
    grupo = rng.integers(0, 2, n)
    conf_x = grupo * 4 + rng.normal(0, 0.6, n)
    conf_y = grupo * 4 + rng.normal(0, 0.6, n)
    return {
        "positiva": (positivo_x, positivo_y),
        "negativa": (negativo_x, negativo_y),
        "sin_patron": (plano_x, plano_y),
        "monotona": (mono_x, mono_y),
        "forma_u": (u_x, u_y),
        "atipico": (atipico_x, atipico_y),
        "confusion": (conf_x, conf_y, grupo),
    }


def efecto_atipico(valor_extremo=500, semilla=SEMILLA_CURSO) -> dict:
    rng = np.random.default_rng(semilla)
    base = rng.normal(50, 8, 40)
    con_extremo = np.append(base, valor_extremo)
    x = np.linspace(0, 10, 40)
    y = 2 * x + rng.normal(0, 2, 40)
    y_extremo = np.append(y, valor_extremo)
    x_extremo = np.append(x, 10)
    return {
        "sin_extremo": resumen_numerico(base),
        "con_extremo": resumen_numerico(con_extremo),
        "pearson_sin": asociacion(x, y)["pearson"],
        "pearson_con": asociacion(x_extremo, y_extremo)["pearson"],
    }


ESCENARIO_RELEVANTE = {
    "nombre": "promocion_relevante",
    "n": 400,
    "media_a": 80.0,
    "media_b": 96.0,
    "sigma": 25.0,
    "semilla": 20261210,
    "umbral": 8.0,
    "costo_por_cliente": 8.0,
}
ESCENARIO_PEQUENO = {
    "nombre": "promocion_detectable_pero_insuficiente",
    "n": 2500,
    "media_a": 80.0,
    "media_b": 83.0,
    "sigma": 25.0,
    "semilla": 20261211,
    "umbral": 8.0,
    "costo_por_cliente": 8.0,
}


def correr_escenario(escenario: dict) -> dict:
    return experimento_ab(
        escenario["n"], escenario["media_a"], escenario["media_b"],
        escenario["sigma"], escenario["semilla"], escenario["umbral"],
    )


def encuesta_independiente(n=480, semilla=20261212) -> pd.DataFrame:
    """Una fila por cliente. Canal y segmento son independientes por construcción."""
    rng = np.random.default_rng(semilla)
    segmento = rng.choice(["Estándar", "Ocasional", "Premium"], size=n, p=[0.55, 0.30, 0.15])
    canal = rng.choice(["Tienda", "Online", "App"], size=n, p=[0.50, 0.35, 0.15])
    return pd.DataFrame({"segmento": segmento, "canal": canal})


TABLA_PIZARRA = np.array([[40, 20], [10, 30]])


def generar_respaldo(semilla=20261208, n=4000) -> pd.DataFrame:
    """Ventas sintéticas con las columnas de la práctica. No es el almacén."""
    rng = np.random.default_rng(semilla)
    categorias = np.array(["Alimentación", "Deportes", "Electrónica", "Hogar", "Ropa"])
    segmentos = np.array(["Estándar", "Ocasional", "Premium"])
    canales = np.array(["Tienda", "Online", "App"])
    pagos = np.array(["Tarjeta", "Bizum", "Efectivo", "PayPal"])
    regiones = np.array(["Andalucía", "Cataluña", "Comunidad de Madrid"])
    tipos = np.array(["Standard", "Express", "Flagship"])
    descuentos = np.array([0.0, 0.05, 0.10, 0.15, 0.20])
    categoria = rng.choice(categorias, n)
    cantidad = rng.integers(1, 9, n)
    precio = rng.uniform(20, 80, n)
    bruto = np.round(cantidad * precio, 2)
    descuento = rng.choice(descuentos, n, p=[0.55, 0.20, 0.12, 0.08, 0.05])
    neto = np.round(bruto * (1 - descuento), 2)
    margen = np.round(neto * rng.uniform(0.35, 0.55, n), 2)
    return pd.DataFrame({
        "id_transaccion": np.arange(1, n + 1),
        "id_cliente": rng.integers(1, 401, n),
        "id_producto": rng.integers(1, 81, n),
        "id_tienda": rng.integers(1, 13, n),
        "cantidad": cantidad,
        "descuento_pct": descuento,
        "importe_bruto": bruto,
        "importe_neto": neto,
        "margen": margen,
        "margen_pct": np.round(100 * margen / neto, 2),
        "metodo_pago": rng.choice(pagos, n),
        "canal": rng.choice(canales, n),
        "categoria": categoria,
        "region": rng.choice(regiones, n),
        "tipo": rng.choice(tipos, n),
        "segmento": rng.choice(segmentos, n, p=[0.55, 0.30, 0.15]),
    })


def solicitudes_comite(semilla=20261213) -> dict:
    """Cuatro casos sintéticos para el reto. El diseño queda declarado aquí."""
    rng = np.random.default_rng(semilla)
    a = rng.normal(100, 15, 80)
    b = rng.normal(112, 18, 80)
    x = np.linspace(-2, 2, 80)
    y = x ** 2 + rng.normal(0, 0.3, 80)
    tabla = rng.multinomial(200, [0.40, 0.10, 0.15, 0.35]).reshape(2, 2)
    muestra = rng.normal(42, 8, 36)
    return {
        "comparar_medias": {"a": a, "b": b, "umbral": 5.0},
        "relacion_u": {"x": x, "y": y},
        "contingencia": tabla,
        "intervalo": {"muestra": muestra, "minimo_aceptable": 40.0},
    }
