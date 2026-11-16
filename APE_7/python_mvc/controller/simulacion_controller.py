"""Controlador que orquesta el modelo y la vista."""

from __future__ import annotations

import csv
from pathlib import Path

from model.montecarlo_model import MonteCarloModel
from view.consola_vista import ConsolaVista


class SimulacionController:
    """Ejecuta los tamaños de muestra y coordina modelo, vista y CSV."""

    TAMANOS = (1000, 10000, 100000, 1000000)

    def __init__(
        self,
        modelo: MonteCarloModel,
        vista: ConsolaVista,
        ruta_csv: Path | None = None,
    ) -> None:
        self.modelo = modelo
        self.vista = vista
        base = Path(__file__).resolve().parent.parent
        self.ruta_csv = Path(ruta_csv) if ruta_csv else base / "resultados_python.csv"

    def ejecutar(self, tamanos: tuple[int, ...] = TAMANOS) -> list[dict]:
        resultados = []
        for n in tamanos:
            # Solo se guardan los puntos de N=10000 para la gráfica de dispersión.
            resultados.append(self.modelo.simular(n, guardar_puntos=(n == 10000)))

        self.vista.mostrar_tabla(resultados)
        self.vista.generar_graficas(resultados)
        self._exportar_csv(resultados)
        return resultados

    def _exportar_csv(self, resultados: list[dict]) -> None:
        with self.ruta_csv.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(
                ["n", "pi_estimado", "valor_real", "error_absoluto", "tiempo_ms", "dentro"]
            )
            for r in resultados:
                escritor.writerow([
                    r["n"],
                    f"{r['pi_estimado']:.10f}",
                    f"{r['valor_real']:.10f}",
                    f"{r['error_absoluto']:.10f}",
                    f"{r['tiempo_ms']:.3f}",
                    r["dentro"],
                ])
        print(f"\nResultados exportados a: {self.ruta_csv}")
