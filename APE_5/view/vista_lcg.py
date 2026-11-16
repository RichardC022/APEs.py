import os
from pathlib import Path

import matplotlib

# Sin pantalla (servidores o terminales sin entorno gráfico) se guardan las
# figuras en disco y plt.show() no bloquea.
if os.name != "nt" and not os.environ.get("DISPLAY"):
    matplotlib.use("Agg")

import matplotlib.pyplot as plt

from model.registro_lcg import RegistroLCG


class VistaLCG:
    """Vista de consola y generación de gráficas."""

    def __init__(self, dir_graficas: str | Path):
        self.dir_graficas = Path(dir_graficas)
        self.dir_graficas.mkdir(parents=True, exist_ok=True)

    def mostrar_encabezado(
        self, cantidad: int, semilla_base: int, semilla_alterna: int
    ) -> None:
        print("=" * 78)
        print("   GENERADOR CONGRUENCIAL LINEAL (LCG)")
        print("=" * 78)
        print("   X(n+1) = (a * X(n) + c) mod m")
        print("   U(n)   = X(n) / m")
        print("   a = 1664525, c = 1013904223, m = 2^32")
        print(f"   Valores por corrida: {cantidad}")
        print(f"   Semilla base: {semilla_base} | Semilla alterna: {semilla_alterna}")
        print("=" * 78)

    def mostrar_resumen(
        self, semilla: int, ruta_csv: Path, analisis: dict, primeras: int = 10
    ) -> None:
        print(f"\n--- Corrida con semilla X(0) = {semilla} ---")
        print(f"CSV generado: {ruta_csv}")

        print(f"\nPrimeras {primeras} observaciones:")
        print(f"{'n':>4} {'X(n)':>12} {'U(n)':>16}")
        print("-" * 36)
        for registro in analisis["registros"][:primeras]:
            print(f"{registro.n:>4} {registro.x:>12} {registro.u:>16.10f}")

        est = analisis["estadisticas"]
        print("\nEstadísticas de U(n):")
        print(f"  media      = {est['media']:.10f}  (teórica 0.5)")
        print(f"  varianza   = {est['varianza']:.10f}  (teórica 1/12 = 0.0833333333)")
        print(f"  desviación = {est['desviacion']:.10f}")
        print(f"  mínimo     = {est['minimo']:.10f}")
        print(f"  máximo     = {est['maximo']:.10f}")

        uni = analisis["uniformidad"]
        print("\nPrueba chi-cuadrado de uniformidad:")
        print(f"  bins       = {uni['bins']}")
        print(f"  chi²       = {uni['chi2']:.6f}")
        print(f"  gl         = {uni['gl']}")
        print(f"  crítico    = {uni['valor_critico']:.6f} (α = 0.05)")
        print(f"  resultado  = {'NO se rechaza H0 (uniforme)' if uni['pasa'] else 'se rechaza H0'}")

        hull = analisis["hull_dobell"]
        print("\nCondiciones de Hull-Dobell:")
        print(f"  mcd(c, m) = {hull['mcd_c_m']} -> coprimos: {hull['coprimos_c_m']}")
        print(
            "  (a-1) divisible por factores primos de m: "
            f"{hull['a_menos_1_divisible_factores']}"
        )
        print(
            "  condición de múltiplo de 4: "
            f"{hull['condicion_multiplo_4']}"
        )
        print(f"  período completo teórico: {hull['periodo_completo']}")

        repeticion = analisis["repeticion"]
        if repeticion is None:
            print(
                "\nPeríodo observado: no se repitió ningún X(n) dentro de los "
                f"{est['n']} valores generados."
            )
        else:
            print(
                "\nPeríodo observado: X = "
                f"{repeticion['valor']} se repitió en n = "
                f"{repeticion['primera_posicion']} y n = "
                f"{repeticion['segunda_posicion']}."
            )

    def graficar_secuencia(
        self, registros: list[RegistroLCG], semilla: int
    ) -> Path:
        ns = [registro.n for registro in registros]
        us = [registro.u for registro in registros]

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

        ax1.scatter(ns, us, s=1, alpha=0.45, color="tab:blue")
        ax1.set_title(f"Secuencia U(n) vs n (semilla {semilla})")
        ax1.set_xlabel("n")
        ax1.set_ylabel("U(n)")
        ax1.set_ylim(0, 1)
        ax1.grid(True, alpha=0.3)

        ax2.hist(
            us,
            bins=30,
            density=True,
            color="tab:blue",
            alpha=0.75,
            edgecolor="black",
            linewidth=0.3,
        )
        ax2.axhline(1.0, color="tab:red", linestyle="--", label="Uniforme(0, 1)")
        ax2.set_title("Histograma de U(n)")
        ax2.set_xlabel("U(n)")
        ax2.set_ylabel("Densidad")
        ax2.set_xlim(0, 1)
        ax2.legend()
        ax2.grid(True, alpha=0.3)

        fig.tight_layout()
        ruta = self.dir_graficas / f"secuencia_semilla_{semilla}.png"
        fig.savefig(ruta, dpi=150)
        plt.show()
        plt.close(fig)
        return ruta

    def mostrar_comparacion(
        self, semilla1: int, semilla2: int, comparacion: dict
    ) -> None:
        print("\n" + "=" * 78)
        print(f"COMPARACIÓN ESTADÍSTICA: semilla {semilla1} vs semilla {semilla2}")
        print("=" * 78)
        print(f"  observaciones comparadas = {comparacion['n_comparado']}")
        print(f"  media semilla {semilla1:<6} = {comparacion['media_1']:.10f}")
        print(f"  media semilla {semilla2:<6} = {comparacion['media_2']:.10f}")
        print(f"  diferencia de medias     = {comparacion['diferencia_medias']:+.10f}")
        print(
            "  máxima diferencia |U1-U2| = "
            f"{comparacion['max_diferencia_absoluta']:.10f}"
        )
        print(f"  estadístico KS (D)       = {comparacion['ks_d']:.10f}")
        print(f"  correlación Pearson      = {comparacion['correlacion']:+.10f}")

    def graficar_comparacion(
        self,
        registros1: list[RegistroLCG],
        registros2: list[RegistroLCG],
        semilla1: int,
        semilla2: int,
    ) -> Path:
        ns = [registro.n for registro in registros1]
        us1 = [registro.u for registro in registros1]
        us2 = [registro.u for registro in registros2]
        n = min(len(us1), len(us2))
        diferencias = [us1[i] - us2[i] for i in range(n)]

        fig, ejes = plt.subplots(2, 2, figsize=(13, 9))
        ax1, ax2, ax3, ax4 = ejes.flatten()

        ax1.scatter(ns[:n], us1[:n], s=1, alpha=0.45, color="tab:blue")
        ax1.set_title(f"Semilla {semilla1}")
        ax1.set_xlabel("n")
        ax1.set_ylabel("U(n)")
        ax1.set_ylim(0, 1)
        ax1.grid(True, alpha=0.3)

        ax2.scatter(ns[:n], us2[:n], s=1, alpha=0.45, color="tab:orange")
        ax2.set_title(f"Semilla {semilla2}")
        ax2.set_xlabel("n")
        ax2.set_ylabel("U(n)")
        ax2.set_ylim(0, 1)
        ax2.grid(True, alpha=0.3)

        ax3.hist(
            us1[:n],
            bins=30,
            density=True,
            alpha=0.55,
            label=f"Semilla {semilla1}",
            color="tab:blue",
        )
        ax3.hist(
            us2[:n],
            bins=30,
            density=True,
            alpha=0.55,
            label=f"Semilla {semilla2}",
            color="tab:orange",
        )
        ax3.axhline(1.0, color="tab:red", linestyle="--", label="Uniforme(0, 1)")
        ax3.set_title("Comparación de histogramas")
        ax3.set_xlabel("U(n)")
        ax3.set_ylabel("Densidad")
        ax3.set_xlim(0, 1)
        ax3.legend()
        ax3.grid(True, alpha=0.3)

        ax4.plot(ns[:n], diferencias, linewidth=0.5, color="tab:green")
        ax4.axhline(0.0, color="black", linewidth=0.8)
        ax4.set_title("Diferencia U1(n) - U2(n)")
        ax4.set_xlabel("n")
        ax4.set_ylabel("Diferencia")
        ax4.grid(True, alpha=0.3)

        fig.tight_layout()
        ruta = self.dir_graficas / f"comparacion_semillas_{semilla1}_{semilla2}.png"
        fig.savefig(ruta, dpi=150)
        plt.show()
        plt.close(fig)
        return ruta

    def mostrar_mensaje(self, mensaje: str) -> None:
        print(mensaje)

    def mostrar_error(self, mensaje: str) -> None:
        print(f"ERROR: {mensaje}")
