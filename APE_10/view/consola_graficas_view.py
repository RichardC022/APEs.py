"""Vista de consola y gráficas: solo presentación de datos ya calculados."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from model.estadisticas import ResultadoDistribucion

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)


class ConsolaGraficasView:
    """Imprime tablas pandas, guarda los nueve PNG y exporta el resumen CSV."""

    def __init__(self, carpeta_resultados: Path | None = None) -> None:
        """Prepara la carpeta de salida ``APE_10/resultados``."""
        base = Path(__file__).resolve().parent.parent
        self.carpeta_resultados = (
            Path(carpeta_resultados) if carpeta_resultados else base / "resultados"
        )
        self.carpeta_resultados.mkdir(parents=True, exist_ok=True)

    def mostrar_encabezado(self) -> None:
        """Presenta el título general de la práctica."""
        print("=" * 78)
        print("ANÁLISIS DE 9 DISTRIBUCIONES CON ACEPTACIÓN-RECHAZO")
        print("N = 10 000 muestras aceptadas | semilla = 42 | referencia = 50 %")
        print("=" * 78)

    def mostrar_progreso(
        self,
        numero: int,
        total: int,
        resultado: ResultadoDistribucion,
    ) -> None:
        """Informa el avance de cada simulación concluida."""
        print(
            f"[{numero:>2}/{total}] {resultado.nombre:<12} "
            f"aceptados={len(resultado.valores):,} | "
            f"intentos={resultado.intentos:,} | "
            f"tasa={resultado.tasa_aceptacion_pct:.2f} %"
        )

    def mostrar_tabla_estadisticos(
        self, resultados: Sequence[ResultadoDistribucion]
    ) -> None:
        """Muestra la comparación de media, varianza y desviación estándar."""
        print("\n" + "-" * 78)
        print("TABLA 1. Estadísticos experimentales frente a los teóricos")
        print("-" * 78)
        filas = [{
            "Distribución": r.nombre,
            "Parámetros": r.parametros,
            "Media exp.": r.media_experimental,
            "Media teó.": r.media_teorica,
            "Err. media %": self._error(r.error_media_pct),
            "Var. exp.": r.varianza_experimental,
            "Var. teó.": r.varianza_teorica,
            "Err. var. %": self._error(r.error_varianza_pct),
            "Desv. exp.": r.desviacion_experimental,
            "Desv. teó.": r.desviacion_teorica,
            "Err. desv. %": self._error(r.error_desviacion_pct),
        } for r in resultados]
        print(self._tabla(filas))

    def mostrar_tabla_aceptacion(
        self, resultados: Sequence[ResultadoDistribucion]
    ) -> None:
        """Muestra la tasa experimental, la eficiencia teórica y la referencia 50 %."""
        print("\n" + "-" * 78)
        print("TABLA 2. Aceptación-Rechazo: tasa experimental frente al 50 %")
        print("-" * 78)
        filas = [{
            "Distribución": r.nombre,
            "Tipo": r.tipo,
            "M = máx f(x)": r.max_densidad,
            "Intentos": r.intentos,
            "Tasa exp. %": r.tasa_aceptacion_pct,
            "Efic. teó. AR %": r.eficiencia_teorica_pct,
            "Referencia %": r.referencia_eficiencia_pct,
            "Dif. vs 50 (pp)": r.diferencia_referencia_pp,
        } for r in resultados]
        print(self._tabla(filas))
        print(
            "\nNota: la eficiencia teórica del envolvente se calcula como "
            "masa del dominio / (M × ancho). Las diferencias frente al 50 % "
            "son puntos porcentuales (pp)."
        )

    def generar_graficas(
        self, resultados: Sequence[ResultadoDistribucion]
    ) -> list[Path]:
        """Genera y guarda un PNG individual por cada distribución."""
        rutas: list[Path] = []
        print("\nGenerando gráficas individuales...")
        for indice, resultado in enumerate(resultados, start=1):
            fig, ax = plt.subplots(figsize=(8.0, 5.0))
            self._dibujar_distribucion(ax, resultado)
            fig.tight_layout()
            ruta = self.carpeta_resultados / f"{indice:02d}_{resultado.slug}.png"
            fig.savefig(ruta, dpi=150)
            plt.close(fig)
            rutas.append(ruta)
            print(f"  Gráfica guardada en: {ruta}")
        return rutas

    def mostrar_ventana_unica(
        self, resultados: Sequence[ResultadoDistribucion]
    ) -> None:
        """Muestra las nueve gráficas juntas en una sola ventana de matplotlib."""
        fig, ejes = plt.subplots(3, 3, figsize=(18.0, 11.0))
        ejes_planos = ejes.ravel()

        for ax, resultado in zip(ejes_planos, resultados):
            self._dibujar_distribucion(ax, resultado)
            # Título compacto para que las nueve gráficas no se solapen.
            ax.set_title(
                f"{resultado.nombre} ({resultado.parametros})\n"
                f"aceptación = {resultado.tasa_aceptacion_pct:.2f} %",
                fontsize=10,
            )
            ax.set_xlabel("x", fontsize=9)
            ax.set_ylabel("Densidad / Probabilidad", fontsize=9)
            ax.legend(fontsize=7, loc="best")

        fig.suptitle(
            "9 distribuciones con Aceptación-Rechazo - "
            "N = 10 000 muestras aceptadas por distribución",
            fontsize=14,
        )
        fig.tight_layout(rect=[0.0, 0.0, 1.0, 0.96])

        backend = matplotlib.get_backend().lower()
        sin_ventana = {"agg", "pdf", "ps", "svg", "cairo", "template", "pgf"}
        if backend in sin_ventana or "inline" in backend:
            plt.close(fig)
            print(
                "\nBackend no interactivo detectado: el panel de 9 gráficas "
                "no se puede mostrar en pantalla, pero los PNG individuales "
                "ya están guardados."
            )
        else:
            print("\nMostrando las 9 gráficas en una sola ventana...")
            plt.show()

    def exportar_resumen(
        self,
        resultados: Sequence[ResultadoDistribucion],
        ruta: Path | None = None,
    ) -> Path:
        """Exporta la tabla final completa a CSV y devuelve la ruta escrita."""
        destino = Path(ruta) if ruta else self.carpeta_resultados / "resumen_distribuciones.csv"
        filas = [{
            "distribucion": r.nombre,
            "parametros": r.parametros,
            "tipo": r.tipo,
            "dominio_inferior": r.dominio[0],
            "dominio_superior": r.dominio[1],
            "max_densidad": r.max_densidad,
            "n_aceptados": len(r.valores),
            "intentos": r.intentos,
            "tasa_aceptacion_pct": r.tasa_aceptacion_pct,
            "eficiencia_teorica_pct": r.eficiencia_teorica_pct,
            "referencia_pct": r.referencia_eficiencia_pct,
            "diferencia_vs_50_pp": r.diferencia_referencia_pp,
            "media_experimental": r.media_experimental,
            "media_teorica": r.media_teorica,
            "error_media_pct": r.error_media_pct,
            "varianza_experimental": r.varianza_experimental,
            "varianza_teorica": r.varianza_teorica,
            "error_varianza_pct": r.error_varianza_pct,
            "desviacion_experimental": r.desviacion_experimental,
            "desviacion_teorica": r.desviacion_teorica,
            "error_desviacion_pct": r.error_desviacion_pct,
        } for r in resultados]
        pd.DataFrame(filas).to_csv(destino, index=False, encoding="utf-8-sig")
        print(f"\nResumen exportado en: {destino}")
        return destino

    def mostrar_cierre(self, cantidad_graficas: int, ruta_csv: Path) -> None:
        """Muestra el resumen final de archivos generados."""
        print("\n" + "=" * 78)
        print(
            f"Proceso terminado: {cantidad_graficas} gráficas PNG y "
            f"1 archivo CSV en {self.carpeta_resultados}"
        )
        print(f"Resumen: {ruta_csv}")
        print("=" * 78)

    def _dibujar_distribucion(
        self, ax: plt.Axes, resultado: ResultadoDistribucion
    ) -> None:
        """Dibuja histograma, curva teórica y medias experimental y teórica."""
        if resultado.tipo == "discreta":
            self._dibujar_discreta(ax, resultado)
        else:
            self._dibujar_continua(ax, resultado)

        ax.axvline(
            resultado.media_experimental,
            color="#e74c3c",
            linestyle="--",
            linewidth=2,
            label=f"Media experimental = {resultado.media_experimental:.4f}",
        )
        ax.axvline(
            resultado.media_teorica,
            color="#2c3e50",
            linestyle=":",
            linewidth=2,
            label=f"Media teórica = {resultado.media_teorica:.4f}",
        )
        ax.set_xlabel("x")
        ax.set_ylabel("Densidad / Probabilidad")
        ax.set_title(
            f"{resultado.nombre} ({resultado.parametros}) - "
            f"N = {len(resultado.valores):,}, aceptación = "
            f"{resultado.tasa_aceptacion_pct:.2f} %"
        )
        ax.grid(alpha=0.25)
        ax.legend(fontsize=8)

    @staticmethod
    def _dibujar_continua(
        ax: plt.Axes, resultado: ResultadoDistribucion
    ) -> None:
        """Histograma normalizado y PDF teórica de una distribución continua."""
        ax.hist(
            resultado.valores,
            bins=60,
            density=True,
            color="#3498db",
            edgecolor="white",
            alpha=0.80,
            label="Histograma normalizado",
        )
        ax.plot(
            resultado.curva_x,
            resultado.curva_y,
            color="#c0392b",
            linewidth=2.2,
            label="PDF teórica f(x)",
        )
        ax.set_xlim(*resultado.dominio)

    @staticmethod
    def _dibujar_discreta(
        ax: plt.Axes, resultado: ResultadoDistribucion
    ) -> None:
        """Histograma normalizado y PMF teórica de una distribución discreta."""
        inicio = float(resultado.curva_x[0])
        fin = float(resultado.curva_x[-1])
        bordes = np.arange(inicio - 0.5, fin + 1.5, 1.0)
        ax.hist(
            resultado.valores,
            bins=bordes,
            density=True,
            color="#2ecc71",
            edgecolor="white",
            alpha=0.80,
            label="Histograma normalizado",
        )
        ax.stem(
            resultado.curva_x,
            resultado.curva_y,
            linefmt="#8e44ad",
            markerfmt="o",
            basefmt=" ",
            label="PMF teórica p(x)",
        )
        ax.set_xlim(inicio - 1.0, fin + 1.0)
        ax.set_xticks(resultado.curva_x)

    @staticmethod
    def _error(valor: float) -> str:
        """Formatea un error porcentual y muestra N/A cuando no está definido."""
        return f"{valor:.6f}" if np.isfinite(valor) else "N/A"

    @staticmethod
    def _tabla(filas: list[dict[str, object]]) -> str:
        """Convierte filas ya calculadas en una tabla pandas formateada."""
        return pd.DataFrame(filas).to_string(
            index=False,
            justify="center",
            float_format=lambda valor: f"{valor:.6f}",
        )
