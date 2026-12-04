"""Cálculo de estadísticos experimentales y teóricos de cada distribución."""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from model.aceptacion_rechazo import ResultadoMuestreo
from model.distribuciones import EspecificacionDistribucion

REFERENCIA_EFICIENCIA_PCT = 50.0


@dataclass(frozen=True)
class ResultadoDistribucion:
    """DTO inmutable con todo lo necesario para tablas y gráficas."""

    nombre: str
    slug: str
    tipo: str
    parametros: str
    dominio: tuple[float, float]
    max_densidad: float
    valores: np.ndarray
    curva_x: np.ndarray
    curva_y: np.ndarray
    media_experimental: float
    varianza_experimental: float
    desviacion_experimental: float
    media_teorica: float
    varianza_teorica: float
    desviacion_teorica: float
    error_media_pct: float
    error_varianza_pct: float
    error_desviacion_pct: float
    intentos: int
    tasa_aceptacion_pct: float
    eficiencia_teorica_pct: float
    referencia_eficiencia_pct: float = REFERENCIA_EFICIENCIA_PCT

    def __post_init__(self) -> None:
        """Copia los arreglos para evitar mutaciones externas."""
        for campo in ("valores", "curva_x", "curva_y"):
            object.__setattr__(
                self, campo, np.asarray(getattr(self, campo), dtype=float).copy()
            )

    @property
    def diferencia_referencia_pp(self) -> float:
        """Diferencia en puntos porcentuales frente a la referencia del 50 %."""
        return float(self.tasa_aceptacion_pct - self.referencia_eficiencia_pct)


def error_porcentual(experimental: float, teorico: float) -> float:
    """Error porcentual absoluto; devuelve NaN si el valor teórico es cero."""
    if not np.isfinite(teorico) or teorico == 0.0:
        return float("nan")
    return float(abs((experimental - teorico) / teorico) * 100.0)


def construir_resultado(
    especificacion: EspecificacionDistribucion,
    muestreo: ResultadoMuestreo,
    curva: tuple[np.ndarray, np.ndarray],
) -> ResultadoDistribucion:
    """Combina la muestra aceptada con los momentos teóricos de la distribución."""
    valores = np.asarray(muestreo.valores, dtype=float)
    media = float(np.mean(valores))
    varianza = float(np.var(valores, ddof=1))
    desviacion = float(np.sqrt(varianza))
    media_teorica = especificacion.media_teorica
    varianza_teorica = especificacion.varianza_teorica
    desviacion_teorica = especificacion.desviacion_teorica

    return ResultadoDistribucion(
        nombre=especificacion.nombre,
        slug=especificacion.slug,
        tipo=especificacion.tipo,
        parametros=especificacion.parametros_texto,
        dominio=especificacion.dominio,
        max_densidad=especificacion.max_densidad,
        valores=valores,
        curva_x=curva[0],
        curva_y=curva[1],
        media_experimental=media,
        varianza_experimental=varianza,
        desviacion_experimental=desviacion,
        media_teorica=media_teorica,
        varianza_teorica=varianza_teorica,
        desviacion_teorica=desviacion_teorica,
        error_media_pct=error_porcentual(media, media_teorica),
        error_varianza_pct=error_porcentual(varianza, varianza_teorica),
        error_desviacion_pct=error_porcentual(desviacion, desviacion_teorica),
        intentos=muestreo.intentos,
        tasa_aceptacion_pct=muestreo.tasa_aceptacion_pct,
        eficiencia_teorica_pct=especificacion.eficiencia_teorica_pct,
    )
