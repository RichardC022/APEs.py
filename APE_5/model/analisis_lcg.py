import math

from model.generador_lcg import ParametrosLCG
from model.registro_lcg import RegistroLCG


def mcd(a: int, b: int) -> int:
    return math.gcd(a, b)


def factores_primos(n: int) -> list[int]:
    """Devuelve los factores primos distintos de n."""
    factores = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            factores.append(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        factores.append(n)
    return factores


def verificar_hull_dobell(parametros: ParametrosLCG) -> dict:
    """
    Teorema de Hull-Dobell para período completo (m):
      1) mcd(c, m) = 1
      2) (a - 1) es divisible por todos los factores primos de m
      3) Si m es divisible por 4, entonces (a - 1) es divisible por 4
    """
    a, c, m = parametros.a, parametros.c, parametros.m
    primos = factores_primos(m)

    condicion_coprimos = mcd(c, m) == 1
    condicion_factores = all((a - 1) % p == 0 for p in primos)
    condicion_cuatro = (m % 4 != 0) or ((a - 1) % 4 == 0)

    return {
        "factores_primos_m": primos,
        "mcd_c_m": mcd(c, m),
        "coprimos_c_m": condicion_coprimos,
        "a_menos_1_divisible_factores": condicion_factores,
        "condicion_multiplo_4": condicion_cuatro,
        "periodo_completo": (
            condicion_coprimos and condicion_factores and condicion_cuatro
        ),
    }


def detectar_repeticion(xs: list[int]) -> dict | None:
    """Busca el primer valor X repetido dentro de la secuencia generada."""
    vistos: dict[int, int] = {}
    for posicion, x in enumerate(xs):
        if x in vistos:
            return {
                "valor": x,
                "primera_posicion": vistos[x],
                "segunda_posicion": posicion,
            }
        vistos[x] = posicion
    return None


def resumen_estadistico(us: list[float]) -> dict:
    n = len(us)
    if n == 0:
        return {
            "n": 0,
            "media": 0.0,
            "varianza": 0.0,
            "desviacion": 0.0,
            "minimo": 0.0,
            "maximo": 0.0,
        }

    media = sum(us) / n
    varianza = (
        sum((u - media) ** 2 for u in us) / (n - 1) if n > 1 else 0.0
    )
    return {
        "n": n,
        "media": media,
        "varianza": varianza,
        "desviacion": math.sqrt(varianza),
        "minimo": min(us),
        "maximo": max(us),
    }


def _chi2_critico(gl: int, alpha: float = 0.05) -> float:
    # Aproximación de Wilson-Hilferty; z = 1.6448536 para alpha = 0.05.
    z = 1.6448536269514722 if alpha == 0.05 else 1.959963984540054
    return gl * (1.0 - 2.0 / (9.0 * gl) + z * math.sqrt(2.0 / (9.0 * gl))) ** 3


def prueba_uniformidad(us: list[float], bins: int = 10) -> dict:
    """Prueba chi-cuadrado de bondad de ajuste a una distribución uniforme."""
    n = len(us)
    if n == 0 or bins <= 0:
        return {
            "bins": bins,
            "conteos": [],
            "esperado": 0.0,
            "chi2": 0.0,
            "gl": max(bins - 1, 0),
            "valor_critico": 0.0,
            "pasa": False,
        }

    conteos = [0] * bins
    for u in us:
        indice = int(u * bins)
        if indice >= bins:
            indice = bins - 1
        conteos[indice] += 1

    esperado = n / bins
    chi2 = sum((conteo - esperado) ** 2 / esperado for conteo in conteos)
    gl = bins - 1
    critico = _chi2_critico(gl) if gl > 0 else 0.0

    return {
        "bins": bins,
        "conteos": conteos,
        "esperado": esperado,
        "chi2": chi2,
        "gl": gl,
        "valor_critico": critico,
        "pasa": chi2 < critico,
    }


def ks_dos_muestras(a: list[float], b: list[float]) -> float:
    """Estadístico D de Kolmogorov-Smirnov para dos muestras."""
    if not a or not b:
        return 0.0

    a_ordenada = sorted(a)
    b_ordenada = sorted(b)
    n, m = len(a_ordenada), len(b_ordenada)
    i = j = 0
    d = 0.0

    while i < n and j < m:
        if a_ordenada[i] <= b_ordenada[j]:
            i += 1
        else:
            j += 1
        d = max(d, abs(i / n - j / m))
    return d


def correlacion_pearson(xs: list[float], ys: list[float]) -> float:
    n = min(len(xs), len(ys))
    if n == 0:
        return 0.0

    media_x = sum(xs[:n]) / n
    media_y = sum(ys[:n]) / n
    covarianza = sum((xs[i] - media_x) * (ys[i] - media_y) for i in range(n))
    var_x = sum((xs[i] - media_x) ** 2 for i in range(n))
    var_y = sum((ys[i] - media_y) ** 2 for i in range(n))
    denominador = math.sqrt(var_x * var_y)
    return covarianza / denominador if denominador else 0.0


def comparar_secuencias(us1: list[float], us2: list[float]) -> dict:
    n = min(len(us1), len(us2))
    diferencias = [abs(us1[i] - us2[i]) for i in range(n)]
    resumen1 = resumen_estadistico(us1)
    resumen2 = resumen_estadistico(us2)

    return {
        "n_comparado": n,
        "media_1": resumen1["media"],
        "media_2": resumen2["media"],
        "diferencia_medias": resumen1["media"] - resumen2["media"],
        "max_diferencia_absoluta": max(diferencias) if diferencias else 0.0,
        "ks_d": ks_dos_muestras(us1, us2),
        "correlacion": correlacion_pearson(us1, us2),
    }


def analizar_secuencia(
    registros: list[RegistroLCG], parametros: ParametrosLCG
) -> dict:
    xs = [registro.x for registro in registros]
    us = [registro.u for registro in registros]
    return {
        "registros": registros,
        "hull_dobell": verificar_hull_dobell(parametros),
        "repeticion": detectar_repeticion(xs),
        "estadisticas": resumen_estadistico(us),
        "uniformidad": prueba_uniformidad(us),
    }
