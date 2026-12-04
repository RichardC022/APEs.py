"""Controlador que orquesta las nueve simulaciones y las salidas."""

from __future__ import annotations

from model.estadisticas import ResultadoDistribucion
from model.modelo import ModeloDistribuciones
from view.consola_graficas_view import ConsolaGraficasView


class SimulacionController:
    """Ejecuta secuencialmente las distribuciones y conecta modelo y vista."""

    def __init__(
        self,
        modelo: ModeloDistribuciones,
        vista: ConsolaGraficasView,
    ) -> None:
        """Recibe el modelo puro y la vista ya construidos."""
        self.modelo = modelo
        self.vista = vista

    def ejecutar(self) -> tuple[ResultadoDistribucion, ...]:
        """Simula las nueve distribuciones, presenta tablas y exporta salidas."""
        self.vista.mostrar_encabezado()
        resultados: list[ResultadoDistribucion] = []
        total = len(self.modelo.distribuciones)

        for indice, especificacion in enumerate(self.modelo.distribuciones):
            resultado = self.modelo.simular(especificacion, indice)
            resultados.append(resultado)
            self.vista.mostrar_progreso(indice + 1, total, resultado)

        self.vista.mostrar_tabla_estadisticos(resultados)
        self.vista.mostrar_tabla_aceptacion(resultados)
        rutas_graficas = self.vista.generar_graficas(resultados)
        ruta_csv = self.vista.exportar_resumen(resultados)
        self.vista.mostrar_ventana_unica(resultados)
        self.vista.mostrar_cierre(len(rutas_graficas), ruta_csv)
        return tuple(resultados)
