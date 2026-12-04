"""Modelo matemático y estadístico de la práctica."""

from model.distribuciones import EspecificacionDistribucion, crear_distribuciones
from model.estadisticas import ResultadoDistribucion
from model.modelo import ModeloDistribuciones

__all__ = [
    "EspecificacionDistribucion",
    "ModeloDistribuciones",
    "ResultadoDistribucion",
    "crear_distribuciones",
]
