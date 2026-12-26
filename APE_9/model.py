"""Modelo: lógica de simulación por aceptación-rechazo de Von Neumann."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np


@dataclass(frozen=True)
class Distribucion:
    """Especificación de una distribución objetivo para aceptación-rechazo."""

    nombre: str
    etiqueta_f: str
    f: Callable[[np.ndarray], np.ndarray]
    g: Callable[[np.ndarray], np.ndarray]
    m: float
    eficiencia_teorica: float
    dominio: tuple[float, float] = (0.0, 1.0)


@dataclass
class ResultadoSimulacion:
    """Resultado de una simulación para un tamaño N dado."""

    n: int
    aceptados: np.ndarray
    rechazados_x: np.ndarray
    rechazados_u: np.ndarray
    aceptados_u: np.ndarray
    total_aceptados: int
    total_rechazados: int
    eficiencia_experimental: float


class AceptacionRechazoModel:
    """Contiene la lógica matemática y la ejecución de simulaciones."""

    def __init__(self, semilla: int | None = None) -> None:
        self.rng = np.random.default_rng(semilla)
        self._distribuciones = {
            "principal": Distribucion(
                nombre="Principal: f(x) = 2x",
                etiqueta_f="f(x) = 2x",
                f=lambda x: 2 * x,
                g=lambda x: np.ones_like(x),
                m=2.0,
                eficiencia_teorica=50.0,
                dominio=(0.0, 1.0),
            ),
            "complementaria": Distribucion(
                nombre="Complementaria: f(x) = 3x^2",
                etiqueta_f="f(x) = 3x^2",
                f=lambda x: 3 * (x ** 2),
                g=lambda x: np.ones_like(x),
                m=3.0,
                eficiencia_teorica=33.33,
                dominio=(0.0, 1.0),
            ),
        }

    def obtener_distribucion(self, clave: str) -> Distribucion:
        """Devuelve la distribución configurada por clave."""
        if clave not in self._distribuciones:
            raise KeyError(f"Distribución no válida: {clave}")
        return self._distribuciones[clave]

    def simular(self, distribucion: Distribucion, n: int) -> ResultadoSimulacion:
        """Ejecuta el algoritmo de aceptación-rechazo para N candidatos."""
        if n <= 0:
            raise ValueError("N debe ser un entero positivo.")

        a, b = distribucion.dominio
        # X ~ U(a,b), U ~ U(0,1) para la decisión de aceptación
        x = self.rng.uniform(a, b, size=n)
        u = self.rng.uniform(0.0, 1.0, size=n)

        # Razón de aceptación: R = f(X) / (M * g(X))
        gx = distribucion.g(x)
        denominador = distribucion.m * gx
        if np.any(denominador <= 0):
            raise ValueError("M*g(x) debe ser positivo en el dominio.")
        r = distribucion.f(x) / denominador

        mascara_aceptados = u <= r
        aceptados_x = x[mascara_aceptados]
        aceptados_u = u[mascara_aceptados]
        rechazados_x = x[~mascara_aceptados]
        rechazados_u = u[~mascara_aceptados]

        total_aceptados = int(aceptados_x.size)
        total_rechazados = int(n - total_aceptados)
        eficiencia = (total_aceptados / n) * 100.0

        return ResultadoSimulacion(
            n=n,
            aceptados=aceptados_x,
            rechazados_x=rechazados_x,
            rechazados_u=rechazados_u,
            aceptados_u=aceptados_u,
            total_aceptados=total_aceptados,
            total_rechazados=total_rechazados,
            eficiencia_experimental=eficiencia,
        )

    def simular_varios(
        self, distribucion: Distribucion, tamanos: list[int]
    ) -> list[ResultadoSimulacion]:
        """Ejecuta simulaciones para una lista de tamaños N."""
        return [self.simular(distribucion, n) for n in tamanos]
