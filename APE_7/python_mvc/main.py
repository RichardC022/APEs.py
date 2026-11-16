"""Punto de entrada de la simulación Monte Carlo en Python."""

import argparse

from controller.simulacion_controller import SimulacionController
from model.montecarlo_model import MonteCarloModel
from view.consola_vista import ConsolaVista


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Estimación de π mediante el método de Monte Carlo (MVC)"
    )
    parser.add_argument(
        "--semilla",
        type=int,
        default=12345,
        help="Semilla fija para reproducibilidad (por defecto: 12345).",
    )
    parser.add_argument(
        "--sin-semilla",
        action="store_true",
        help="Usa una secuencia aleatoria no reproducible.",
    )
    args = parser.parse_args()

    if args.sin_semilla:
        import random

        semilla = random.SystemRandom().randrange(1 << 63)
    else:
        semilla = args.semilla

    modelo = MonteCarloModel(semilla=semilla)
    vista = ConsolaVista()
    controlador = SimulacionController(modelo, vista)
    controlador.ejecutar()


if __name__ == "__main__":
    main()
