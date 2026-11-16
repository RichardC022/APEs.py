"""Compara los resultados de Python y Java en una tabla consolidada.

Lee los CSV generados por cada proyecto y arma la tabla final con las columnas:
N, Valor estimado (π), Valor real, Error absoluto y Tiempo (ms) de cada lenguaje.
También exporta el consolidado a `resultados_comparados.csv`.
"""

from __future__ import annotations

import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent
RUTA_PYTHON = BASE / "python_mvc" / "resultados_python.csv"
RUTAS_JAVA = (
    BASE / "java_mvc" / "resultados_java.csv",
    BASE / "resultados_java.csv",
)


def leer_csv(ruta: Path) -> dict[int, dict]:
    if not ruta.exists():
        raise FileNotFoundError(ruta)

    with ruta.open(newline="", encoding="utf-8") as archivo:
        return {int(fila["n"]): fila for fila in csv.DictReader(archivo)}


def localizar_java() -> Path:
    for ruta in RUTAS_JAVA:
        if ruta.exists():
            return ruta
    raise FileNotFoundError(RUTAS_JAVA[0])


def imprimir_tabla(python: dict[int, dict], java: dict[int, dict]) -> None:
    tamanos = sorted(set(python) | set(java))
    valor_real = next(iter(python.values()))["valor_real"] if python else "-"

    print("\nComparación Python vs Java - Estimación de π con Monte Carlo")
    print("-" * 122)
    print(
        f"{'N':>10} | {'π Python':>10} | {'Error Python':>13} | "
        f"{'Tiempo Python':>13} | {'π Java':>10} | {'Error Java':>12} | "
        f"{'Tiempo Java':>11} | {'Valor Real':>11}"
    )
    print("-" * 122)

    for n in tamanos:
        p = python.get(n)
        j = java.get(n)

        pi_py = f"{float(p['pi_estimado']):.6f}" if p else "-"
        err_py = f"{float(p['error_absoluto']):.8f}" if p else "-"
        time_py = f"{float(p['tiempo_ms']):.3f}" if p else "-"

        pi_java = f"{float(j['pi_estimado']):.6f}" if j else "-"
        err_java = f"{float(j['error_absoluto']):.8f}" if j else "-"
        time_java = f"{float(j['tiempo_ms']):.3f}" if j else "-"

        print(
            f"{n:>10,d} | {pi_py:>10} | {err_py:>13} | {time_py:>13} | "
            f"{pi_java:>10} | {err_java:>12} | {time_java:>11} | {valor_real:>11}"
        )

    print("-" * 122)
    print("Tiempos expresados en milisegundos (ms).")


def exportar_consolidado(python: dict[int, dict], java: dict[int, dict], ruta: Path) -> None:
    tamanos = sorted(set(python) | set(java))
    with ruta.open("w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([
            "n", "pi_estimado_python", "pi_estimado_java", "valor_real",
            "error_absoluto_python", "error_absoluto_java",
            "tiempo_python_ms", "tiempo_java_ms",
        ])
        for n in tamanos:
            p = python.get(n, {})
            j = java.get(n, {})
            valor_real = p.get("valor_real") or j.get("valor_real", "")
            escritor.writerow([
                n,
                p.get("pi_estimado", ""),
                j.get("pi_estimado", ""),
                valor_real,
                p.get("error_absoluto", ""),
                j.get("error_absoluto", ""),
                p.get("tiempo_ms", ""),
                j.get("tiempo_ms", ""),
            ])
    print(f"\nTabla consolidada exportada a: {ruta}")


def main() -> None:
    try:
        python = leer_csv(RUTA_PYTHON)
        java = leer_csv(localizar_java())
    except FileNotFoundError as error:
        print(f"No se encontró el archivo: {error.filename}")
        print("Ejecuta primero el proyecto Python y el proyecto Java.")
        return

    imprimir_tabla(python, java)
    exportar_consolidado(python, java, BASE / "resultados_comparados.csv")


if __name__ == "__main__":
    main()
