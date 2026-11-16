"""Punto de entrada: benchmark comparativo Python vs Java."""

import argparse

from controlador.benchmark_controller import ejecutar_benchmark
from vista.consola import mostrar_benchmark


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Benchmark Python vs Java para LCG, Chi2 y KS"
    )
    parser.add_argument(
        "--repeticiones",
        type=int,
        default=3,
        help="repeticiones por tamano de muestra (se usa la mediana)",
    )
    args = parser.parse_args()

    tabla, _ = ejecutar_benchmark(repeticiones=args.repeticiones)
    mostrar_benchmark(tabla)
    print("\nTabla guardada en resultados/benchmark_comparativo.csv")


if __name__ == "__main__":
    main()
