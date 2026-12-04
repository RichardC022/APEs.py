"""Algoritmo genérico de Aceptación-Rechazo para variables continuas y discretas.

La propuesta es uniforme sobre el dominio de interés y el envolvente es
``[0, M]``, donde ``M`` es el máximo de la PDF/PMF objetivo en ese dominio. El
método se repite hasta obtener exactamente ``n`` muestras aceptadas.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from model.distribuciones import EspecificacionDistribucion

LOTE_MINIMO = 2_048
LOTE_MAXIMO = 250_000


@dataclass(frozen=True)
class ResultadoMuestreo:
    """Muestras aceptadas y contadores del proceso de rechazo."""

    valores: np.ndarray
    intentos: int
    tasa_aceptacion_pct: float

    def __post_init__(self) -> None:
        """Guarda una copia defensiva de los valores aceptados."""
        valores = np.asarray(self.valores, dtype=float).copy()
        object.__setattr__(self, "valores", valores)


def generar_aceptacion_rechazo(
    especificacion: EspecificacionDistribucion,
    n: int,
    rng: np.random.Generator,
) -> ResultadoMuestreo:
    """Genera ``n`` muestras aceptadas de la distribución objetivo."""
    if n <= 0:
        raise ValueError("El número de muestras aceptadas N debe ser positivo.")
    if especificacion.tipo == "discreta":
        return _generar_discreta(especificacion, n, rng)
    return _generar_continua(especificacion, n, rng)


def _tamano_lote(faltantes: int, eficiencia: float) -> int:
    """Elige un lote que compense la tasa de rechazo esperada."""
    eficiencia_segura = max(float(eficiencia), 1e-3)
    estimado = int(np.ceil(faltantes / eficiencia_segura * 1.2)) + 128
    return int(np.clip(estimado, LOTE_MINIMO, LOTE_MAXIMO))


def _generar_continua(
    especificacion: EspecificacionDistribucion,
    n: int,
    rng: np.random.Generator,
) -> ResultadoMuestreo:
    """Aceptación-Rechazo con candidatos X ~ U(a, b) e Y ~ U(0, M)."""
    inicio, fin = especificacion.dominio
    maximo = especificacion.max_densidad
    eficiencia = especificacion.eficiencia_teorica_pct / 100.0

    aceptados = np.empty(n, dtype=float)
    total = 0
    intentos = 0

    while total < n:
        faltantes = n - total
        tamano = _tamano_lote(faltantes, eficiencia)
        candidatos_x = rng.uniform(inicio, fin, tamano)
        candidatos_y = rng.uniform(0.0, maximo, tamano)
        aceptados_lote = candidatos_x[candidatos_y <= especificacion.evaluar(candidatos_x)]

        if len(aceptados_lote) >= faltantes:
            mascara = candidatos_y <= especificacion.evaluar(candidatos_x)
            indices = np.flatnonzero(mascara)
            ultimo_consumido = int(indices[faltantes - 1]) + 1
            aceptados[total:] = aceptados_lote[:faltantes]
            intentos += ultimo_consumido
            total = n
        else:
            cantidad = len(aceptados_lote)
            aceptados[total:total + cantidad] = aceptados_lote
            total += cantidad
            intentos += tamano

    return ResultadoMuestreo(
        valores=aceptados,
        intentos=intentos,
        tasa_aceptacion_pct=100.0 * n / intentos,
    )


def _generar_discreta(
    especificacion: EspecificacionDistribucion,
    n: int,
    rng: np.random.Generator,
) -> ResultadoMuestreo:
    """Aceptación-Rechazo discreta con X uniforme sobre los enteros del dominio."""
    inicio = int(np.ceil(especificacion.dominio[0]))
    fin = int(np.floor(especificacion.dominio[1]))
    enteros = np.arange(inicio, fin + 1, dtype=int)
    maximo = especificacion.max_densidad
    eficiencia = especificacion.eficiencia_teorica_pct / 100.0

    aceptados = np.empty(n, dtype=float)
    total = 0
    intentos = 0

    while total < n:
        faltantes = n - total
        tamano = _tamano_lote(faltantes, eficiencia)
        indices = rng.integers(0, len(enteros), tamano)
        candidatos_x = enteros[indices]
        candidatos_y = rng.uniform(0.0, maximo, tamano)
        mascara = candidatos_y <= especificacion.evaluar(candidatos_x)
        aceptados_lote = candidatos_x[mascara]

        if len(aceptados_lote) >= faltantes:
            indices_aceptados = np.flatnonzero(mascara)
            ultimo_consumido = int(indices_aceptados[faltantes - 1]) + 1
            aceptados[total:] = aceptados_lote[:faltantes]
            intentos += ultimo_consumido
            total = n
        else:
            cantidad = len(aceptados_lote)
            aceptados[total:total + cantidad] = aceptados_lote
            total += cantidad
            intentos += tamano

    return ResultadoMuestreo(
        valores=aceptados,
        intentos=intentos,
        tasa_aceptacion_pct=100.0 * n / intentos,
    )
