"""Vista: salida en consola y visualización gráfica con Matplotlib."""

from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

from model import Distribucion, ResultadoSimulacion


class ConsolaVista:
    """Muestra tablas y gráficas de los resultados de simulación."""

    def mostrar_tabla(
        self, distribucion: Distribucion, resultados: list[ResultadoSimulacion]
    ) -> None:
        """Imprime una tabla formateada con los resultados por tamaño N."""
        print()
        print(f"Distribución: {distribucion.nombre}")
        print(f"Eficiencia teórica: {distribucion.eficiencia_teorica:.2f}%")
        print("-" * 86)
        print(
            f"{'N (Candidatos)':>15} {'Aceptados':>12} {'Rechazados':>12} "
            f"{'Eficiencia Exp. (%)':>20} {'Eficiencia Teórica (%)':>24}"
        )
        print("-" * 86)
        for r in resultados:
            print(
                f"{r.n:>15,d} {r.total_aceptados:>12,d} {r.total_rechazados:>12,d} "
                f"{r.eficiencia_experimental:>20.2f} {distribucion.eficiencia_teorica:>24.2f}"
            )
        print("-" * 86)

    def mostrar_graficas(
        self, distribucion: Distribucion, resultados: list[ResultadoSimulacion]
    ) -> None:
        """Muestra histogramas y gráficos de aceptación/rechazo en una sola ventana."""
        n_cols = len(resultados)
        fig, axes = plt.subplots(
            2, n_cols, figsize=(5 * n_cols, 8), constrained_layout=True
        )

        # Asegurar que axes sea indexable como [fila, columna]
        if n_cols == 1:
            axes = np.array([[axes[0]], [axes[1]]])

        x_curva = np.linspace(distribucion.dominio[0], distribucion.dominio[1], 400)
        y_curva = distribucion.f(x_curva)
        y_envolvente = distribucion.m * distribucion.g(x_curva)

        for i, r in enumerate(resultados):
            ax_hist = axes[0, i]
            ax_scatter = axes[1, i]

            # Fila superior: histograma normalizado + curva teórica f(x)
            ax_hist.hist(
                r.aceptados,
                bins=40,
                density=True,
                alpha=0.65,
                color="#4C72B0",
                edgecolor="white",
                label="Muestras aceptadas",
            )
            ax_hist.plot(x_curva, y_curva, "r-", linewidth=2, label=distribucion.etiqueta_f)
            ax_hist.set_title(f"N = {r.n:,} | Histograma normalizado")
            ax_hist.set_xlabel("x")
            ax_hist.set_ylabel("Densidad")
            ax_hist.set_xlim(distribucion.dominio)
            ax_hist.legend(loc="best", fontsize=8)
            ax_hist.grid(alpha=0.25)

            # Fila inferior: scatter aceptados/rechazados bajo la envolvente
            # Para legibilidad, limitar puntos graficados si N es grande
            max_puntos = 3000
            if r.n > max_puntos:
                idx = np.random.default_rng(0).choice(r.n, size=max_puntos, replace=False)
                # reconstruimos máscaras a partir de subconjunto
                # Usamos directamente los conjuntos aceptados/rechazados muestreados
                acc_x, acc_u = self._muestrear_pares(r.aceptados, r.aceptados_u, max_puntos // 2)
                rej_x, rej_u = self._muestrear_pares(r.rechazados_x, r.rechazados_u, max_puntos // 2)
            else:
                acc_x, acc_u = r.aceptados, r.aceptados_u
                rej_x, rej_u = r.rechazados_x, r.rechazados_u

            # Escalar U al espacio de la envolvente: y = U * M * g(X)
            acc_y = acc_u * distribucion.m * distribucion.g(acc_x)
            rej_y = rej_u * distribucion.m * distribucion.g(rej_x)

            ax_scatter.scatter(
                rej_x, rej_y, s=6, alpha=0.35, color="#E74C3C", label="Rechazados"
            )
            ax_scatter.scatter(
                acc_x, acc_y, s=6, alpha=0.45, color="#2ECC71", label="Aceptados"
            )
            ax_scatter.plot(
                x_curva, y_envolvente, "k--", linewidth=1.5, label="Envolvente M·g(x)"
            )
            ax_scatter.plot(x_curva, y_curva, "b-", linewidth=2, label=distribucion.etiqueta_f)
            ax_scatter.set_title(
                f"N = {r.n:,} | Aceptación-Rechazo (E={r.eficiencia_experimental:.2f}%)"
            )
            ax_scatter.set_xlabel("x")
            ax_scatter.set_ylabel("u · M · g(x)")
            ax_scatter.set_xlim(distribucion.dominio)
            ax_scatter.set_ylim(0, distribucion.m * 1.05)
            ax_scatter.legend(loc="best", fontsize=7, markerscale=2)
            ax_scatter.grid(alpha=0.25)

        fig.suptitle(
            f"Método de Aceptación-Rechazo de Von Neumann — {distribucion.nombre}",
            fontsize=13,
            fontweight="bold",
        )
        plt.show()

    @staticmethod
    def _muestrear_pares(
        x: np.ndarray, u: np.ndarray, max_puntos: int
    ) -> tuple[np.ndarray, np.ndarray]:
        """Toma una muestra aleatoria de pares (x,u) para no saturar el gráfico."""
        if x.size <= max_puntos:
            return x, u
        rng = np.random.default_rng(0)
        idx = rng.choice(x.size, size=max_puntos, replace=False)
        return x[idx], u[idx]

    @staticmethod
    def mostrar_mensaje(mensaje: str) -> None:
        """Imprime un mensaje informativo."""
        print(mensaje)

    @staticmethod
    def mostrar_error(mensaje: str) -> None:
        """Imprime un mensaje de error."""
        print(f"[Error] {mensaje}")
