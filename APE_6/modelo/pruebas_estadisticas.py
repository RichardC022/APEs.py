"""Modelo: pruebas de bondad de ajuste Chi-cuadrado y Kolmogorov-Smirnov."""

import numpy as np
from scipy import stats


def _decision(p_valor: float, alfa: float) -> str:
    return "No se rechaza H0" if p_valor >= alfa else "Se rechaza H0"


def _p_valor_ks(D: float, n: int) -> float:
    """p-valor exacto para n pequeno y asintotico (Stephens) para n grande."""
    if n <= 10_000:
        return float(stats.kstwo.sf(D, n))

    lambda_ = (np.sqrt(n) + 0.12 + 0.11 / np.sqrt(n)) * D
    return float(stats.kstwobign.sf(lambda_))


def prueba_chi_cuadrado(datos, k: int = 10, alfa: float = 0.05) -> dict:
    """Divide [0,1] en k intervalos y aplica la prueba Chi-cuadrado."""
    datos = np.asarray(datos, dtype=np.float64)
    n = datos.size
    if n == 0:
        raise ValueError("La muestra no puede estar vacia")

    observadas, bordes = np.histogram(datos, bins=k, range=(0.0, 1.0))
    esperada = n / k
    contribuciones = (observadas - esperada) ** 2 / esperada
    chi2 = float(np.sum(contribuciones))
    gl = k - 1
    p_valor = float(stats.chi2.sf(chi2, gl))

    intervalos = [
        f"[{bordes[i]:.2f}, {bordes[i + 1]:.2f})" for i in range(k - 1)
    ]
    intervalos.append(f"[{bordes[-2]:.2f}, {bordes[-1]:.2f}]")

    return {
        "prueba": "Chi-cuadrado",
        "n": n,
        "k": k,
        "intervalos": intervalos,
        "observadas": observadas.astype(int),
        "esperada": esperada,
        "contribuciones": contribuciones,
        "chi2": chi2,
        "gl": gl,
        "p_valor": p_valor,
        "alfa": alfa,
        "decision": _decision(p_valor, alfa),
    }


def prueba_ks(datos, alfa: float = 0.05, detallado: bool = True) -> dict:
    """Aplica Kolmogorov-Smirnov paso a paso contra U(0,1)."""
    x = np.sort(np.asarray(datos, dtype=np.float64))
    n = x.size
    if n == 0:
        raise ValueError("La muestra no puede estar vacia")

    i = np.arange(1, n + 1, dtype=np.float64)
    fn = i / n                      # distribucion empirica F_n(x_i)
    teorica = x                     # F(x) = x para U(0,1)

    d_mas = float(np.max(fn - teorica))
    d_menos = float(np.max(teorica - (i - 1.0) / n))
    d_mas = max(d_mas, 0.0)
    d_menos = max(d_menos, 0.0)
    D = max(d_mas, d_menos)
    p_valor = _p_valor_ks(D, n)

    resultado = {
        "prueba": "Kolmogorov-Smirnov",
        "n": n,
        "d_mas": d_mas,
        "d_menos": d_menos,
        "D": D,
        "p_valor": p_valor,
        "alfa": alfa,
        "decision": _decision(p_valor, alfa),
    }

    if detallado:
        resultado.update({"x_ordenado": x, "fn": fn, "teorica": teorica})

    return resultado
