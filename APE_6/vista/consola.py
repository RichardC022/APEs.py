"""Vista: presentacion de resultados en consola."""

import pandas as pd

ANCHO = 82


def titulo(texto: str) -> None:
    print("\n" + "=" * ANCHO)
    print(texto.center(ANCHO))
    print("=" * ANCHO)


def subtitulo(texto: str) -> None:
    print("\n" + "-" * ANCHO)
    print(texto)
    print("-" * ANCHO)


def mostrar_tabla_chi(resultado: dict, nombre_config: str = "") -> None:
    subtitulo(f"Prueba Chi-cuadrado | {nombre_config}")

    tabla = pd.DataFrame(
        {
            "Intervalo": resultado["intervalos"],
            "O_i": resultado["observadas"],
            "E_i": f"{resultado['esperada']:.2f}",
            "(O-E)^2/E": [f"{c:.4f}" for c in resultado["contribuciones"]],
        }
    )
    print(tabla.to_string(index=False))

    print(
        f"\nChi2 = {resultado['chi2']:.6f} | gl = {resultado['gl']} | "
        f"p = {resultado['p_valor']:.6e}"
    )
    print(f"Decision (alfa = {resultado['alfa']}): {resultado['decision']}")


def mostrar_resultado_ks(resultado: dict, nombre_config: str = "") -> None:
    subtitulo(f"Prueba Kolmogorov-Smirnov | {nombre_config}")

    tabla = pd.DataFrame(
        {
            "Estadistico": ["D+", "D-", "D = sup|Fn(x) - F(x)|"],
            "Valor": [
                f"{resultado['d_mas']:.8f}",
                f"{resultado['d_menos']:.8f}",
                f"{resultado['D']:.8f}",
            ],
        }
    )
    print(tabla.to_string(index=False))

    print(
        f"\nn = {resultado['n']} | p = {resultado['p_valor']:.6e} | "
        f"alfa = {resultado['alfa']}"
    )
    print(f"Decision: {resultado['decision']}")


def mostrar_resumen_comparativo(resultados: dict) -> None:
    titulo("COMPARATIVA DE CONFIGURACIONES DEL GENERADOR LCG")

    filas = []
    for nombre, datos in resultados.items():
        chi = datos["chi"]
        ks = datos["ks"]
        filas.append(
            {
                "Configuracion": nombre,
                "Chi2": f"{chi['chi2']:.4f}",
                "p Chi2": f"{chi['p_valor']:.4e}",
                "D KS": f"{ks['D']:.6f}",
                "p KS": f"{ks['p_valor']:.4e}",
                "Decision Chi2": chi["decision"],
                "Decision KS": ks["decision"],
            }
        )

    print(pd.DataFrame(filas).to_string(index=False))


def mostrar_benchmark(tabla: pd.DataFrame) -> None:
    titulo("BENCHMARK COMPARATIVO PYTHON vs JAVA")
    print(tabla.to_string(index=False))
