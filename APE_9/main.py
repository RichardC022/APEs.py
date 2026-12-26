"""Punto de entrada: menú para ejecutar simulaciones de aceptación-rechazo."""

from __future__ import annotations

from controller import SimulacionController
from model import AceptacionRechazoModel
from view import ConsolaVista


def mostrar_menu() -> None:
    print("\n=== Método de Aceptación-Rechazo de Von Neumann ===")
    print("1) Ejecutar simulación Principal: f(x) = 2x")
    print("2) Ejecutar simulación Complementaria: f(x) = 3x^2")
    print("3) Salir")


def main() -> None:
    modelo = AceptacionRechazoModel(semilla=42)
    vista = ConsolaVista()
    controlador = SimulacionController(modelo, vista)

    opciones = {
        "1": "principal",
        "2": "complementaria",
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "3":
            print("Saliendo...")
            break

        clave = opciones.get(opcion)
        if clave is None:
            print("Opción no válida. Intente con 1, 2 o 3.")
            continue

        try:
            controlador.ejecutar(clave)
        except Exception as exc:
            print(f"[Error] Ocurrió un problema durante la simulación: {exc}")


if __name__ == "__main__":
    main()
