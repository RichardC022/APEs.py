"""Punto de entrada: validacion estadistica del LCG (arquitectura MVC)."""

import argparse

from controlador.validacion_controller import ejecutar_validacion


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validacion Chi-cuadrado y Kolmogorov-Smirnov del LCG"
    )
    parser.add_argument("--n", type=int, default=10_000, help="tamano de muestra")
    parser.add_argument("--k", type=int, default=10, help="numero de intervalos")
    parser.add_argument("--alfa", type=float, default=0.05, help="nivel de significancia")
    args = parser.parse_args()

    ejecutar_validacion(n=args.n, k=args.k, alfa=args.alfa)


if __name__ == "__main__":
    main()
