"""Modelo puro del experimento de Monte Carlo para estimar π.

Se generan N puntos aleatorios en el cuadrado unitario [0, 1]² y se cuenta
cuántos caen dentro del cuarto de círculo x² + y² ≤ 1. La estimación es:
π ≈ 4 · (aciertos / N).
"""

from __future__ import annotations

import math
import time

# Parámetros del generador congruencial lineal (LCG) de 64 bits.
# Son los mismos en Python y Java para que la secuencia sea idéntica.
LCG_A = 6364136223846793005
LCG_C = 1442695040888963407
MASK64 = (1 << 64) - 1
DOS_ELEVADO_53 = float(1 << 53)


class LCG:
    """Generador congruencial lineal de 64 bits (reproducible entre lenguajes).

    estado_{n+1} = (A · estado_n + C) mod 2^64
    """

    def __init__(self, semilla: int) -> None:
        self.estado = semilla & MASK64

    def siguiente_u64(self) -> int:
        self.estado = (LCG_A * self.estado + LCG_C) & MASK64
        return self.estado

    def siguiente_double(self) -> float:
        """Número en [0, 1) usando los 53 bits altos (misma precisión que Java)."""
        return (self.siguiente_u64() >> 11) / DOS_ELEVADO_53


class MonteCarloModel:
    """Lógica de simulación, sin dependencias de la vista ni del controlador."""

    PI_REAL = math.pi

    def __init__(self, semilla: int | None = 12345) -> None:
        self.semilla = semilla

    def simular(self, n: int, guardar_puntos: bool = False) -> dict:
        """Genera N puntos en [0,1]² y estima π con 4 · aciertos / N."""
        if n <= 0:
            raise ValueError("El tamaño de muestra N debe ser positivo.")

        # Se reinicia el generador con la semilla para repetir la secuencia.
        rng = LCG(self.semilla)
        dentro = 0

        inicio = time.perf_counter()
        for _ in range(n):
            x = rng.siguiente_double()
            y = rng.siguiente_double()
            if x * x + y * y <= 1.0:
                dentro += 1
        fin = time.perf_counter()

        pi_estimado = 4.0 * dentro / n
        resultado = {
            "n": n,
            "dentro": dentro,
            "pi_estimado": pi_estimado,
            "valor_real": self.PI_REAL,
            "error_absoluto": abs(self.PI_REAL - pi_estimado),
            "tiempo_ms": (fin - inicio) * 1000.0,
        }

        # Segunda pasada (no cronometrada) solo para graficar la dispersión.
        if guardar_puntos:
            resultado.update(self._recolectar_puntos(n))

        return resultado

    def _recolectar_puntos(self, n: int) -> dict:
        """Reproduce la secuencia y conserva los puntos para la gráfica."""
        rng = LCG(self.semilla)
        puntos_x = [0.0] * n
        puntos_y = [0.0] * n
        dentro_mascara = [False] * n
        for i in range(n):
            x = rng.siguiente_double()
            y = rng.siguiente_double()
            puntos_x[i] = x
            puntos_y[i] = y
            dentro_mascara[i] = (x * x + y * y) <= 1.0
        return {
            "puntos_x": puntos_x,
            "puntos_y": puntos_y,
            "dentro_mascara": dentro_mascara,
        }
