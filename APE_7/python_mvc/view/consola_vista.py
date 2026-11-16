"""Vista de consola y gráficas para la estimación de π con Monte Carlo."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # Permite guardar las gráficas sin abrir una ventana.
import matplotlib.pyplot as plt
import numpy as np


class ConsolaVista:
    """Presenta los resultados en consola y genera las gráficas."""

    def __init__(self, carpeta_graficas: Path | None = None) -> None:
        base = Path(__file__).resolve().parent.parent
        self.carpeta_graficas = Path(carpeta_graficas) if carpeta_graficas else base / "graficas"
        self.carpeta_graficas.mkdir(parents=True, exist_ok=True)

    def mostrar_tabla(self, resultados: list[dict]) -> None:
        print("\nResultados Python - Estimación de π con Monte Carlo")
        print("-" * 78)
        print(f"{'N':>12} | {'π estimado':>12} | {'Valor real':>12} | "
              f"{'Error absoluto':>15} | {'Tiempo (ms)':>12}")
        print("-" * 78)
        for r in resultados:
            print(
                f"{r['n']:>12,d} | {r['pi_estimado']:>12.6f} | {r['valor_real']:>12.6f} | "
                f"{r['error_absoluto']:>15.8f} | {r['tiempo_ms']:>12.3f}"
            )
        print("-" * 78)
        print(f"Valor real de π: {resultados[0]['valor_real']:.10f}")

    def generar_graficas(self, resultados: list[dict]) -> None:
        """Genera la dispersión para N=10000 y la convergencia de π y del error."""
        for resultado in resultados:
            if "puntos_x" in resultado:
                ruta = self._grafica_dispersion(resultado)
                print(f"Gráfica de dispersión guardada en: {ruta}")

        ruta = self._grafica_convergencia(resultados)
        print(f"Gráfica de convergencia guardada en: {ruta}")

    def _grafica_dispersion(self, resultado: dict) -> Path:
        x = np.asarray(resultado["puntos_x"])
        y = np.asarray(resultado["puntos_y"])
        dentro = np.asarray(resultado["dentro_mascara"])

        fig, ax = plt.subplots(figsize=(7, 7))
        ax.scatter(x[dentro], y[dentro], s=2, color="#2ecc71",
                   label=f"Dentro: {int(np.count_nonzero(dentro)):,}")
        ax.scatter(x[~dentro], y[~dentro], s=2, color="#e74c3c",
                   label=f"Fuera: {int(np.count_nonzero(~dentro)):,}")

        # Cuarto de circunferencia x² + y² = 1.
        theta = np.linspace(0.0, np.pi / 2.0, 300)
        ax.plot(np.cos(theta), np.sin(theta), color="#2c3e50", linewidth=1.8,
                label="x² + y² = 1")

        ax.set_xlim(0.0, 1.0)
        ax.set_ylim(0.0, 1.0)
        ax.set_aspect("equal")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title(
            f"Método de Monte Carlo - N = {resultado['n']:,}\n"
            f"π ≈ {resultado['pi_estimado']:.6f}  (real = {resultado['valor_real']:.6f})"
        )
        ax.legend(loc="upper right", fontsize=8, markerscale=4)

        fig.tight_layout()
        ruta = self.carpeta_graficas / f"dispersion_n{resultado['n']}.png"
        fig.savefig(ruta, dpi=150)
        plt.close(fig)
        return ruta

    def _grafica_convergencia(self, resultados: list[dict]) -> Path:
        tamanos = np.array([r["n"] for r in resultados], dtype=float)
        estimados = np.array([r["pi_estimado"] for r in resultados], dtype=float)
        errores = np.array([r["error_absoluto"] for r in resultados], dtype=float)
        pi_real = resultados[0]["valor_real"]

        # Referencia teórica: el error típico de Monte Carlo decrece como 1/sqrt(N).
        referencia = errores[0] * np.sqrt(tamanos[0] / tamanos)

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

        # Panel izquierdo: convergencia del valor estimado hacia π.
        ax1.plot(tamanos, estimados, marker="o", color="#2980b9",
                 label="π estimado")
        ax1.axhline(pi_real, color="#e74c3c", linestyle="--",
                    label=f"π real = {pi_real:.6f}")
        ax1.set_xscale("log")
        ax1.set_xlabel("Número de puntos (N)")
        ax1.set_ylabel("Valor estimado de π")
        ax1.set_title("Convergencia de π al aumentar N")
        ax1.grid(True, which="both", alpha=0.3)
        ax1.legend()

        # Panel derecho: disminución del error absoluto.
        ax2.plot(tamanos, errores, marker="o", color="#27ae60",
                 label="Error absoluto observado")
        ax2.plot(tamanos, referencia, linestyle="--", color="#7f8c8d",
                 label="Referencia ~ 1/√N")
        ax2.set_xscale("log")
        ax2.set_yscale("log")
        ax2.set_xlabel("Número de puntos (N)")
        ax2.set_ylabel("Error absoluto |π real - π estimado|")
        ax2.set_title("Disminución del error al aumentar N")
        ax2.grid(True, which="both", alpha=0.3)
        ax2.legend()

        fig.tight_layout()
        ruta = self.carpeta_graficas / "convergencia_pi_error.png"
        fig.savefig(ruta, dpi=150)
        plt.close(fig)
        return ruta
