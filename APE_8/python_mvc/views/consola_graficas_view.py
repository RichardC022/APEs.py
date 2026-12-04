"""Vista de consola y gráficas de la práctica de transformada inversa."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from models.transformada_model import ResumenUniforme, ResultadoTasa

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", None)


class ConsolaGraficasView:
    """Presenta resultados en consola, guarda PNG y abre las gráficas."""

    def __init__(self, carpeta_resultados: Path | None = None) -> None:
        """Prepara la carpeta de salida ``python_mvc/resultados``."""
        base = Path(__file__).resolve().parent.parent
        self.carpeta_resultados = (
            Path(carpeta_resultados) if carpeta_resultados else base / "resultados"
        )
        self.carpeta_resultados.mkdir(parents=True, exist_ok=True)

    def mostrar_encabezado(self, numero: int, titulo: str) -> None:
        """Imprime el rótulo de uno de los cinco experimentos."""
        print(f"\n=== Experimento {numero}: {titulo} ===")

    def mostrar_uniformes(
        self,
        primeros: np.ndarray,
        resumen: ResumenUniforme,
        total: int,
        semilla: int,
    ) -> None:
        """Muestra los primeros 10 uniformes y la tabla de sus estadísticos."""
        print(f"N = {total:,} | semilla = {semilla}")
        self._mostrar_primeros(primeros, "U")
        print("\nEstadísticos de la muestra uniforme U(0, 1):")
        print(self._tabla([{
            "Media exp.": resumen.media_experimental,
            "Media teórica": resumen.media_teorica,
            "Error media (%)": resumen.error_media_pct,
            "Var. exp.": resumen.varianza_experimental,
            "Var. teórica": resumen.varianza_teorica,
            "Error var. (%)": resumen.error_varianza_pct,
        }]))

    def mostrar_resultado_tasa(self, resultado: ResultadoTasa) -> None:
        """Muestra los primeros 10 exponenciales y el resumen de una tasa."""
        self._mostrar_primeros(resultado.valores[:10], f"X (λ = {resultado.lam:g})")
        print(f"Estadísticos para λ = {resultado.lam:g}:")
        print(self._tabla([{
            "λ": resultado.lam,
            "Media exp.": resultado.media_experimental,
            "Media teórica": resultado.media_teorica,
            "Error media (%)": resultado.error_media_pct,
            "Var. exp.": resultado.varianza_experimental,
            "Var. teórica": resultado.varianza_teorica,
            "Error var. (%)": resultado.error_varianza_pct,
        }]))

    def mostrar_tabla_comparativa(
        self, resultados: Sequence[ResultadoTasa]
    ) -> None:
        """Muestra en una tabla la comparación teórica vs. experimental."""
        print("\nComparación de las tres tasas (valores teóricos y experimentales):")
        filas = [{
            "λ": r.lam,
            "Media exp.": r.media_experimental,
            "Media teórica": r.media_teorica,
            "Error media (%)": r.error_media_pct,
            "Var. exp.": r.varianza_experimental,
            "Var. teórica": r.varianza_teorica,
            "Error var. (%)": r.error_varianza_pct,
        } for r in resultados]
        print(self._tabla(filas))

    def generar_graficas(
        self,
        uniformes: np.ndarray,
        resultados: Sequence[ResultadoTasa],
        curva_uniforme: tuple[np.ndarray, np.ndarray],
        curvas_exponenciales: Sequence[tuple[np.ndarray, np.ndarray]],
    ) -> list[Path]:
        """Guarda tres PNG y abre una única ventana con las cinco gráficas."""
        rutas = [
            self._grafica_uniforme(uniformes, curva_uniforme),
            self._grafica_exponencial(resultados[0], curvas_exponenciales[0]),
            self._grafica_comparativa(resultados, curvas_exponenciales),
        ]
        self._mostrar_ventana_unica(
            uniformes, resultados, curva_uniforme, curvas_exponenciales
        )
        return rutas

    def _grafica_uniforme(
        self,
        uniformes: np.ndarray,
        curva: tuple[np.ndarray, np.ndarray],
    ) -> Path:
        """Guarda el histograma de U como PNG."""
        fig, ax = plt.subplots(figsize=(7, 4.5))
        self._dibujar_uniforme(ax, uniformes, curva)
        return self._guardar(fig, "histograma_uniforme.png")

    def _grafica_exponencial(
        self,
        resultado: ResultadoTasa,
        curva: tuple[np.ndarray, np.ndarray],
    ) -> Path:
        """Guarda el histograma de X(λ=0.5) como PNG."""
        fig, ax = plt.subplots(figsize=(7, 4.5))
        self._dibujar_exponencial(ax, resultado, curva)
        return self._guardar(fig, "histograma_x_lambda_0.5.png")

    def _grafica_comparativa(
        self,
        resultados: Sequence[ResultadoTasa],
        curvas: Sequence[tuple[np.ndarray, np.ndarray]],
    ) -> Path:
        """Guarda la comparativa de las tres tasas como PNG."""
        fig, ejes = plt.subplots(1, len(resultados), figsize=(14, 4.5),
                                 sharey=True)
        for ax, resultado, curva in zip(ejes, resultados, curvas):
            self._dibujar_comparativa(ax, resultado, curva)
        ejes[0].set_ylabel("Densidad")
        fig.suptitle("Distribución exponencial según la tasa λ")
        fig.tight_layout(rect=[0.0, 0.0, 1.0, 0.94])
        return self._guardar(fig, "comparativa_lambdas.png", ajustar=False)

    def _mostrar_ventana_unica(
        self,
        uniformes: np.ndarray,
        resultados: Sequence[ResultadoTasa],
        curva_uniforme: tuple[np.ndarray, np.ndarray],
        curvas_exponenciales: Sequence[tuple[np.ndarray, np.ndarray]],
    ) -> None:
        """Muestra en una sola ventana los cinco gráficos de la práctica."""
        fig = plt.figure(figsize=(15, 8))
        cuadricula = fig.add_gridspec(2, 6, hspace=0.35, wspace=0.3)
        self._dibujar_uniforme(
            fig.add_subplot(cuadricula[0, :3]), uniformes, curva_uniforme
        )
        self._dibujar_exponencial(
            fig.add_subplot(cuadricula[0, 3:]),
            resultados[0],
            curvas_exponenciales[0],
        )
        ejes = [fig.add_subplot(cuadricula[1, inicio:fin])
                for inicio, fin in ((0, 2), (2, 4), (4, 6))]
        for ax, resultado, curva in zip(ejes, resultados, curvas_exponenciales):
            self._dibujar_comparativa(ax, resultado, curva)
        ejes[0].set_ylabel("Densidad")
        fig.suptitle("Transformada inversa: uniformes y exponenciales", fontsize=14)
        fig.subplots_adjust(top=0.92)
        if matplotlib.get_backend().lower() == "agg":
            plt.close(fig)
        else:
            plt.show()

    def _dibujar_uniforme(
        self,
        ax: plt.Axes,
        uniformes: np.ndarray,
        curva: tuple[np.ndarray, np.ndarray],
    ) -> None:
        """Dibuja el histograma normalizado de U con la recta f(u) = 1."""
        u, densidad = curva
        ax.hist(uniformes, bins=50, density=True, color="#3498db",
                edgecolor="white", alpha=0.85, label="Histograma de U")
        ax.plot(u, densidad, color="#e74c3c", linewidth=2, label="f(u) = 1")
        ax.set_xlim(0.0, 1.0)
        ax.set_xlabel("u")
        ax.set_ylabel("Densidad")
        ax.set_title("Uniforme continua U(0, 1) - N = 10 000, semilla 42")
        ax.legend()
        ax.grid(alpha=0.25)

    def _dibujar_exponencial(
        self,
        ax: plt.Axes,
        resultado: ResultadoTasa,
        curva: tuple[np.ndarray, np.ndarray],
    ) -> None:
        """Dibuja el histograma de X y su densidad teórica para una tasa."""
        x, densidad = curva
        ax.hist(resultado.valores, bins=60, density=True, color="#2ecc71",
                edgecolor="white", alpha=0.85, label="Histograma de X")
        ax.plot(x, densidad, color="#c0392b", linewidth=2,
                label=f"f(x) = {resultado.lam:g}·e^(-{resultado.lam:g}x)")
        ax.set_xlim(0.0, float(x[-1]))
        ax.set_xlabel("x")
        ax.set_ylabel("Densidad")
        ax.set_title(f"Transformada inversa - λ = {resultado.lam:g}")
        ax.legend()
        ax.grid(alpha=0.25)

    def _dibujar_comparativa(
        self,
        ax: plt.Axes,
        resultado: ResultadoTasa,
        curva: tuple[np.ndarray, np.ndarray],
    ) -> None:
        """Dibuja el histograma y la densidad teórica de una tasa λ."""
        x, densidad = curva
        ax.hist(resultado.valores, bins=50, density=True, color="#2980b9",
                edgecolor="white", alpha=0.85)
        ax.plot(x, densidad, color="#e67e22", linewidth=2,
                label=f"λ = {resultado.lam:g}")
        ax.set_xlim(0.0, float(x[-1]))
        ax.set_xlabel("x")
        ax.set_title(f"λ = {resultado.lam:g}")
        ax.legend()
        ax.grid(alpha=0.25)

    def _mostrar_primeros(self, valores: np.ndarray, nombre: str) -> None:
        """Imprime los primeros diez valores de una muestra."""
        print(f"Primeros 10 valores generados ({nombre}):")
        for indice, valor in enumerate(valores[:10], start=1):
            print(f"  {nombre}[{indice:>2}] = {valor:.10f}")

    @staticmethod
    def _tabla(filas: list[dict[str, float]]) -> str:
        """Convierte las filas ya calculadas en una tabla pandas formateada."""
        return pd.DataFrame(filas).to_string(
            index=False, float_format=lambda valor: f"{valor:.6f}"
        )

    def _guardar(
        self, fig: plt.Figure, nombre: str, ajustar: bool = True
    ) -> Path:
        """Ajusta, guarda y cierra una figura; devuelve la ruta del PNG."""
        if ajustar:
            fig.tight_layout()
        ruta = self.carpeta_resultados / nombre
        fig.savefig(ruta, dpi=150)
        plt.close(fig)
        print(f"Gráfica guardada en: {ruta}")
        return ruta
