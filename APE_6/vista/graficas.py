"""Vista: generacion y visualizacion de graficas con matplotlib."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def _dibujar_chi(ax, resultado: dict, nombre: str) -> None:
    k = resultado["k"]
    posiciones = np.arange(k)
    ancho = 0.4

    ax.bar(
        posiciones - ancho / 2,
        resultado["observadas"],
        width=ancho,
        label="Observadas $O_i$",
        color="tab:blue",
    )
    ax.bar(
        posiciones + ancho / 2,
        [resultado["esperada"]] * k,
        width=ancho,
        label="Esperadas $E_i$",
        color="tab:orange",
        alpha=0.85,
    )
    ax.set_xticks(posiciones)
    ax.set_xticklabels(resultado["intervalos"], rotation=45, ha="right", fontsize=8)
    ax.set_ylabel("Frecuencia")
    ax.set_title(
        f"Histograma comparativo | Chi-cuadrado | {nombre}\n"
        f"$\\chi^2$ = {resultado['chi2']:.4f}, p = {resultado['p_valor']:.4e} "
        f"-> {resultado['decision']}",
        fontsize=10,
    )
    ax.legend(fontsize=8)
    ax.grid(axis="y", alpha=0.3)


def _dibujar_ks(ax, resultado: dict, nombre: str) -> None:
    x = resultado["x_ordenado"]
    fn = resultado["fn"]
    teorica = resultado["teorica"]
    n = resultado["n"]

    # Para muestras muy grandes se grafica una submuestra para no saturar.
    paso = max(1, n // 50_000)
    ax.step(x[::paso], fn[::paso], where="post", label="$F_n(x)$ empirica", color="tab:blue")
    ax.plot(x[::paso], teorica[::paso], label="$F(x)=x$ teorica", color="tab:red", linestyle="--")

    ax.set_xlabel("x")
    ax.set_ylabel("F(x)")
    ax.set_title(
        f"Kolmogorov-Smirnov | {nombre}\n"
        f"D = {resultado['D']:.6f}, p = {resultado['p_valor']:.4e} "
        f"-> {resultado['decision']}",
        fontsize=10,
    )
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)


def graficar_chi(resultado: dict, ruta: Path, nombre: str = "") -> None:
    fig, ax = plt.subplots(figsize=(10, 5))
    _dibujar_chi(ax, resultado, nombre)
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)


def graficar_ks(resultado: dict, ruta: Path, nombre: str = "") -> None:
    fig, ax = plt.subplots(figsize=(9, 5.5))
    _dibujar_ks(ax, resultado, nombre)
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)


def graficar_comparativa(resultados: dict, ruta: Path, mostrar: bool = True) -> None:
    """Figura 2x2: Chi-cuadrado y KS para cada configuracion."""
    nombres = list(resultados.keys())
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))

    for columna, nombre in enumerate(nombres[:2]):
        _dibujar_chi(axes[0, columna], resultados[nombre]["chi"], nombre)
        _dibujar_ks(axes[1, columna], resultados[nombre]["ks"], nombre)

    fig.suptitle("Comparativa: LCG con buenos vs. malos parametros", fontsize=13)
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    if mostrar:
        plt.show()
    else:
        plt.close(fig)
