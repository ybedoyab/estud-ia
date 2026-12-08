"""Contrasta las fórmulas de la clase 08 con SciPy y con cuentas hechas a mano."""
import sys
from pathlib import Path

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lib.estadistica import (  # noqa: E402
    ESCENARIO_PEQUENO,
    ESCENARIO_RELEVANTE,
    TABLA_PIZARRA,
    asociacion,
    chi_cuadrado,
    correr_escenario,
    efecto_atipico,
    encuesta_independiente,
    frecuencias_esperadas_manual,
    generar_respaldo,
    intervalo_media,
    patrones_correlacion,
    resumen_numerico,
    simular_cobertura,
    solicitudes_comite,
    welch,
)


def test_varianza_y_error_estandar():
    x = np.array([2.0, 4.0, 4.0, 4.0, 5.0, 5.0, 7.0, 9.0])
    resumen = resumen_numerico(x)
    assert resumen["media"] == 5
    assert resumen["mediana"] == 4.5
    assert abs(resumen["varianza_muestral"] - np.var(x, ddof=1)) < 1e-12
    assert abs(resumen["varianza_poblacional"] - np.var(x, ddof=0)) < 1e-12
    assert abs(resumen["error_estandar"] - np.std(x, ddof=1) / np.sqrt(len(x))) < 1e-12


def test_intervalo_t_conocido():
    x = np.array([10, 12, 14, 16, 18], dtype=float)
    obtenido = intervalo_media(x, 0.95)
    esperado = stats.t.interval(0.95, len(x) - 1, loc=x.mean(), scale=stats.sem(x))
    assert abs(obtenido["inferior"] - esperado[0]) < 1e-10
    assert abs(obtenido["superior"] - esperado[1]) < 1e-10


def test_intervalo_constante():
    obtenido = intervalo_media([4, 4, 4, 4])
    assert obtenido["constante"] is True
    assert obtenido["inferior"] == obtenido["superior"] == 4


def test_welch_coincide_con_scipy_y_con_el_intervalo():
    rng = np.random.default_rng(7)
    a = rng.normal(10, 2, 35)
    b = rng.normal(10.4, 3, 28)
    resultado = welch(a, b, 0.95)
    assert abs(resultado["p_valor"] - resultado["p_scipy"]) < 1e-10
    cubre_cero = resultado["inferior"] <= 0 <= resultado["superior"]
    assert cubre_cero == (resultado["p_valor"] >= 0.05)
    lejos_a = rng.normal(0, 1, 40)
    lejos_b = rng.normal(3, 1, 40)
    lejos = welch(lejos_a, lejos_b)
    assert lejos["p_valor"] < 0.05
    assert lejos["superior"] < 0


def test_muestras_pequenas_siguen_siendo_calculables():
    resultado = welch([1, 2, 3], [1, 3, 5])
    assert resultado["n_a"] == 3
    assert resultado["gl"] > 0


def test_pearson_spearman_y_constante():
    x = np.arange(1, 21)
    lineal = asociacion(x, 3 * x + 1)
    assert abs(lineal["pearson"] - 1) < 1e-12
    assert abs(lineal["spearman"] - 1) < 1e-12
    monotona = asociacion(x, np.log(x))
    assert monotona["spearman"] > monotona["pearson"] > 0.9
    forma_u = asociacion(np.linspace(-3, 3, 61), np.linspace(-3, 3, 61) ** 2)
    assert abs(forma_u["pearson"]) < 0.05
    assert abs(forma_u["spearman"]) < 0.05
    constante = asociacion([1, 1, 1, 1], [2, 3, 4, 5])
    assert constante["definido"] is False


def test_chi_cuadrado_manual():
    esperado = frecuencias_esperadas_manual(TABLA_PIZARRA)
    assert np.allclose(esperado, [[30, 30], [20, 20]])
    resultado = chi_cuadrado(TABLA_PIZARRA)
    assert abs(resultado["chi2"] - (100 / 30 + 100 / 30 + 100 / 20 + 100 / 20)) < 1e-10
    assert resultado["gl"] == 1
    assert abs(resultado["v_cramer"] - np.sqrt(resultado["chi2"] / 100)) < 1e-10
    assert resultado["supuesto_frecuencias"] is True
    pequeno = chi_cuadrado([[1, 1], [1, 8]])
    assert pequeno["supuesto_frecuencias"] is False
    assert pequeno["fisher"] is not None


def test_escenarios_declarados_no_buscan_semilla():
    relevante = correr_escenario(ESCENARIO_RELEVANTE)
    pequeno = correr_escenario(ESCENARIO_PEQUENO)
    assert relevante["intervalo_supera_cero"]
    assert relevante["supera_umbral"]
    assert relevante["p_valor"] < 0.05
    assert pequeno["intervalo_supera_cero"]
    assert pequeno["p_valor"] < 0.05
    assert not pequeno["supera_umbral"]
    assert pequeno["superior"] < pequeno["umbral"]


def test_cobertura_cerca_del_nivel_nominal():
    cobertura = simular_cobertura(50, 10, 25, 0.95, repeticiones=400, semilla=1)
    assert 0.90 <= cobertura["cobertura"] <= 0.99


def test_respaldo_no_copia_el_almacen():
    datos = generar_respaldo()
    assert len(datos) == 4000
    assert abs(datos["importe_neto"].sum() - 67_568_665.10) > 1000
    assert set(datos["categoria"].unique()) <= {
        "Alimentación", "Deportes", "Electrónica", "Hogar", "Ropa"
    }


def test_encuesta_y_patrones():
    encuesta = encuesta_independiente()
    assert encuesta["segmento"].nunique() == 3
    patrones = patrones_correlacion()
    assert asociacion(*patrones["positiva"])["pearson"] > 0.7
    assert asociacion(*patrones["negativa"])["pearson"] < -0.7
    assert abs(asociacion(*patrones["forma_u"])["pearson"]) < 0.3
    extremo = efecto_atipico()
    assert extremo["con_extremo"]["media"] > extremo["sin_extremo"]["media"] + 5
    assert abs(extremo["con_extremo"]["mediana"] - extremo["sin_extremo"]["mediana"]) < 2
    casos = solicitudes_comite()
    assert casos["contingencia"].sum() == 200


if __name__ == "__main__":
    for nombre, funcion in list(globals().items()):
        if nombre.startswith("test_"):
            funcion()
            print("ok", nombre)
    print("estadistica ok")
