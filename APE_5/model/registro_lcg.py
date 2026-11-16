from dataclasses import dataclass


@dataclass(frozen=True)
class RegistroLCG:
    """Una observación de la secuencia: índice n, entero X(n) y normalizado U(n)."""

    n: int
    x: int
    u: float

    def a_fila_csv(self) -> list:
        # repr() conserva todos los dígitos significativos del double.
        return [self.n, self.x, repr(self.u)]
