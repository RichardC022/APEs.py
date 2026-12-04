"""Punto de entrada de la práctica de las 9 distribuciones con Aceptación-Rechazo."""

from controller.simulacion_controller import SimulacionController
from model.modelo import ModeloDistribuciones
from view.consola_graficas_view import ConsolaGraficasView


def main() -> None:
    """Construye el MVC y ejecuta las simulaciones con N = 10 000 y semilla 42."""
    modelo = ModeloDistribuciones(n=10_000, semilla=42)
    vista = ConsolaGraficasView()
    SimulacionController(modelo, vista).ejecutar()


if __name__ == "__main__":
    main()
