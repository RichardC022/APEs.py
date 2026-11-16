from dataclasses import dataclass

from model.registro_lcg import RegistroLCG


@dataclass(frozen=True)
class ParametrosLCG:
    """Parámetros base del generador congruencial lineal."""

    a: int = 1664525
    c: int = 1013904223
    m: int = 2**32


class GeneradorLCG:
    """
    Modelo del Generador Congruencial Lineal.

    Relación recursiva: X(n+1) = (a * X(n) + c) mod m
    Normalización:      U(n)   = X(n) / m

    La observación n = 0 corresponde a la semilla X(0). Por tanto, para
    generar 10,000 valores se aplica la recurrencia 9,999 veces después de X(0).
    """

    def __init__(self, semilla: int = 12345, parametros: ParametrosLCG | None = None):
        self.parametros = parametros or ParametrosLCG()
        self.semilla = semilla
        self.estado = semilla
        self._validar()

    def _validar(self) -> None:
        p = self.parametros
        if p.m <= 0:
            raise ValueError("El módulo m debe ser mayor que cero.")
        if not 0 <= self.semilla < p.m:
            raise ValueError("La semilla debe cumplir 0 <= X(0) < m.")
        if not 0 <= p.a < p.m:
            raise ValueError("El multiplicador a debe cumplir 0 <= a < m.")
        if not 0 <= p.c < p.m:
            raise ValueError("El incremento c debe cumplir 0 <= c < m.")

    def reiniciar(self, semilla: int | None = None) -> None:
        if semilla is not None:
            self.semilla = semilla
        self.estado = self.semilla
        self._validar()

    def siguiente(self) -> tuple[int, float]:
        """Calcula X(n+1) y devuelve (X(n+1), U(n+1))."""
        p = self.parametros
        self.estado = (p.a * self.estado + p.c) % p.m
        return self.estado, self.estado / p.m

    def generar(self, cantidad: int) -> list[RegistroLCG]:
        """Genera `cantidad` observaciones incluyendo la semilla como n = 0."""
        if cantidad < 0:
            raise ValueError("La cantidad a generar no puede ser negativa.")
        if cantidad == 0:
            return []

        p = self.parametros
        self.reiniciar()

        registros = [RegistroLCG(0, self.estado, self.estado / p.m)]
        for n in range(1, cantidad):
            x, u = self.siguiente()
            registros.append(RegistroLCG(n, x, u))
        return registros
