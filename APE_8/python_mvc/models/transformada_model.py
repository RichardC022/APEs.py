"""Modelo puro de la generación de variables aleatorias por transformada inversa.

Se generan 10 000 uniformes U(0, 1) con semilla fija 42 y se transforman en
variables exponenciales mediante X = -ln(1 - U) / λ. Este módulo no imprime
en consola ni genera gráficas: únicamente calcula y devuelve datos.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

N_MUESTRA = 10_000
SEMILLA = 42
TASAS = (0.5, 1.0, 2.0)


@dataclass(frozen=True)
class ResumenUniforme:
    """Métricas experimentales y teóricas de la muestra uniforme."""

    n: int
    media_experimental: float
    varianza_experimental: float
    media_teorica: float
    varianza_teorica: float
    error_media_pct: float
    error_varianza_pct: float


@dataclass(frozen=True)
class ResultadoTasa:
    """Resultado de comparar la muestra exponencial de una tasa λ."""

    lam: float
    valores: np.ndarray
    media_experimental: float
    varianza_experimental: float
    media_teorica: float
    varianza_teorica: float
    error_media_pct: float
    error_varianza_pct: float

    def __post_init__(self) -> None:
        """Guarda una copia defensiva de la muestra generada."""
        valores = np.asarray(self.valores, dtype=float).copy()
        object.__setattr__(self, "valores", valores)


class TransformadaModel:
    """Lógica estocástica pura: uniformes, transformada inversa y métricas."""

    def __init__(self, n: int = N_MUESTRA, semilla: int = SEMILLA) -> None:
        """Configura el tamaño de muestra y la semilla (42 por defecto)."""
        if n <= 0:
            raise ValueError("El tamaño de muestra N debe ser positivo.")
        self.n = n
        self.semilla = semilla

    def generar_uniformes(self) -> np.ndarray:
        """Genera N uniformes continuos en el intervalo abierto (0, 1)."""
        rng = np.random.default_rng(self.semilla)
        uniformes = rng.random(self.n)
        # random() pertenece a [0, 1); se corrigen los extremos para garantizar (0, 1).
        uniformes[uniformes <= 0.0] = np.nextafter(0.0, 1.0)
        uniformes[uniformes >= 1.0] = np.nextafter(1.0, 0.0)
        return uniformes

    def validar_lambda(self, lam: float) -> None:
        """Lanza ValueError si λ no es un número finito mayor que cero."""
        if not np.isfinite(lam) or lam <= 0.0:
            raise ValueError("La tasa λ debe ser un número finito mayor que cero.")

    def transformar_inversa(
        self, uniformes: np.ndarray, lam: float
    ) -> np.ndarray:
        """Aplica X = -ln(1 - U) / λ a cada uniforme de la muestra."""
        self.validar_lambda(lam)
        self._validar_muestra(uniformes)
        if np.any(uniformes <= 0.0) or np.any(uniformes >= 1.0):
            raise ValueError("Los uniformes deben estar en el intervalo abierto (0, 1).")
        return -np.log(1.0 - uniformes) / lam

    def calcular_media(self, datos: np.ndarray) -> float:
        """Devuelve la media experimental de la muestra."""
        self._validar_muestra(datos)
        return float(np.mean(datos))

    def calcular_varianza(self, datos: np.ndarray) -> float:
        """Devuelve la varianza muestral (ddof=1) de la muestra."""
        self._validar_muestra(datos)
        if len(datos) < 2:
            raise ValueError("Se necesitan al menos dos datos para la varianza.")
        return float(np.var(datos, ddof=1))

    @staticmethod
    def calcular_error_pct(experimental: float, teorico: float) -> float:
        """Calcula |experimental - teórico| / |teórico| × 100."""
        if teorico == 0.0 or not np.isfinite(teorico):
            raise ValueError("El valor teórico debe ser finito y distinto de cero.")
        return abs((experimental - teorico) / teorico) * 100.0

    def resumen_uniforme(self, uniformes: np.ndarray) -> ResumenUniforme:
        """Resume U frente a su referencia: media 1/2 y varianza 1/12."""
        media = self.calcular_media(uniformes)
        varianza = self.calcular_varianza(uniformes)
        media_teorica = 0.5
        varianza_teorica = 1.0 / 12.0
        return ResumenUniforme(
            n=len(uniformes),
            media_experimental=media,
            varianza_experimental=varianza,
            media_teorica=media_teorica,
            varianza_teorica=varianza_teorica,
            error_media_pct=self.calcular_error_pct(media, media_teorica),
            error_varianza_pct=self.calcular_error_pct(varianza, varianza_teorica),
        )

    def comparar(self, valores: np.ndarray, lam: float) -> ResultadoTasa:
        """Compara media/varianza experimentales con 1/λ y 1/λ²."""
        self.validar_lambda(lam)
        media = self.calcular_media(valores)
        varianza = self.calcular_varianza(valores)
        media_teorica = 1.0 / lam
        varianza_teorica = 1.0 / (lam * lam)
        return ResultadoTasa(
            lam=lam,
            valores=valores,
            media_experimental=media,
            varianza_experimental=varianza,
            media_teorica=media_teorica,
            varianza_teorica=varianza_teorica,
            error_media_pct=self.calcular_error_pct(media, media_teorica),
            error_varianza_pct=self.calcular_error_pct(varianza, varianza_teorica),
        )

    def puntos_densidad_uniforme(
        self, cantidad: int = 400
    ) -> tuple[np.ndarray, np.ndarray]:
        """Genera puntos (u, f(u)) de la densidad uniforme f(u) = 1."""
        self._validar_cantidad(cantidad)
        u = np.linspace(0.0, 1.0, cantidad)
        return u, np.ones_like(u)

    def puntos_densidad_exponencial(
        self, lam: float, cantidad: int = 400
    ) -> tuple[np.ndarray, np.ndarray]:
        """Genera puntos (x, f(x)) de f(x) = λ·e^(-λx) en [0, 8/λ]."""
        self.validar_lambda(lam)
        self._validar_cantidad(cantidad)
        x = np.linspace(0.0, 8.0 / lam, cantidad)
        return x, lam * np.exp(-lam * x)

    @staticmethod
    def _validar_muestra(datos: np.ndarray) -> None:
        """Verifica que la muestra de datos no esté vacía."""
        if datos is None or len(datos) == 0:
            raise ValueError("La muestra de datos no puede estar vacía.")

    @staticmethod
    def _validar_cantidad(cantidad: int) -> None:
        """Verifica que se pidan al menos dos puntos para dibujar una curva."""
        if cantidad < 2:
            raise ValueError("La curva necesita al menos dos puntos.")
