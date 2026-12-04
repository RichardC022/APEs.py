"""Punto de entrada de la práctica de transformada inversa en Python."""

from controllers.simulacion_controller import SimulacionController
from models.transformada_model import TransformadaModel
from views.consola_graficas_view import ConsolaGraficasView


def main() -> None:
    """Construye MVC y ejecuta la simulación con N = 10 000 y semilla 42."""
    modelo = TransformadaModel()
    vista = ConsolaGraficasView()
    SimulacionController(modelo, vista).ejecutar()


if __name__ == "__main__":
    main()
