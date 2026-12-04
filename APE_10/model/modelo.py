"""Fachada del modelo para simular las nueve distribuciones."""

from __future__ import annotations

import numpy as np

from model.aceptacion_rechazo import generar_aceptacion_rechazo
from model.distribuciones import EspecificacionDistribucion, crear_distribuciones
from model.estadisticas import ResultadoDistribucion, construir_resultado

N_MUESTRA = 10_000
SEMILLA = 42


class ModeloDistribuciones:
    """Lógica pura de simulación, sin impresión ni gráficas."""

    def __init__(self, n: int = N_MUESTRA, semilla: int = SEMILLA) -> None:
        """Configura el tamaño de muestra y la semilla reproducible."""
        if n <= 0:
            raise ValueError("El tamaño de muestra N debe ser positivo.")
        if semilla < 0:
            raise ValueError("La semilla debe ser un entero no negativo.")
        self.n = n
        self.semilla = semilla
        self.distribuciones = crear_distribuciones()

    def simular(
        self,
        especificacion: EspecificacionDistribucion,
        indice: int = 0,
    ) -> ResultadoDistribucion:
        """Simula una distribución y devuelve sus estadísticos y su curva."""
        # Cada distribución usa una semilla derivada de la semilla base. Así la
        # ejecución completa es reproducible y las muestras son independientes.
        rng = np.random.default_rng(self.semilla + indice)
        muestreo = generar_aceptacion_rechazo(especificacion, self.n, rng)
        curva = especificacion.puntos_curva()
        return construir_resultado(especificacion, muestreo, curva)
