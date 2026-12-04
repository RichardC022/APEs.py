"""Definición de las nueve distribuciones y de sus dominios de simulación.

Este módulo contiene exclusivamente matemática: parámetros, soporte de interés,
máximo de la densidad/masa, masa abarcada por el dominio y puntos de la curva
teórica PDF/PMF. No imprime resultados ni genera gráficas.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import cached_property
from typing import Literal, Mapping

import numpy as np
from scipy import optimize, stats

TipoDistribucion = Literal["continua", "discreta"]

# Cuantiles usados para truncar las distribuciones de soporte infinito. El
# dominio de interés conserva el 99.98 % de la probabilidad y permite acotar f.
CUANTIL_INFERIOR = 1e-4
CUANTIL_SUPERIOR = 1.0 - 1e-4


@dataclass(frozen=True)
class EspecificacionDistribucion:
    """Metadatos y operaciones matemáticas de una distribución objetivo."""

    nombre: str
    slug: str
    tipo: TipoDistribucion
    parametros: Mapping[str, float]
    distribucion: stats.rv_continuous | stats.rv_discrete
    dominio: tuple[float, float]

    @property
    def parametros_texto(self) -> str:
        """Devuelve los parámetros en formato legible para las tablas."""
        return ", ".join(f"{clave}={valor:g}" for clave, valor in self.parametros.items())

    @property
    def rango(self) -> float:
        """Anchura del dominio de interés."""
        return float(self.dominio[1] - self.dominio[0])

    @property
    def media_teorica(self) -> float:
        """Media poblacional de la distribución completa."""
        return float(self.distribucion.mean())

    @property
    def varianza_teorica(self) -> float:
        """Varianza poblacional de la distribución completa."""
        return float(self.distribucion.var())

    @property
    def desviacion_teorica(self) -> float:
        """Desviación estándar poblacional de la distribución completa."""
        return float(np.sqrt(self.varianza_teorica))

    @cached_property
    def max_densidad(self) -> float:
        """Máximo M de f(x) o p(x) dentro del dominio de interés."""
        if self.tipo == "discreta":
            enteros = self._enteros_dominio()
            return float(np.max(self.distribucion.pmf(enteros)))

        inicio, fin = self.dominio
        # Se combinan el optimizador y una malla densa para no perder máximos
        # que estén en los extremos o en funciones con mesetas.
        optimo = optimize.minimize_scalar(
            lambda x: -float(self.distribucion.pdf(x)),
            bounds=(inicio, fin),
            method="bounded",
            options={"xatol": 1e-10},
        )
        malla = np.linspace(inicio, fin, 20_001)
        valores_malla = self.distribucion.pdf(malla)
        candidatos = np.array(
            [inicio, fin, float(optimo.x), float(malla[int(np.argmax(valores_malla))])]
        )
        return float(np.max(self.distribucion.pdf(candidatos))) * (1.0 + 1e-9)

    @cached_property
    def masa_dominio(self) -> float:
        """Probabilidad total abarcada por el dominio de interés."""
        if self.tipo == "discreta":
            return float(np.sum(self.distribucion.pmf(self._enteros_dominio())))
        inicio, fin = self.dominio
        return float(self.distribucion.cdf(fin) - self.distribucion.cdf(inicio))

    @cached_property
    def eficiencia_teorica_pct(self) -> float:
        """Eficiencia teórica del envolvente rectangular uniforme, en porcentaje.

        Para variables continuas es ``masa / (M * ancho)``; para discretas es
        ``masa / (M * número de valores enteros del dominio)``.
        """
        if self.tipo == "discreta":
            cantidad = len(self._enteros_dominio())
        else:
            cantidad = self.rango
        return float(100.0 * self.masa_dominio / (self.max_densidad * cantidad))

    def evaluar(self, valores: np.ndarray) -> np.ndarray:
        """Evalúa la PDF (continua) o PMF (discreta) sobre un arreglo."""
        arreglo = np.asarray(valores)
        if self.tipo == "discreta":
            return self.distribucion.pmf(arreglo)
        return self.distribucion.pdf(arreglo)

    def puntos_curva(self, cantidad: int = 400) -> tuple[np.ndarray, np.ndarray]:
        """Genera los puntos (x, f(x)) para dibujar la curva teórica."""
        if cantidad < 2:
            raise ValueError("La curva necesita al menos dos puntos.")
        if self.tipo == "discreta":
            x = self._enteros_dominio().astype(float)
        else:
            inicio, fin = self.dominio
            x = np.linspace(inicio, fin, cantidad)
        return x, np.asarray(self.evaluar(x), dtype=float)

    def _enteros_dominio(self) -> np.ndarray:
        """Enteros contenidos en el dominio de una distribución discreta."""
        inicio = int(np.ceil(self.dominio[0]))
        fin = int(np.floor(self.dominio[1]))
        return np.arange(inicio, fin + 1, dtype=int)


def _dominio_por_cuantiles(
    distribucion: stats.rv_continuous | stats.rv_discrete,
    *,
    no_negativa: bool,
) -> tuple[float, float]:
    """Construye un dominio finito a partir de los cuantiles de la distribución."""
    inferior = 0.0 if no_negativa else float(distribucion.ppf(CUANTIL_INFERIOR))
    superior = float(distribucion.ppf(CUANTIL_SUPERIOR))
    return inferior, superior


def crear_distribuciones() -> tuple[EspecificacionDistribucion, ...]:
    """Crea las nueve distribuciones en el orden solicitado por la práctica."""
    uniforme = stats.uniform(loc=0.0, scale=10.0)
    beta = stats.beta(a=2.0, b=5.0)
    erlang = stats.erlang(a=3.0, loc=0.0, scale=1.0)
    triangular = stats.triang(c=0.5, loc=0.0, scale=10.0)
    exponencial = stats.expon(loc=0.0, scale=1.0)
    gamma = stats.gamma(a=2.0, loc=0.0, scale=2.0)
    poisson = stats.poisson(mu=4.0)
    johnson_su = stats.johnsonsu(a=0.0, b=1.0, loc=0.0, scale=1.0)
    normal = stats.norm(loc=0.0, scale=1.0)

    return (
        EspecificacionDistribucion(
            "Uniforme", "uniforme", "continua", {"a": 0.0, "b": 10.0},
            uniforme, tuple(float(v) for v in uniforme.support()),
        ),
        EspecificacionDistribucion(
            "Beta", "beta", "continua", {"α": 2.0, "β": 5.0},
            beta, tuple(float(v) for v in beta.support()),
        ),
        EspecificacionDistribucion(
            "Erlang", "erlang", "continua", {"k": 3.0, "λ": 1.0},
            erlang, _dominio_por_cuantiles(erlang, no_negativa=True),
        ),
        EspecificacionDistribucion(
            "Triangular", "triangular", "continua",
            {"a": 0.0, "c": 5.0, "b": 10.0},
            triangular, tuple(float(v) for v in triangular.support()),
        ),
        EspecificacionDistribucion(
            "Exponencial", "exponencial", "continua", {"λ": 1.0},
            exponencial, _dominio_por_cuantiles(exponencial, no_negativa=True),
        ),
        EspecificacionDistribucion(
            "Gamma", "gamma", "continua", {"α": 2.0, "θ": 2.0},
            gamma, _dominio_por_cuantiles(gamma, no_negativa=True),
        ),
        EspecificacionDistribucion(
            "Poisson", "poisson", "discreta", {"λ": 4.0},
            poisson, _dominio_por_cuantiles(poisson, no_negativa=True),
        ),
        EspecificacionDistribucion(
            "Johnson SU", "johnson_su", "continua",
            {"γ": 0.0, "δ": 1.0, "ξ": 0.0, "λ": 1.0},
            johnson_su, _dominio_por_cuantiles(johnson_su, no_negativa=False),
        ),
        EspecificacionDistribucion(
            "Normal", "normal", "continua", {"μ": 0.0, "σ": 1.0},
            normal, _dominio_por_cuantiles(normal, no_negativa=False),
        ),
    )
