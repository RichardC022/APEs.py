"""Controlador: coordina el modelo y la vista."""

from __future__ import annotations

from model import AceptacionRechazoModel
from view import ConsolaVista


class SimulacionController:
    """Orquesta la ejecución de simulaciones y la presentación de resultados."""

    TAMANOS_N = [1000, 5000, 10000]

    def __init__(self, modelo: AceptacionRechazoModel, vista: ConsolaVista) -> None:
        self.modelo = modelo
        self.vista = vista

    def ejecutar(self, clave_distribucion: str) -> None:
        """Ejecuta las simulaciones para la distribución indicada y muestra resultados."""
        distribucion = self.modelo.obtener_distribucion(clave_distribucion)
        self.vista.mostrar_mensaje(
            f"\nEjecutando simulaciones para: {distribucion.nombre} ..."
        )

        resultados = self.modelo.simular_varios(distribucion, self.TAMANOS_N)

        self.vista.mostrar_tabla(distribucion, resultados)
        self.vista.mostrar_graficas(distribucion, resultados)
