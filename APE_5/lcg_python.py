import argparse

from controller.controlador_lcg import ControladorLCG


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generador Congruencial Lineal (LCG) en Python."
    )
    parser.add_argument(
        "--semilla", type=int, default=12345,
        help="semilla base X(0) (por defecto: 12345)",
    )
    parser.add_argument(
        "--semilla-alterna", type=int, default=67890,
        help="segunda semilla para comparar (por defecto: 67890)",
    )
    parser.add_argument(
        "--n", type=int, default=10000,
        help="cantidad de valores a generar (por defecto: 10000)",
    )
    parser.add_argument(
        "--solo-base", action="store_true",
        help="ejecuta únicamente la semilla base, sin segunda corrida",
    )
    parser.add_argument(
        "--sin-graficas", action="store_true",
        help="no abre ventanas de matplotlib (solo guarda los PNG)",
    )
    args = parser.parse_args()

    app = ControladorLCG(
        cantidad=args.n,
        semilla_base=args.semilla,
        semilla_alterna=args.semilla_alterna,
        mostrar_graficas=not args.sin_graficas,
    )

    if not app.ejecutar(comparar=not args.solo_base):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
