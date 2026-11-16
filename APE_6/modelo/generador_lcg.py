"""Modelo: generador congruencial lineal (LCG).

X_{n+1} = (a * X_n + c) mod m
U_n     = X_n / m
"""

from dataclasses import dataclass

import numpy as np


@dataclass(frozen=True)
class ConfiguracionLCG:
    """Parámetros de una configuración del generador."""

    nombre: str
    a: int
    c: int
    m: int
    semilla: int


# Parámetros recomendados (Numerical Recipes / L'Ecuyer).
BUENA = ConfiguracionLCG(
    nombre="LCG bueno",
    a=1664525,
    c=1013904223,
    m=2**32,
    semilla=12345,
)

# Configuración deliberadamente inadecuada: período muy corto (16 valores).
MALA = ConfiguracionLCG(
    nombre="LCG malo",
    a=5,
    c=1,
    m=16,
    semilla=12345,
)


class GeneradorLCG:
    """Generador LCG con estado interno y salida normalizada en [0, 1)."""

    def __init__(self, configuracion: ConfiguracionLCG = BUENA):
        self.configuracion = configuracion
        self.x = configuracion.semilla % configuracion.m

    def siguiente(self) -> float:
        cfg = self.configuracion
        self.x = (cfg.a * self.x + cfg.c) % cfg.m
        return self.x / cfg.m

    def generar(self, n: int) -> np.ndarray:
        """Genera n valores pseudoaleatorios U(0,1) de forma secuencial."""
        if n <= 0:
            raise ValueError("n debe ser un entero positivo")

        cfg = self.configuracion
        valores = np.empty(n, dtype=np.float64)
        x = self.x
        a, c, m = cfg.a, cfg.c, cfg.m

        for i in range(n):
            x = (a * x + c) % m
            valores[i] = x / m

        self.x = x
        return valores
